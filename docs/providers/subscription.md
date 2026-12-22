# Subscription format

A subscription is a URL the user pastes into the client. The client reads servers from the body,
everything else from the response headers, and re-fetches on an interval.

## Supported protocols

| Protocol | Scheme | Carried by |
|---|---|---|
| VLESS | `vless://` | xray, mihomo |
| Trojan | `trojan://` | xray, mihomo |
| Shadowsocks | `ss://` | xray, mihomo |
| VMess | `vmess://`, as base64 JSON or as a URI | xray, mihomo |
| Hysteria2 | `hysteria2://`, `hy2://` | mihomo |
| TUIC | `tuic://` | mihomo |
| AnyTLS | `anytls://` | mihomo |
| AmneziaWG | `awg://`, `wireguard://` or `wg://` with AmneziaWG parameters, or a raw `.conf` in the body | awg, mihomo |
| WireGuard | `wireguard://`, `wg://`, or a raw `.conf` in the body | awg, mihomo |
| SOCKS5 | `socks://`, `socks5://`, `socks5h://` | xray, mihomo |
| HTTP proxy | `http://`, `https://` | xray |

**Not supported:** `socks4://`, `ssr://` and `hysteria://` (version 1 — only Hysteria 2 is carried).

### Links the client reads like the rest of the field

- **WireGuard:** `wireguard://<private key>@host:port?publickey=…&address=…#name`, as v2rayNG, v2rayN
  and Hiddify write it. Also read: `privatekey`, `pk`, `peerpublickey`, `pub`, `peerpub`,
  `presharedkey`, `psk`, `ip`, `localaddress`, `allowedips` (default `0.0.0.0/0, ::/0`), `keepalive`,
  `mtu`, `dns`, `reserved` (`a,b,c` or base64 of three bytes). Any of `jc`, `jmin`, `jmax`, `s1`–`s4`,
  `h1`–`h4`, `i1`–`i5` makes it AmneziaWG. A link with non-zero `reserved` runs on mihomo, not the
  awg engine. The port is required, and no address is assumed when none is given.
- **SOCKS5:** `socks5://user:pass@host:port#name`; the login may also be base64 of `user:pass`.
- **HTTP proxy:** `http://user:pass@host:port#name`, or `https://` for a proxy reached over TLS, with
  `sni` and `pcs` (a pinned certificate) read for `https`. An `https` proxy with `insecure`,
  `allowInsecure` or `allow_insecure` is refused. HTTP proxies carry no UDP, so they run on xray, which
  drops UDP rather than sending it outside the tunnel.
- **The login and the host are never ambiguous.** The login runs up to the last `@`. A login that holds
  `/` or `@` as written is read only when it is base64 decoding to `user:pass` (SOCKS, HTTP) or to a
  32-byte key (WireGuard); otherwise the link is refused. Percent-encode `/` and `@` in a plain password.
- **An `http://` or `https://` line is a server only in a response you vouch for**, one that carries a
  subscription header or a metadata line, and only in the strict shape: an explicit port, an empty path
  or `/`, no query but `sni` and `pcs`. Any other such line is read as a page, not a server.
- Plain `socks5://` and `http://` send the login and every destination in the clear; the client marks
  such a server as unencrypted. Prefer `https://` or a protocol with its own encryption.

An unsupported line is reported to the user as a skipped entry, and the rest of the subscription
loads normally.

### What you mix decides which engine runs the whole subscription

A subscription's servers connect as one group, and a group runs on one engine: the one that carries
every protocol in it. VLESS, VMess, Trojan, Shadowsocks, SOCKS5 and HTTP proxies run on xray. Everything else
runs on mihomo, which carries all of those but HTTP proxies.

So a single Hysteria2, TUIC, AnyTLS, WireGuard or AmneziaWG entry moves **all** the servers in that
subscription from xray to mihomo, and an HTTP proxy alongside one of those leaves the group with no
engine that carries it all. The two accept different options: `mux` and `xudp` are xray-only, and the available uTLS
fingerprints and balancer strategies differ. If your VLESS servers are tuned for xray, serve the others
as a separate subscription.

### The awg engine is chosen only if the user asks for it

WireGuard and AmneziaWG are carried by two engines: mihomo and a dedicated awg engine. The client picks
mihomo for them. The awg engine is a plain L3 tunnel that ignores routing rules and takes a single
plain DNS resolver; mihomo carries the same links with both intact.

The user can pin the awg engine in settings. With it pinned, your routing rules and `domainStrategy`
have no effect for that connection. Android `app:` rules still apply. The awg engine uses the first
plain resolver in your `dns.servers`. Nothing you send changes the choice; it is the user's switch.

## Body formats

| Body | Read as |
|---|---|
| Base64 | The whole body, base64-encoded, decoding to one link per line. URL-safe base64 (`-` and `_`) and missing padding are both accepted |
| Plain text | One link per line. Blank lines are ignored |
| Clash / mihomo YAML | A `proxies:` document, read for its server list. Clash routing (`rules:`, `proxy-groups:`) is not translated — deliver routing through a [routing profile](routing.md) |
| A raw WireGuard or AmneziaWG `.conf` | One server. AmneziaWG is recognised by its obfuscation parameters (`Jc`, `Jmin`, `Jmax`, `S1`–`S4`, `H1`–`H4`, `I1`–`I5`) |

