"""Turn recordings into clean takes with one shared timeline for all screens."""
import dataclasses
import json
import pathlib
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageStat

RATE = 60
TOUCH, AFTER = 0.3, 0.25
LABEL = '#ffc43d'
REFERENCE_WIDTH = 720
# Detect still controls in a smaller greyscale copy.
SMALL, LOOKS = 270, 15


# A finger's circle against a pointer's, on pictures of one width.
RINGS = dict(phone=1, tv=0.5, window=0.6)
# The tip first, in the pixels of a window at its real size.
POINTER = ((0, 0), (0, 17), (4, 13.4), (6.8, 19.8), (9.4, 18.7), (6.6, 12.4), (12, 12.4))


def size_of(video):
    answer = subprocess.run(
        ['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
         '-of', 'json', str(video)], capture_output=True, check=True).stdout
    answer = json.loads(answer)
    return answer['streams'][0]['width'], answer['streams'][0]['height']


def decode(video, width, height, rate=RATE, mode='RGB'):
    """Every frame of the video at the rate, one at a time: a whole recording does not fit in memory."""
    process = subprocess.Popen(
        ['ffmpeg', '-v', 'fatal', '-i', str(video), '-vf', f'fps={rate},scale={width}:{height}:flags=lanczos',
         '-f', 'rawvideo', '-pix_fmt', dict(RGB='rgb24', L='gray')[mode], '-'], stdout=subprocess.PIPE)
    size = width * height * len(mode)
    try:
        while len(data := process.stdout.read(size)) == size:
            yield Image.frombuffer(mode, (width, height), data, 'raw', mode, 0, 1)
    finally:
        process.kill()
        process.wait()


class Looks:
    """The recording, small, to be asked about."""

    def __init__(self, video, start):
        width, height = size_of(video)
        self.scale, self.start = SMALL / width, start
        self.width, self.height = SMALL, round(height * SMALL / width)
        self.frames = list(decode(video, self.width, self.height, LOOKS, 'L'))

    def number(self, at):
        return min(max(0, int((at - self.start) * LOOKS)), len(self.frames) - 1)

    def settled(self, mark, began):
        """Since when what is pressed has stood where it is pressed."""
        x, y = mark['x'] * self.scale, mark['y'] * self.scale
        box = [round(edge) for edge in (max(0, x - 50), y - 15, min(self.width, x + 50), y + 15)]
        last, first = self.number(mark['at'] - 0.1), self.number(began)
        wanted = self.frames[last].crop(box)
        while last > first and ImageStat.Stat(ImageChops.difference(
                wanted, self.frames[last - 1].crop(box))).mean[0] < 5:
            last -= 1
        return max(began, self.start + last / LOOKS)


class Screen:
    """One recording: a phone's, a television's or a window's. [began] is when its first frame was taken, on the clock the
    marks are on."""

    def __init__(self, folder, film, began, kind, corner):
        self.video = pathlib.Path(folder) / film
        self.kind, self.corner = kind, corner
        self.start = began
        self.width, self.height = size_of(self.video)
        self.looks = Looks(self.video, self.start)


@dataclasses.dataclass
class Moment:
    """A frame from the source and the action it leads to."""
    source: float
    mark: int
    visible: bool


STANDS = 1.2


