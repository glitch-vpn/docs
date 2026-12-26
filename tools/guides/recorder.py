"""Walks a guide's steps on a device while its screen is recorded, and keeps the moment, the place and the caption of
each step. compose.py makes the finished video from these.
"""
import json
import time

from words import label


# The animations run this many times slower while they are filmed: a screen shown for the first time drops frames, and at
# this pace none is missed. compose.py plays them at their own speed.
SLOWED = 3


class Recorder:
    """[screen] names the recording when a guide has two, and [ahead] is how far its device's clock is from this
    machine's then; [marks] are shared by the two."""

    def __init__(self, device, language, folder, screen='', ahead=0.0, marks=None):
        self.device, self.language, self.folder = device, language, folder
        self.screen, self.ahead = screen, ahead
        self.marks = [] if marks is None else marks
        self.pace = 1
        # When the first and the last arrow of the remote on the way to the next press were pressed.
        self.travel = None
        # Since when and until when nothing moved before the last words.
        self.still = None
        folder.mkdir(parents=True, exist_ok=True)

    def say(self, words, name=''):
        text = words if isinstance(words, str) else words[self.language]
        return text.replace('{}', f'*{name}*')

    def name(self, key):
        """A label of the app by its key, or the text itself: a server's name, a button of Android's."""
        if isinstance(key, dict):
            return key[self.language]
        try:
            return label(key, self.language) if key else ''
        except KeyError:
            return key

    def find(self, key, system=False, seconds=40, **where):
        name = self.name(key)
        if where.get('beside'):
            where['beside'] = self.name(where['beside'])
        look = self.device.place_in_system if system else lambda text: self.device.place_in_app(text, **where)
        return self.device.wait(f'«{name}»', lambda: look(name), seconds)

    # Steps nobody sees: the way to where a guide starts.

    def press(self, key, rest=0.8, **where):
        self.device.tap(*self.find(key, **where))
        time.sleep(rest)

    def rest(self, seconds):
        time.sleep(seconds)

    # The recorded steps

    def begin(self):
        self.device.said = {}
        self.device.start_recording()
        self.go_at(SLOWED)

    def go_at(self, pace):
        if pace != self.pace:
            self.device.slow_down(pace)
            self.pace = pace

    def say_first(self, words):
        """What is done before the app is opened."""
        self.look(words)

    def look(self, words, seconds=2.5, stands=None):
        """A step the screen has no press of; [stands] as for a tap."""
        time.sleep(seconds)
        self.mark('look', self.say(words), self.device.time())
        if stands:
            self.marks[-1]['stands'] = stands

    def shot(self, name):
        self.device.screenshot(self.folder / f'{name}.png')

    def tap(self, key, words, rest=1.0, shot=None, after=0.6, scroll=False, side=None, closes_keyboard=False,
            clear=None, place=None, stands=None, menu=False, **where):
        """[words] is the caption in each language; {} in it stands for the button's name. [scroll] goes down the page
        to the button first. [side], above or below, puts the hint right there, whatever it covers;
        [clear] is half the height of a button larger than most, on a picture 720 wide.
        A button without words is given by its [place], and the take has no name for it.
        [menu] asks for the row's own menu: a finger held on it, the mouse's right button.
        [stands] is how many seconds of the take the screen is looked at first, when it is what the guide is about.
        [closes_keyboard] films what the press sets off at its own pace: slowed, Android takes its keyboard away before what
        stood on it comes down."""
        if scroll:
            self.scroll_to(key)
        place or self.find(key, **where)
        time.sleep(rest)
        # Found again: a row can move while the caption is read.
        x, y = place or self.find(key, **where)
        if shot:
            self.shot(shot)
        led = self.pace
        self.go_at(1 if closes_keyboard or menu else SLOWED)
        self.mark('tap', self.say(words, self.name(key)), (self.device.open_menu if menu else self.device.tap)(x, y), x, y, whole=scroll, side=side, clear=clear,
                  pace=led)
        if stands:
            self.marks[-1]['stands'] = stands
        time.sleep(after * SLOWED)

    def watch(self, seconds):
        """A wait for what the page does not show, which the film leaves out. The page is read meanwhile, so a notice that
        comes and goes is among the texts kept."""
        began, until = self.device.time(), time.time() + seconds
        while time.time() < until:
            self.device.elements()
            time.sleep(0.5)
        self.still = began - self.ahead, self.device.time() - self.ahead

    def still_connected(self):
        """After the film: the session came through what was changed."""
        self.press('navigation.home')
        self.find('connect.disconnect')

    def scroll_to(self, key):
        name = self.name(key)
        for _ in range(12):
            place = self.device.place_in_app(name)
            if place and place[1] < 1700:
                return
            self.device.shell(f'input swipe 540 1450 540 900 {350 * SLOWED}')
            time.sleep(0.5 * SLOWED)
        raise RuntimeError(f'«{name}» is not on the page')

    def swipe_up(self):
        """Moves the page up a little; seen in the film, no step."""
        self.device.shell(f'input swipe 540 1450 540 1000 {350 * self.pace}')
        time.sleep(0.5 * self.pace)

    def enter(self):
        self.device.press_enter()
        time.sleep(0.6 * self.pace)

    def scroll(self, key):
        """Goes down a window's page until [key] is on it; seen in the film, no step."""
        self.device.scroll_to(self.name(key))
        time.sleep(0.6 * self.pace)

    def type(self, text, words, field=None, after=1.0):
        """Types into [field], or into the one that already has the keyboard, and sees that it arrived."""
        x, y = self.fill(text, field)
        time.sleep(after)
        self.mark('look', self.say(words), self.device.time(), x, y, whole=True)

    def key(self, name, button, words, shows, place, rest=1.0, after=0.8, stands=None):
        """A key of the television's remote, pressed on [button]. The app names no button of a television's top line, so
        its screen is known by the text it [shows], and the button's [place] is given."""
        self.find(shows)
        x, y = place
        time.sleep(rest)
        self.mark('key', self.say(words, self.name(button)), self.device.press_key(name), x, y)
        if stands:
            self.marks[-1]['stands'] = stands
        time.sleep(after)

    def fill(self, text, field=None):
        if field:
            time.sleep(1)
            x, y = self.find(field)
            # A field's box holds its message line too, so its middle is the edge of what takes the touch.
            self.device.tap(x, y - round(10 * self.device.scale))
            time.sleep(1)
        self.device.type_text(text)
        return self.find(text, seconds=5)

    def go(self, *arrows):
        """The remote's arrows on the way to a button: they are seen in the film and are no step of their own."""
        for arrow in arrows:
            at = self.device.press_key(f'DPAD_{arrow}') - self.ahead
            self.travel = (self.travel[0] if self.travel else at, at)
            time.sleep(0.4 * self.pace)

    def ok(self, button, words=None, rest=0.8, after=0.6, place=None, held=False, key='DPAD_CENTER', **where):
        """OK on [button], where the remote's focus already stands. [place] says where that is when the app names it nowhere.
        A press [held] is filmed at its own pace, or it would look like a short one."""
        x, y = place or self.find(button, **where)
        time.sleep(rest * self.pace)
        led = self.pace
        self.go_at(1 if held else SLOWED)
        at = self.device.hold_ok() if held else self.device.press_key(key)
        self.mark('key', self.say(words or '{}', self.name(button)), at, x, y, pace=led)
        self.arrived()
        time.sleep(after * SLOWED)

    def back(self, rest=0.8):
        self.ok('', rest=rest, place=(None, None), key='BACK')

    def stand(self, button, rest=0.8, place=None):
        """The remote's focus is on [button], which is opened by that alone; [place] as for ok."""
        x, y = place or self.find(button)
        time.sleep(rest * self.pace)
        self.mark('look', self.say('{}', self.name(button)), self.device.time(), x, y)
        self.arrived()

    def read(self, words, seconds=2.0, stands=2.5):
        """What the remote's focus came to is read, and nothing is opened."""
        self.look(words, seconds=seconds, stands=stands)
        self.arrived()

    def climb(self):
        """Up held down, to the top line of the screen, however many rows are over the focus."""
        began = self.device.press_key('DPAD_UP') - self.ahead
        self.device.shell('for n in $(seq 50); do input keyevent KEYCODE_DPAD_UP; done')
        self.travel = (self.travel[0] if self.travel else began, self.device.time() - self.ahead)
        time.sleep(0.4 * self.pace)

    def arrived(self):
        if self.travel:
            self.marks[-1]['travel'] = self.travel
        self.travel = None

    def end(self, words, seconds=3.5, shot='end', left=False, at=None, side=None, clear=None):
        """[left] when the last words are a step still to do, not what came out; [at] is the button they speak of."""
        led, self.pace = self.pace, 1
        self.device.slow_down(1)
        since = self.device.time()
        time.sleep(seconds)
        if shot:
            self.shot(shot)
        x, y = self.find(at) if at else (None, None)
        self.mark('end', self.say(words), self.device.time(), x, y, left=left, since=since, pace=led,
                  side=side, clear=clear)
        if self.still:
            self.marks[-1]['still'] = self.still
        self.keep_film()
        (self.folder / 'marks.json').write_text(json.dumps(self.marks, ensure_ascii=False, indent=1), 'utf8')

    def keep_film(self):
        """The recording, and beside it what kind of screen it is of and what the app said on it."""
        film, began = self.device.stop_recording(self.folder, self.screen or 'screen')
        file = self.folder / 'screens.json'
        screens = json.loads(file.read_text('utf8')) if file.exists() else {}
        screens[self.screen] = dict(
            film=film, began=began - self.ahead, kind=self.device.kind, corner=self.device.corner)
        file.write_text(json.dumps(screens), 'utf8')
        said = '.'.join(part for part in ('said', self.screen, 'json') if part)
        (self.folder / said).write_text(json.dumps(list(self.device.said), ensure_ascii=False, indent=1), 'utf8')

    def stop(self):
        self.device.stop_recording()

    def mark(self, kind, caption, at, x=None, y=None, whole=False, side=None, left=False, clear=None,
             since=None, pace=None):
        self.marks.append(dict(
            kind=kind, caption=caption, at=at - self.ahead, x=x, y=y, whole=whole, screen=self.screen, side=side,
            clear=clear, left=left, since=since and since - self.ahead, pace=pace or self.pace))
        print(f'{caption}', flush=True)


