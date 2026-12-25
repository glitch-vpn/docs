# Subscription format

## The request the client makes

```http
GET /abc123token HTTP/1.1
Host: sub.example.com
User-Agent: Glitch/1.0.0-rc.1 (android)
Accept: */*
x-hwid: 8f14e45f-ea2c-4f9c-b1ab-6c5f4d2e7a13
```

Match `Glitch/` followed by the app version and the platform in parentheses, `android` or `windows`.
The user can turn off [`x-hwid`](devices.md). Serve the subscription over HTTPS.
Glitch warns about HTTP and addresses on the user’s network.

In standard settings, Glitch retries a failed direct request through up to three of your servers.
Accept requests for the subscription, routing profile and geo files from those servers’ addresses.
Do not limit these requests by IP.

With a saved list, Glitch sends `If-None-Match` for a stored `ETag` and `If-Modified-Since` for
`Last-Modified`. These headers go only to the initial URL, never to redirect targets or the fallback.
Return `304` only when the subscription, including its metadata, is unchanged.

Glitch stores the validators from whichever address answers, including the [fallback](responses.md#fallback-url),
and sends them to the main address on the next request. Derive `ETag` from the content in the
same way on both hosts. If the hosts number versions independently, one can return `304` for
a list the user does not have.

## Body formats

| Body | What to send |
|---|---|
| Plain text | One server link per line, UTF-8 |
| Base64 | Encode the entire list. Standard and URL-safe alphabets work, with or without padding |
| Clash or mihomo YAML | A top-level `proxies:` list. Send routing separately as a [routing profile](routing.md) |
| Xray JSON | One configuration or a list of configurations with `outbounds` |
| WireGuard or AmneziaWG `.conf` | One configuration with `[Interface]` and at least one `[Peer]` |

The response body limit is **8 MiB**. The limit for a server link or raw configuration is
**65,536 UTF-16 code units**. Glitch skips unreadable entries when others work.
See [responses without usable servers](responses.md#serving-no-servers).

YAML, Xray JSON and a `.conf` can also be sent in base64.
In a list of links, a `.conf` adds one server and ends at the next link. A `.conf` on its own
counts as one configuration even with several `[Interface]` sections.

For YAML and Xray JSON, put [metadata](#metadata) in the HTTP headers.
For YAML, the recognized proxy types are `vless`, `trojan`, `vmess`, `tuic`, `anytls`, `ss`,
`hysteria2`, `hy2`, `wireguard`, `socks5`, `http`, `mieru` and `ssr`. The last two run on mihomo.
Glitch ignores `rules` and `proxy-groups`.

Glitch imports each server in `outbounds` under the name in the Xray configuration’s `remarks`.
These servers run only on xray. Glitch ignores `routing`, `dns` and `inbounds`.
Glitch does not read sing-box JSON.

## Supported protocols

| Protocol | Server link | Engines |
|---|---|---|
| VLESS | `vless://` | xray, mihomo |
| Trojan | `trojan://` | xray, mihomo |
| Shadowsocks | `ss://` | xray, mihomo |
| VMess | `vmess://` with base64 JSON or a URI | xray, mihomo |
| Hysteria2 | `hysteria2://`, `hy2://`. The default port is 443 | xray, mihomo. Port ranges and `mport` require mihomo |
| TUIC | `tuic://` | mihomo |
| AnyTLS | `anytls://` | mihomo |
| WireGuard | `wireguard://` or `wg://` with address and parameters, or `awg://` followed by a base64-encoded `.conf` | mihomo |
| AmneziaWG | Same link formats as WireGuard, with [AmneziaWG settings](#wireguard-and-amneziawg) | mihomo |
| SOCKS5 | `socks://`, `socks5://`, `socks5h://` | xray, mihomo |
| HTTP proxy | `http://`, `https://` | xray |

`socks4://`, `socks4a://`, `ssr://` and Hysteria 1 (`hysteria://`) are unsupported.

### Mixing protocols

Selecting one server by hand leaves the others out of the pool. **Auto** balances up to 50 servers
on one engine. For longer lists it takes the 50 with the best recent ping measurements.

In automatic engine mode, Glitch chooses the engine that carries the most servers and prefers xray
when both carry the whole pool. **Auto** leaves out servers the chosen engine cannot carry.
The user can still select them by hand. Specific transport settings,
[named routes](routing.md#route-by-server-name) and the user’s engine choice can affect the result.

Keep HTTP proxies separate from protocols that require mihomo. An HTTP proxy and a WireGuard
server can each work alone but cannot share one engine. Test the exact links you publish.

### WireGuard and AmneziaWG

```text
wg://0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef@wg.example.com:51820?publickey=abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789&address=10.0.0.2%2F32#Amsterdam
```

Use an explicit port and 32-byte keys in base64 or hexadecimal. Supply the client address as
`address` in a link or `Address` in a `.conf`. Without it, Glitch lists the server but cannot connect.

| Parameter | Accepted alternatives or default |
|---|---|
| Private key before `@` | `privatekey` or `pk` if the login is empty |
| `publickey` | `peerpublickey`, `pub`, `peerpub` |
| `presharedkey` | `psk` |
| `address` | `ip`, `localaddress` |
| `allowedips` | Defaults to `0.0.0.0/0,::/0` |
| `keepalive`, `mtu` | Optional |
| `dns` | Accepted and ignored. Set resolvers in the [routing profile](routing.md#dns) |
| `reserved` | Three comma-separated bytes or their base64 encoding |

A nonempty `jc`, `jmin`, `jmax`, `s1`–`s4`, `h1`–`h4` or `i1`–`i5` identifies an AmneziaWG link.
In a configuration file, Glitch also recognizes `ITime` in `[Interface]`.

To send several configurations, encode each UTF-8 `.conf` separately in URL-safe base64 without
padding, prepend `awg://` and append an optional `#name`. Put each result on its own line.

### SOCKS5 and HTTP proxies

```text
socks5://example:sample@proxy.example.com:1080#SOCKS
https://example:sample@proxy.example.com:8443?sni=proxy.example.com#HTTPS
```

Use an explicit port. The login can be `user:password` or its base64 encoding.
Percent-encode `/` and `@` in a password. Plain SOCKS5 and HTTP expose the login and destination
to the network. An HTTP proxy carries no UDP.

For an HTTP or HTTPS proxy, supply a recognized [metadata](#metadata) field in the subscription.
This also applies to YAML `http` entries. Use an empty path or `/`. The only accepted query keys
are `sni` and `pcs` (the certificate’s SHA-256 digest in hexadecimal).
Glitch refuses HTTPS links with `insecure=1`, `allowInsecure=1` or `allow_insecure=1`.

For a [pasted or imported link](deep-links.md), include a login or a `#name` to distinguish a proxy
from a subscription URL.

## Server names

Put the name after `#`, for example `#Frankfurt` or `#New%20York`. In VMess JSON use `ps`.
The first flag emoji supplies the country icon and disappears from the name. After a leading flag,
Glitch also trims spaces and separators such as `|`, `-`, `–`, `—`, `·`, `:` and `/`.
Without a flag, Glitch can learn the country from the server’s exit address.

Glitch keeps favourites and ping history for an unchanged link or an unambiguous name-only change.
If several old or new links are identical apart from the name, Glitch cannot pair the renames.
Other changes, even reordering query parameters, can create a new server. Update any
[named routes](routing.md#route-by-server-name) when you rename a server.

## Metadata

Use HTTP response headers for every body format. In a plain or base64 list of links you can also
put `#field: value` lines inside the list. Names are case-insensitive. Glitch takes the parsed
header value first, then the body value for each missing field.

```text
#profile-title: Example VPN
#subscription-userinfo: upload=0; download=2153701362; total=107374182400; expire=1893456000
#profile-update-interval: 12
#support-url: https://example.com/support
#profile-web-page-url: https://example.com/account
trojan://example-one@de.example.com:443?security=tls&sni=de.example.com#Frankfurt
```

| Header | Value and effect |
|---|---|
| `profile-title` | Subscription name, up to 128 UTF-16 code units. Plain text or `base64:` followed by UTF-8 text encoded in base64 |
| `subscription-userinfo` | [Traffic and expiry](#traffic-and-expiry) |
| `subscription-refill-date` | Unix timestamp of the next traffic reset |
| `profile-update-interval` | Positive whole hours. Auto defaults to 12 hours if absent or invalid. See [retry schedule](responses.md#retry-schedule) |
| `support-url` | HTTP or HTTPS URL for **Support** |
| `profile-web-page-url` | HTTP or HTTPS URL for **Account** and the first choice for **Renew** |
| `announce` | [Announcement](#announcements) in plain text or `base64:` form |
| `routing` | [Routing profile](routing.md), base64 JSON, routing link or `off` |
| `routing-enable` | `0`, `false` or `off` withdraws the profile |
| `per-app-proxy-mode`, `per-app-proxy-list` | [Android app rules](routing.md#apps-in-and-out-of-the-tunnel) |
| `new-url` | Complete replacement subscription URL. The user confirms the move |
| `new-domain` | Replace just the host, keeping the scheme, port, path and query. Send a bare host. `new-url` takes priority |
| `fallback-url` | [Backup subscription URL](responses.md#fallback-url) for failed requests |

For the name, Glitch tries `profile-title`, then `subscription-name`, then the filename in
`Content-Disposition` (`filename*` before `filename`). For the account page, `homepage` is an alias.
Use `base64:RXhhbXBsZSBWUE4=` for a title that decodes to “Example VPN”.

Repeat the fields you want to keep on each accepted `200`, `204` or `402` response. Missing traffic, dates,
support and account URLs, update interval and fallback are cleared.
Omitting `announce` leaves the message in the user’s notification centre.
An omitted name keeps the existing name. [Routing has separate withdrawal rules](routing.md#withdrawing-your-rules).
A `304` keeps the metadata. On a failed update, valid support and account URLs can still update
those two buttons.

To move a subscription, return `200` with `new-url` and the current server list at the old address.
Keep sending this response until requests to that address stop. Glitch asks each user to confirm.
If they decline, Glitch asks again only after the app restarts.
Accepting the move preserves the list and settings. A redirect leaves the subscription URL unchanged.
Glitch refuses HTTPS to HTTP and public to local moves. See [address restrictions](routing.md#addresses-you-name).

## Traffic and expiry

```http
subscription-userinfo: upload=0; download=2153701362; total=107374182400; expire=1893456000
subscription-refill-date: 1890864000
```

| Field | Meaning |
|---|---|
| `upload`, `download` | Bytes used. Glitch adds them and treats missing or invalid counters as zero |
| `total` | Limit in bytes. Zero, a missing value or an invalid value means unlimited |
| `expire` | Unix timestamp for the end of access. A missing or invalid value means no expiry date |

Use whole numbers in plain decimal digits for `subscription-userinfo`. Glitch ignores values
such as `1.5e9` and `1893456000.0`.

For both dates, send Unix seconds. Glitch treats values above `32000000000` as milliseconds,
discarding fractional seconds. It ignores nonpositive dates and dates after `2100-01-01 00:00:00 UTC`.

`subscription-userinfo: 0` hides usage and expiry. Add can still show `subscription-refill-date`.
Glitch shows traffic and dates on Home and sends no expiry notifications. Reaching the limit
or passing the expiry does not cut off access. Set `profile-web-page-url` to a page where the
user can renew. **Account** opens that page. For an expired subscription [without servers](responses.md#when-add-finds-no-servers),
**Renew** on Home and in Add opens the same page or uses `support-url` if there is no account link.

## Announcements

```http
announce: **Maintenance** on Sunday. [Details](https://example.com/status)
```

Glitch shows up to 300 UTF-16 code units in the notification centre, including markup.
Use `**bold**`, `*italic*` and `[label](https://example.com)`. A link opens after a warning
showing its address. Bare URLs remain text.

Identical text produces no new announcement. Changing the text adds a new message.
Earlier messages stay in the notification centre. You cannot take back an announcement.

Users can disable announcements globally or per subscription. While Glitch is open it can show
the message in the app. In the background Android can display a system notification.

Glitch ignores `announce-url`, `banner-*`, `sub-info-*`, `sub-expire*`, `premium-url` and `hide-*`.