def plan(marks, screens):
    """Restore natural speed and mark when each control becomes visible."""
    moments = []

    def add(since, until, number, pace, shown_from=None):
        for step in range(round((until - since) / pace * RATE)):
            source = since + step * pace / RATE
            # It goes with the press: what comes next is another screen.
            visible = shown_from is not None and shown_from - 1e-6 <= source < marks[number]['at'] + 0.07 * pace
            moments.append(Moment(source, number, visible))

    began = max(screens[marks[0]['screen']].start, marks[0]['at'] - 2.6 * marks[0]['pace'])
    for number, mark in enumerate(marks):
        at, pace, reading = mark['at'], mark['pace'], mark.get('stands') or STANDS
        if mark['kind'] == 'end':
            shown_from = min(mark['since'] + 0.3, at - reading)
            if mark.get('still'):
                first, last = mark['still']
                add(began, first + 0.5 * pace, number, pace)
                began = last - 0.1 * pace
            add(began, mark['since'], number, pace)
            add(mark['since'], at, number, 1, shown_from)
            break
        still = at - (TOUCH + 0.05) * pace
        if mark.get('travel'):
            # The remote's arrows stay in the film, only the wait before the first of them goes.
            first, last = mark['travel']
            settled = shown_from = min(last + 0.4 * pace, still)
            if first - began > 1.2 * pace:
                add(began, began + 0.7 * pace, number, pace)
                began = first - 0.5 * pace
        elif mark.get('whole') or mark['x'] is None:
            settled = shown_from = min(began + 0.3 * pace, still)
        else:
            settled = shown_from = min(screens[mark['screen']].looks.settled(mark, began) + 0.1 * pace, still)
            # What leads there keeps its beginning and its end.
            if settled - began > 1.2 * pace:
                add(began, began + 0.7 * pace, number, pace)
                began = settled - 0.5 * pace
        add(began, settled, number, pace)
        stands = (still - settled) / pace
        wanted = reading - (at - still) / pace
        if stands > wanted and not mark.get('whole'):
            settled, stands = still - wanted * pace, wanted
        add(settled, still, number, pace, shown_from)
        moments += [Moment(still, number, True)] * round(max(0, wanted - stands) * RATE)
        add(still, at, number, pace, shown_from)
        # What the press sets off already has the pace of the way to the next one.
        following = marks[number + 1]['pace']
        began = at + AFTER * following
        add(at, began, number, following, shown_from)
    return moments


def smooth(size, draw_on):
    """A mask drawn four times larger: Pillow's own curves have steps."""
    mask = Image.new('L', (size[0] * 4, size[1] * 4))
    draw_on(ImageDraw.Draw(mask))
    return mask.resize(size, Image.LANCZOS)


def touch(picture, x, y, since, size):
    """A ring that closes on the tap and fades after it."""
    if not -TOUCH <= since <= TOUCH:
        return
    strength = 1 - abs(since) / TOUCH if since > 0 else 1 - 0.6 * abs(since) / TOUCH
    unit = picture.width / REFERENCE_WIDTH * size
    radius = round(unit * (34 + (18 * -since / TOUCH if since < 0 else 14 * since / TOUCH)))
    size = (2 * radius + 1, 2 * radius + 1)
    for alpha, inner in ((110, 0), (255, radius - max(2, round(5 * unit)))):
        def shape(draw):
            draw.ellipse((0, 0, 8 * radius, 8 * radius), fill=round(alpha * strength))
            if inner:
                away = 4 * (radius - inner)
                draw.ellipse((away, away, 8 * radius - away, 8 * radius - away), fill=0)
        picture.paste(LABEL, (round(x) - radius, round(y) - radius), smooth(size, shape))


def point(picture, x, y, unit):
    """The pointer with its tip there, as Windows draws it: white with a dark edge."""
    size = round(24 * unit), round(24 * unit)
    for colour, wider in (('#000000', 1), ('#ffffff', 0)):
        def shape(draw):
            corners = [(4 * unit * (a + 1.5), 4 * unit * (b + 1.5)) for a, b in POINTER]
            draw.polygon(corners, fill=255)
            if wider:
                draw.line(corners + corners[:2], 255, round(4 * unit * 2), joint='curve')
        picture.paste(colour, (round(x - 1.5 * unit), round(y - 1.5 * unit)), smooth(size, shape))


def pointer_place(marks, number, moment):
    """Where the pointer is: it leaves the last press for this one in time to stand on it."""
    presses = [mark for mark in marks[:number + 1] if mark['kind'] == 'tap']
    if not presses:
        return None
    here = presses[-1]
    if here is not marks[number]:
        return here['x'], here['y']
    before = presses[-2] if len(presses) > 1 else dict(x=here['x'] * 0.6, y=here['y'] * 1.3)
    part = min(1, max(0, ((moment.source - here['at']) / here['pace'] + 0.8) / 0.4))
    part = part * part * (3 - 2 * part)
    return tuple(before[axis] + (here[axis] - before[axis]) * part for axis in 'xy')


