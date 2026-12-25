"""A finished video as one picture, a frame a second, to look through it whole.  python sheet.py <video> <picture>"""
import subprocess
import sys

video, picture = sys.argv[1:]
width, columns = (200, 9) if len(sys.argv) < 4 else (400, 4)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-vf',
                f'fps=1,scale={width}:-2,tile={columns}x6:padding=4:color=gray', '-frames:v', '1', '-update', '1', picture],
               check=True)
