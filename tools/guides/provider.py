"""The made-up provider a guide is recorded on: a subscription, its servers and the few web answers a client asks
for through them. Nothing is forwarded, so a recording never reaches the internet and shows no real address.

  python provider.py <work folder> <en|ru> [own]

An emulator reaches it through this machine's loopback. With `own` it takes the documentation addresses themselves, on a
machine that was given them: the Windows one.
"""
import datetime, http.server, ipaddress, pathlib, socket, ssl, struct, sys, threading, time

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID

WORK = pathlib.Path(sys.argv[1])
LANGUAGE = sys.argv[2]
OWN = 'own' in sys.argv[3:]
UUID = '7f1c2a54-0d3e-4b7a-9c61-5e2f8a90b3d4'
WEB_PORT, PLAIN_PORT, FIRST_SERVER_PORT = 28581, 28583, 28591
EXIT_ADDRESS = '203.0.113.24'
# Name in English, name in Russian, host, one-way delay in seconds.
SERVERS = [
    ('🇩🇪 Germany', '🇩🇪 Германия', 'de.example.com', 0.012),
    ('🇳🇱 Netherlands', '🇳🇱 Нидерланды', 'nl.example.com', 0.016),
    ('🇫🇮 Finland', '🇫🇮 Финляндия', 'fi.example.com', 0.021),
    ('🇸🇪 Sweden', '🇸🇪 Швеция', 'se.example.com', 0.024),
    ('🇫🇷 France', '🇫🇷 Франция', 'fr.example.net', 0.018),
    ('🇪🇸 Spain', '🇪🇸 Испания', 'es.example.net', 0.027),
]
# Address: title, its servers, gigabytes, days left.
SUBSCRIPTIONS = {
    'sub.example.com': ('Example VPN', range(0, 4), 100, 90),
    'sub.example.net': ('Second VPN', range(4, 6), 50, 30),
}


def authority():
    """The recording's own certificate authority, made once per work folder."""
    key_file, cert_file = WORK / 'ca.key', WORK / 'ca.pem'
    if key_file.exists():
        key = serialization.load_pem_private_key(key_file.read_bytes(), None)
        return key, x509.load_pem_x509_certificate(cert_file.read_bytes())
    key = ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'Guide recording')])
    cert = signed(name, name, key.public_key(), key, authority_cert=True)
    key_file.write_bytes(pem_key(key))
    cert_file.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    return key, cert


def pem_key(key):
    return key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())


def signed(subject, issuer, public_key, signer, authority_cert=False, names=()):
    now = datetime.datetime.now(datetime.timezone.utc)
    builder = (
        x509.CertificateBuilder().subject_name(subject).issuer_name(issuer).public_key(public_key)
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - datetime.timedelta(days=2)).not_valid_after(now + datetime.timedelta(days=300))
        .add_extension(x509.BasicConstraints(ca=authority_cert, path_length=None), critical=True))
    if names:
        builder = builder.add_extension(x509.SubjectAlternativeName(names), critical=False)
    return builder.sign(signer, hashes.SHA256())


CA_KEY, CA_CERT = authority()
contexts, prints = {}, {}


def context_for(host):
    if host not in contexts:
        file = WORK / f'leaf-{host}.pem'
        # Kept between runs: a saved subscription holds each certificate's fingerprint.
        if not file.exists():
            key = ec.generate_private_key(ec.SECP256R1())
            names = [x509.DNSName(host)] + [x509.IPAddress(ipaddress.ip_address(a)) for a in ('1.1.1.1', '8.8.8.8')]
            subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, host)])
            made = signed(subject, CA_CERT.subject, key.public_key(), CA_KEY, names=names)
            file.write_bytes(pem_key(key) + made.public_bytes(serialization.Encoding.PEM))
        prints[host] = x509.load_pem_x509_certificate(file.read_bytes()).fingerprint(hashes.SHA256()).hex()
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(file)
        contexts[host] = context
    return contexts[host]


def listening_context():
    context = context_for('sub.example.com')
    def choose(connection, host, _):
        if host:
            connection.context = context_for(host)
    context.sni_callback = choose
    return context


def subscription(numbers):
    lines = []
    for number in numbers:
        english, russian, host, _ = SERVERS[number]
        name = russian if LANGUAGE == 'ru' else english
        context_for(host)
        lines.append(f'vless://{UUID}@192.0.2.{41 + number}:443?encryption=none&security=tls&type=tcp'
                     f'&sni={host}&fp=chrome&pcs={prints[host]}#{name}')
    return '\n'.join(lines).encode()


def dns_answer(query):
    """An address of the documentation range for every A question, nothing for the rest."""
    end = 12
    while query[end]:
        end += query[end] + 1
    question = query[12:end + 5]
    is_a = question[-4:-2] == b'\x00\x01'
    answer = b'\xc0\x0c\x00\x01\x00\x01\x00\x00\x00\x3c\x00\x04' + socket.inet_aton('203.0.113.80') if is_a else b''
    return query[:2] + b'\x81\x80\x00\x01' + struct.pack('>H', int(is_a)) + b'\x00\x00\x00\x00' + question + answer