class Rehearsal(Recorder):
    """Says a guide's words without a device, so a caption is changed without recording the guide again."""

    def __init__(self, language):
        self.language, self.marks = language, []
        self.device = Nothing()

    def find(self, key, **where):
        return 0, 0

    def rest(self, seconds):
        pass

    press = swipe_up = still_connected = watch = begin = shot = stop = scroll = scroll_to = keep_film = go_at = go = fill = enter = climb = lambda self, *_, **__: None

    def tap(self, key, words, side=None, clear=None, place=None, **_):
        self.add(words, '' if place else key, side, clear=clear)

    def type(self, text, words, **_):
        self.add(words, text)

    def key(self, name, button, words, **_):
        self.add(words, button)

    def ok(self, button, words=None, **_):
        self.add(words or '{}', button)

    def back(self, **_):
        self.add('{}')

    def stand(self, button, **_):
        self.add('{}', button)

    def end(self, words, left=False, at='', side=None, clear=None, **_):
        self.add(words, at, side=side, left=left, clear=clear)

    def look(self, words, **_):
        self.add(words)

    say_first = read = look

    def add(self, words, key='', side=None, left=False, clear=None):
        """[id] names the control in both languages alike."""
        name = self.name(key)
        self.marks.append(dict(
            caption=self.say(words, name), side=side, left=left, clear=clear, control=name,
            id=key['en'] if isinstance(key, dict) else key))


class Nothing:
    """A device that is not there."""

    def __getattr__(self, name):
        return lambda *_, **__: None


def with_words_of(steps, marks, language):
    """What was recorded, in the words [steps] has now."""
    rehearsal = Rehearsal(language)
    steps(rehearsal)
    if len(rehearsal.marks) != len(marks):
        raise SystemExit('The steps are not those of the recording: record the guide again')
    return [mark | words for mark, words in zip(marks, rehearsal.marks)]
