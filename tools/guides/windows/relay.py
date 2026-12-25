"""Lets the Windows machine reach the television's emulator, which only this computer reaches. In the machine an adapter
of tun2socks carries the television's address and hands what the app opens there to this script, an HTTP proxy; it comes
out over connections this computer made into the machine. The address is not the machine's own, which the app refuses.

  python relay.py inside                          in the machine
  python relay.py outside <machine address> <port>       on this computer, after `adb forward tcp:<port> tcp:<...>`
"""
import queue
import socket
import sys
import threading

PROXY, WAY_OUT = 28710, 28700
WAITING = 4


def pipe(source, target):
    try:
        while data := source.recv(65536):
            target.sendall(data)
    except OSError:
        pass
    for end in (source, target):
        try:
            end.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass


def join(one, other):
    threading.Thread(target=pipe, args=(one, other), daemon=True).start()
    pipe(other, one)


def inside():
    idle = queue.Queue()
    ways = socket.create_server(('0.0.0.0', WAY_OUT))

    def gather():
        while True:
            idle.put(ways.accept()[0])

    def carry(app):
        asked = b''
        while not asked.endswith(b'\r\n\r\n'):
            if not (part := app.recv(1)):
                return
            asked += part
        way = idle.get()
        way.sendall(b'!')
        app.sendall(b'HTTP/1.1 200 OK\r\n\r\n')
        join(app, way)

    threading.Thread(target=gather, daemon=True).start()
    listener = socket.create_server(('127.0.0.1', PROXY))
    while True:
        threading.Thread(target=carry, args=(listener.accept()[0],), daemon=True).start()


def outside(machine, port):
    def wait():
        while True:
            way = socket.create_connection((machine, WAY_OUT))
            if way.recv(1):
                join(way, socket.create_connection(('127.0.0.1', int(port))))

    for _ in range(WAITING):
        threading.Thread(target=wait).start()


dict(inside=inside, outside=outside)[sys.argv[1]](*sys.argv[2:])
