"""One film out of several: a take of a television and a phone cut from one screen to the other, step by step, on the
television's own frame. The phone stands in its middle at its own shape.

Used by tv_and_phone.py; what it leaves is a take like any other of one screen.
"""
import json
import pathlib
import subprocess

FRAME = 1920, 1080
AROUND = '0x0b0d0e'


def cut(films, name, language):
    file = pathlib.Path(films) / f'{name}.{language}.json'
    take = json.loads(file.read_text('utf8'))
    steps = take['steps']
    places, inputs, filters, last = {}, [], [], None
    for number, (screen, (width, height)) in enumerate(take['screens'].items()):
        scale = FRAME[1] / height
        left = round((FRAME[0] - width * scale) / 2)
        places[screen] = scale, left
        inputs += ['-i', str(file.with_name(f'{name}.{screen}.{language}.mp4'))]
        shown = '+'.join(f"gte(t,{step['start'] if at else 0})*lt(t,{steps[at + 1]['start'] if at + 1 < len(steps) else 1e6})"
                         for at, step in enumerate(steps) if step['screen'] == screen)
        filters.append(f'[{number}]scale={round(width * scale)}:{FRAME[1]}:flags=lanczos,'
                       f'pad={FRAME[0]}:{FRAME[1]}:{left}:0:{AROUND}[s{number}]')
        if last:
            filters.append(f"[{last}][s{number}]overlay=enable='{shown}'[o{number}]")
        last = f'o{number}' if last else f's{number}'
    subprocess.run(
        ['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(filters), '-map', f'[{last}]',
         '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
         str(file.with_suffix('.mp4'))], check=True)
    for step in steps:
        if step['x'] is not None:
            scale, left = places[step['screen']]
            step['x'], step['y'] = round(left + step['x'] * scale), round(step['y'] * scale)
        step['screen'] = ''
    take['screens'] = {'': FRAME}
    file.write_text(json.dumps(take, ensure_ascii=False, indent=1), 'utf8')