def filmed(screens, sizes, moments, marks, only=None):
    """The screen a moment is on, by its name, with what presses it drawn. [only] stays with that one throughout."""
    frames = {name: decode(screen.video, *sizes[name]) for name, screen in screens.items()}
    seen = {name: (-1, None) for name in screens}
    for moment in moments:
        name = only or marks[moment.mark]['screen']
        screen, (index, current) = screens[name], seen[name]
        wanted = max(0, round((moment.source - screen.start) * RATE))
        while (index < wanted or current is None) and (following := next(frames[name], None)) is not None:
            index, current = index + 1, following
        seen[name] = index, current
        picture = current.copy()
        scale = sizes[name][0] / screen.width
        for number in range(max(0, moment.mark - 1), moment.mark + 1):
            mark = marks[number]
            if mark['kind'] == 'tap' and mark['screen'] == name:
                since = moment.source - mark['at']
                since /= mark['pace'] if since < 0 else marks[number + 1]['pace']
                touch(picture, mark['x'] * scale, mark['y'] * scale, since, RINGS[screen.kind])
        if screen.kind == 'window' and (place := pointer_place(marks, moment.mark, moment)):
            point(picture, place[0] * scale, place[1] * scale, sizes[name][0] / 744)
        yield picture, name


def take(folder, marks, films, name, language):
    """The screens alone, as large as they were filmed and at their own speed, with the presses' rings and no words. Beside
    the film a list of its steps in its own seconds: since when the control stands there, its press, and until when what
    came of it is on its way; the last ones may be read off the screen and have no press."""
    told = json.loads((pathlib.Path(folder) / 'screens.json').read_text('utf8'))
    films.mkdir(parents=True, exist_ok=True)
    screens = {of: Screen(folder, **what) for of, what in told.items()}
    moments = plan(marks, screens)
    sizes = {of: (screen.width, screen.height) for of, screen in screens.items()}
    steps = []
    for number, mark in enumerate(marks):
        own = [(index, moment) for index, moment in enumerate(moments) if moment.mark == number]
        start = next((index for index, moment in own if moment.visible), own[0][0])
        press = min(own, key=lambda each: abs(each[1].source - mark['at']))[0]
        steps.append(dict(id=mark['id'], control=mark['control'], kind=mark['kind'], screen=mark['screen'],
                          x=mark['x'], y=mark['y'], start=round(start / RATE, 2), press=round(press / RATE, 2) if mark['kind'] in ('tap', 'key') else None))
    for step, following in zip(steps, steps[1:]):
        step['end'] = following['start']
    steps[-1]['end'] = round(len(moments) / RATE, 2)
    # Each screen is a film of its own, all on one clock: a page shows the one its step is on.
    for of, size in sizes.items():
        target = films / '.'.join(part for part in (name, of, language) if part)
        encoder = open_encoder(*size, target, quality=16)
        poster = None
        for picture, _ in filmed({of: screens[of]}, sizes, moments, marks, only=of):
            poster = poster or picture
            encoder.stdin.write(picture.tobytes())
        close_encoder(encoder, target, poster)
    (films / f'{name}.{language}.json').write_text(json.dumps(
        dict(length=steps[-1]['end'], rate=RATE, screens=sizes, steps=steps), ensure_ascii=False, indent=1), 'utf8')
    print(f'{name}.{language}: {steps[-1]["end"]} s, {len(steps)} steps', flush=True)


def open_encoder(width, height, target, quality=24):
    pathlib.Path(target).parent.mkdir(parents=True, exist_ok=True)
    return subprocess.Popen(
        ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{width}x{height}', '-r', str(RATE),
         '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', str(quality), '-pix_fmt', 'yuv420p',
         '-movflags', '+faststart', f'{target}.mp4'], stdin=subprocess.PIPE)


def close_encoder(encoder, target, poster):
    encoder.stdin.close()
    if encoder.wait():
        raise SystemExit(f'{target}: ffmpeg failed')
    poster.save(f'{target}.webp', quality=82)
