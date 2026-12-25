"""Looks at the app and presses it by hand, to find a guide's steps.

  python drive.py <serial> <density> start | ls | tap <text> | at <x> <y> | shot <file>
"""
import os
import sys

from device import Device

serial, density, what, *rest = sys.argv[1:]
device = Device(serial, int(density), 28542 if serial.endswith('5590') else 28544, os.environ['GUIDE_WORK'])
if what == 'start':
    device.start_app()
else:
    device.attach()
if what == 'tap':
    place = device.place_in_app(rest[0]) or device.place_in_system(rest[0])
    print(place and device.tap(*place))
if what == 'at':
    device.tap(*rest)
if what == 'shot':
    device.screenshot(rest[0])
if what == 'ls':
    for element in device.elements():
        if element.get('text') and element.get('bounds'):
            box = element['bounds']
            print(f"{element['type']:22.22} {box['x']:4.0f} {box['y']:4.0f} {box['width']:4.0f} {box['height']:4.0f}  "
                  f"{element['text']!r}")
