"""Render both screen recordings on one continuous 60 Hz clock for publish.py."""
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).parent


def frames(video, folder, prefix, width, time=None):
    seek = [] if time is None else ['-ss', str(time)]
    single = [] if time is None else ['-frames:v', '1']
    subprocess.run(['ffmpeg', '-v', 'error', *seek, '-i', video, '-vf',
                    f'fps=60,scale={width}:-2:flags=lanczos', *single, '-q:v', '2',
                    '-start_number', '0', folder / f'{prefix}%05d.jpg'], check=True)
    count = len(list(folder.glob(f'{prefix}*.jpg')))
    if not count:
        raise ValueError(f'No frames in {video}')
    return count


def prepare(source, name, language, demo):
    win = name == 'tv-windows'
    stem = 'tv' if demo else name
    data = json.loads((source / f'{stem}.{language}.json').read_text('utf8'))
    steps = data['steps']
    options = source / f'{name}.{language}.pair.json'
    cfg = json.loads(options.read_text('utf8')) if options.exists() else {}
    if demo:
        # Only the preview borrows the phone session's TV and adds a Home cutaway.
        cfg = json.loads((HERE / 'pair-preview.json').read_text('utf8'))[language]
        start = steps[1]['start']
        end = data['length']
        # Stretch the pauses, preserving the speed of the actual taps.
        anchors = [(0, 0), (start, 3)]
        for step, at in zip(steps[2:6], (9, 12, 15.5, 18.8)):
            anchors.extend([(step['press']-.35, at-.35), (step['press']+.35, at+.35)])
        anchors.append((end, 24))
        cfg['clock'] = anchors
        for step in steps:
            for field in ('start', 'end', 'press'):
                t = step[field]
                if t is not None:
                    for (a, x), (b, y) in zip(anchors, anchors[1:]):
                        if a <= t <= b:
                            step[field] = round(x+(t-a)*(y-x)/(b-a), 3)
                            break
        data['length'] = 24
        data['steps'][-1].update(press=21.45, x=1710, y=125,
                                 control='Done' if language == 'en' else 'Готово')
        if win:
            data['screens'] = {'tv': data['screens']['tv'], 'window': [800, 784]}
            schedule = [3, 5, 6.6, 9.4, 11.5, 13, 14.4, steps[5]['start']]
            events = [dict(screen='window', start=a, end=b, press=t, x=x, y=y, control=label)
                      for a, b, (t, x, y, label) in zip(schedule, schedule[1:], cfg['window'])]
            data['steps'] = steps[:1]+events+steps[5:]
        else:
            steps[1]['start'] = 3
            steps[2]['start'] = 7
            steps[1]['end'] = 7
    sender, = set(data['screens'])-{'tv'}
    if sender not in (('windows', 'window') if win else ('phone',)):
        raise ValueError(f'{name} needs both tv and its sender')
    steps = data['steps']
    send = 7 if win else 4
    order = ['tv'] + [sender]*send + ['tv', 'tv']
    if [step['screen'] for step in steps[:len(order)]] != order:
        raise ValueError(f'{name}: follow the TV, sender, Add, Done order in takes-pairs.md')
    for i in (send, send+1, send+2, 1 if win else 2):
        if steps[i]['press'] is None:
            raise ValueError(f'{name}: missing press at mark {i}')
    for step in steps[send+1:send+3]:
        if step.get('x') is None or step.get('y') is None:
            raise ValueError('Supply the centres of Add and Done in TV pixels')
    if not win and cfg.get('camera') == 'draw':
        if not steps[1]['start'] < cfg['lock'] < cfg['open'] < cfg['app'] <= steps[2]['press']:
            raise ValueError('Expected camera lock, link, then Glitch before Connect')
    if data['length'] - steps[send+2]['press'] < 1.5:
        raise ValueError('Hold on Home after Done')
    cfg.update(lang=language, demo=demo, win=win, sender=sender, take=data)
    return cfg


def render(source, name, language, movie, demo=False):
    cfg = prepare(source, name, language, demo)
    sender = cfg['sender']
    with TemporaryDirectory() as temp:
        root = Path(temp)
        stem = 'tv' if demo else name
        cfg['nt'] = frames(source / f'{stem}.tv.{language}.mp4', root, 't', 1152)
        if demo:
            frames(source / f'bypass-tv.{language}.mp4', root, 'h', 1152, 0)
        if demo and cfg['win']:
            cfg['ns'] = frames(source / f'connect-windows.{language}.mp4', root, 's', 800, 13)
        else:
            cfg['ns'] = frames(source / f'{name}.{sender}.{language}.mp4', root, 's',
                               960 if cfg['win'] else 540)
        if not demo and min(cfg['nt'], cfg['ns']) < cfg['take']['length']*60-3:
            raise ValueError('Both screens must run through the last hold')
        page = root / 'render.html'
        page.write_text('<!doctype html><meta charset=utf-8><canvas width=1000 height=900></canvas>')
        (root / 'pair.json').write_text(json.dumps(cfg), 'utf8')
        subprocess.run(['node', HERE / 'render-pair.cjs', root], check=True)
        for theme in ('dark', 'light'):
            dest = movie.with_name(f'{name}.light.{language}.mp4') if theme == 'light' else movie
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-fflags', '+genpts',
                            '-r', '60', '-f', 'h264', '-i', root / (theme+'.h264'),
                            '-c', 'copy', '-movflags', '+faststart', dest], check=True)
    return cfg['take']