A body containing `[Interface]` anywhere is read entirely as one `.conf`, so a config cannot be mixed
with links. To serve several AmneziaWG locations, use one `awg://` line per server.

## Server names

Names come from the URL fragment, which is decoded, so `#🇩🇪 Germany` and
`#%F0%9F%87%A9%F0%9F%87%AA%20Germany` both arrive correctly.

The first flag emoji anywhere in the name selects the server's country icon and is removed from the
name shown next to it, so the flag is never drawn twice. A second flag and every other emoji stay as
text. Only real regional-indicator pairs count, not two-letter prefixes: `US` inside `RUSSIA` would
otherwise match.

There is no provider icon and no icon URL: nothing is fetched to render a subscription. Use emoji in
the title to stand out.

## Metadata

Every parameter below arrives as an HTTP response header or as a body line prefixed with `#`. The
header wins over the body, and in-body lines never appear in the server list.

=== "Headers"

    ```http
    HTTP/1.1 200 OK
    profile-title: My VPN
    subscription-userinfo: upload=0; download=2153701362; total=107374182400; expire=1790951622
    profile-update-interval: 12
    support-url: https://t.me/example_support
    profile-web-page-url: https://example.com/account
    ```

=== "In the body"

    ```
    #profile-title: My VPN
    #subscription-userinfo: upload=0; download=2153701362; total=0; expire=1790951622
    vless://uuid@server1.example.com:443#🇩🇪 Germany
    ```

| Parameter | Value | Effect |
|---|---|---|
| `profile-title` | text or `base64:…` | The name users see; subscriptions cannot be renamed. It shares a row with the traffic bar and is truncated to fit, so target 25 characters |
| `subscription-userinfo` | `key=value; …` | Traffic and expiry, below |
| `profile-update-interval` | whole hours | How often to re-fetch, when the user leaves the subscription's interval on Auto. Out-of-range values fall back to the client's own interval. Not a polling channel — a subscription is a server list |
| `support-url` | URL | Adds a support button to the subscription header. An invalid URL hides the button |
| `profile-web-page-url` | URL | Adds an account or website button. Same validation |
| `routing` | the profile, base64 of it, a link, or `off` | A [routing profile](routing.md) |
| `routing-enable` | `0`, `off` or `false` | Withdraws your rules, as `routing: off` does. Any other value has no effect |
| `subscription-refill-date` | Unix seconds | When the traffic quota next resets, drawn as a date. It survives `subscription-userinfo: 0` |
| `new-url` | URL | The subscription has moved. The user confirms before the stored URL changes |
| `new-domain` | host | The same, replacing only the host |
| `fallback-url` | URL | Kept from the last response that names it, and tried when the primary URL fails. It never replaces the subscription's address |
| `announce` | text or `base64:…` | One line in the notification centre, as plain text marked as yours, at most 200 characters. See [For providers](index.md#what-this-client-does-not-do) |

`base64:` values are decoded as UTF-8; a value that fails to decode is used verbatim.
`announce-url`, `banner-*`, `sub-info-*`, `sub-expire*` and `premium-url` are ignored.
`subscription-name`, `homepage` and `content-disposition` are accepted as fallbacks for
`profile-title` and `profile-web-page-url`.

Set both `support-url` and `profile-web-page-url`. When a refresh is rejected or payment is required,
the status line tells the user to contact you, and those buttons are the only way to. See
[Responses and errors](responses.md).

### Traffic and expiry

```
subscription-userinfo: upload=0; download=2153701362; total=107374182400; expire=1790951622
```

| Field | Meaning |
|---|---|
| `upload`, `download` | Bytes. The client shows **upload + download** as used traffic |
| `total` | Byte limit. `0` means unlimited, and the bar renders as unmetered rather than as full |
| `expire` | Unix seconds. A value above `32000000000` is read as milliseconds |

Used traffic at or over `total` turns the bar and its label red. An `expire` in the past marks the
subscription expired. Neither stops anything: the servers stay usable until you stop serving them.
`subscription-userinfo: 0` hides the traffic block entirely.

## The request the client makes

```http
GET /your/path HTTP/1.1
User-Agent: GlitchVPN/<version> (<platform>)
Accept: */*
x-hwid: <random uuid, generated when the app was installed>
```

Serve the subscription over `https`. A plain `http` URL, or one at an address on the user's own
network, is accepted with a warning that the connection is insecure: over `http` the request, token
and all, travels in the clear. An `https` URL that redirects to `http` is refused.

No device model, no OS version, no locale, no hardware fingerprint. The user can switch `x-hwid` off;
a subscription cannot switch it on. Reinstalling produces a new identifier, and two installs on one
machine are two identifiers. See [Identifying devices](devices.md).

## Failure behaviour

One bad entry never discards the batch: unparseable lines are reported individually with the reason,
and every valid server still loads.

A failed fetch keeps the previous server list, and the header shows the last successful update.
[Responses and errors](responses.md) covers which status codes end a subscription, which are retried,
and what the user is told in each case.