class Web(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def answer(self, status, body=b'', **headers):
        self.send_response(status)
        for name, value in headers.items():
            self.send_header(name.replace('_', '-'), value)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)

    def do_GET(self):
        host = self.headers.get('Host', '')
        if self.path.startswith('/u/'):
            time.sleep(0.9)
            gigabyte = 1024 ** 3
            title, numbers, limit, days = SUBSCRIPTIONS.get(host, SUBSCRIPTIONS['sub.example.com'])
            expires = int(time.time()) + days * 86400
            return self.answer(
                200, subscription(numbers), Content_Type='text/plain; charset=utf-8', profile_title=title,
                profile_update_interval='12', support_url='https://example.com/support',
                profile_web_page_url='https://example.com/account',
                subscription_userinfo=f'upload={gigabyte}; download={11 * gigabyte}; '
                                      f'total={limit * gigabyte}; expire={expires}')
        if self.path.endswith('/cdn-cgi/trace'):
            return self.answer(200, f'h={host}\nip={EXIT_ADDRESS}\nloc=DE\n'.encode(), Content_Type='text/plain')
        if 'ipify' in host:
            return self.answer(200, EXIT_ADDRESS.encode(), Content_Type='text/plain')
        if 'generate_204' in self.path or 'gen_204' in self.path:
            return self.answer(204)
        if self.path.endswith('/release.json'):
            # Older than any client that is recorded, so none offers an update.
            return self.answer(200, b'{"version":"0.0.1"}', Content_Type='application/json')
        # The geo databases a client asks for by default, where the work folder has them.
        geo = WORK / 'geo' / pathlib.PurePosixPath(self.path).name
        if self.path.endswith('.dat') and geo.is_file():
            return self.answer(200, geo.read_bytes(), Content_Type='application/octet-stream')
        # Any other site is there and has nothing to say: diagnostics opens a few.
        self.answer(200, b'ok', Content_Type='text/plain')

    do_HEAD = do_GET

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get('Content-Length', 0)))
        if self.path.startswith('/dns-query'):
            return self.answer(200, dns_answer(body), Content_Type='application/dns-message')
        self.answer(404)

    def log_message(self, form, *arguments):
        print('web', self.headers.get('Host') if getattr(self, 'headers', None) else '-', form % arguments, flush=True)


class WebServer(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):
        print('web error', sys.exc_info()[1], flush=True)


class SecureWebServer(WebServer):
    context = None

    def finish_request(self, request, client_address):
        super().finish_request(self.context.wrap_socket(request, server_side=True), client_address)


def read(stream, count):
    data = b''
    while len(data) < count:
        part = stream.recv(count - len(data))
        if not part:
            raise ConnectionError('closed')
        data += part
    return data


def carry(source, target, delay=0.0):
    try:
        while data := source.recv(65536):
            time.sleep(delay)
            target.sendall(data)
    except OSError:
        pass
    finally:
        for stream in (source, target):
            try:
                stream.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass


def serve_vless(raw, context, delay):
    try:
        stream = context.wrap_socket(raw, server_side=True)
        stream.settimeout(300)
        head = read(stream, 18)
        read(stream, head[17])
        command = read(stream, 1)[0]
        if command == 3:
            print('vless mux refused', flush=True)
            return
        port, kind = struct.unpack('>HB', read(stream, 3))
        if kind == 1:
            target = socket.inet_ntoa(read(stream, 4))
        elif kind == 2:
            target = read(stream, read(stream, 1)[0]).decode()
        else:
            target = str(ipaddress.ip_address(read(stream, 16)))
        print('vless', 'udp' if command == 2 else 'tcp', target, port, flush=True)
        time.sleep(delay)
        if port == 53:
            stream.sendall(b'\x00\x00')
            while True:
                query = read(stream, struct.unpack('>H', read(stream, 2))[0])
                reply = dns_answer(query)
                time.sleep(delay)
                stream.sendall(struct.pack('>H', len(reply)) + reply)
        local = {443: WEB_PORT, 80: PLAIN_PORT}.get(port)
        # IPv6 stays unanswered: the made-up exit has none.
        if command != 1 or local is None or kind == 3:
            return
        web = socket.create_connection(('127.0.0.1', local))
        stream.sendall(b'\x00\x00')
        threading.Thread(target=carry, args=(web, stream), daemon=True).start()
        carry(stream, web, 2 * delay)
    except (OSError, ConnectionError, struct.error) as error:
        print('vless ended', error, flush=True)
    finally:
        raw.close()


def accept_vless(listener, context, delay):
    while True:
        connection, _ = listener.accept()
        threading.Thread(target=serve_vless, args=(connection, context, delay), daemon=True).start()


def main():
    context = listening_context()
    secure = SecureWebServer(('127.0.0.1', WEB_PORT), Web)
    secure.context = context
    plain = WebServer(('127.0.0.1', PLAIN_PORT), Web)
    servers = [secure, plain]
    if OWN:
        outside = SecureWebServer(('192.0.2.10', 443), Web)
        outside.context = context
        servers.append(outside)
    for server in servers:
        threading.Thread(target=server.serve_forever, daemon=True).start()
    for number, (_, _, _, delay) in enumerate(SERVERS):
        address = (f'192.0.2.{41 + number}', 443) if OWN else ('127.0.0.1', FIRST_SERVER_PORT + number)
        # Opened here, so that a port another provider still holds ends this one before it says it is ready.
        listener = socket.create_server(address)
        threading.Thread(target=accept_vless, args=(listener, context, delay), daemon=True).start()
    print('ready', LANGUAGE, flush=True)
    threading.Event().wait()


main()
