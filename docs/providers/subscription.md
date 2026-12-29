# Subscription format

## The request the client makes

```http
GET /abc123token HTTP/1.1
Host: sub.example.com
User-Agent: Glitch/1.0.0 (android)
Accept: */*
x-hwid: e76b4f291d803a5c67f2b9190dc43ea8
```

Match `Glitch/` followed by the app version and the platform in parentheses, `android` or `windows`.
The user can change [`x-hwid`](devices.md) or turn off sharing. Serve the subscription over HTTPS.
Glitch warns about HTTP and addresses on the user’s network.

If the connection fails or breaks during a download, Glitch can retry through up to three
of your saved servers by default. An HTTP error on a direct request stops those retries.
Allow requests for the subscription, routing profile and geo files from your servers’ IP addresses.

With a saved list, Glitch sends `If-None-Match` for a stored `ETag` and `If-Modified-Since` for
`Last-Modified`. These headers go only to the initial URL, never to redirect targets or the fallback.
Return `304` only when the subscription, including its metadata, is unchanged.

After a list from a redirect or [fallback](responses.md#fallback-url), Glitch requests the full
list on the next update.

## Body formats

| Body | What to send |
|---|---|
| Plain text | One server link per line, UTF-8 |
| Base64 | Encode the entire list. Standard and URL-safe alphabets work, with or without padding |
| Clash or mihomo YAML | A top-level `proxies:` list. Send routing separately as a [routing profile](routing.md) |
| Xray JSON | One configuration or a list of configurations with `outbounds` |
| WireGuard or AmneziaWG `.conf` | One configuration with `[Interface]` and at least one `[Peer]` |

The response body limit is 8 MiB. Send at most 20,000 servers per response, including
[placeholders](responses.md#serving-no-servers). Exceeding either limit
[rejects the whole list](responses.md#oversized-responses).
Each server link or raw WireGuard configuration must fit
in 65,536 UTF-16 code units. Glitch skips unreadable entries when others work.
See [responses without usable servers](responses.md#serving-no-servers).

YAML, Xray JSON and a `.conf` can also be sent in base64.
In a list of links, a `.conf` adds one server and ends at the next link or configuration. A `.conf` on its own
counts as one configuration even with several `[Interface]` sections.

For YAML and Xray JSON, put [metadata](#metadata) in the HTTP headers.

In YAML, use `vless`, `trojan`, `vmess`, `tuic`, `anytls`, `ss`, `hysteria2`, `hy2`,
`wireguard`, `socks5`, `http`, `mieru` or `ssr`. The last two require mihomo, as do some
entries with `xhttp-opts`. For VLESS and VMess, put the TLS server name in `servername`.

Glitch does not apply YAML `rules` or `proxy-groups`. Set `dialer-proxy` to the name of
another proxy in the file. The name must be unique across proxies and groups. A group
cannot be a relay. Keep WireGuard and HTTP proxies out of `dialer-proxy` chains.

In Xray JSON, name the relay in `streamSettings.sockopt.dialerProxy`. Glitch skips outbounds
with nonempty `proxySettings`. Relays, `freedom`, `blackhole`, `dns` and `loopback` have no
separate rows. Glitch names servers after `remarks`, appending each outbound’s `tag`
when a configuration supplies several servers.
Glitch ignores `routing`, `dns` and `inbounds`. It does not read sing-box JSON.

Xray outbounds require xray, except standalone Hysteria2 outbounds that Glitch can convert
to links. In YAML and Xray JSON, limit each chain to 16 hops including the server.
Allow about 48 KiB of JSON per chain, less for long server names.

## Supported protocols

| Protocol | Server link | Engines |
|---|---|---|
| VLESS | `vless://` with an explicit port | xray, mihomo |
| Trojan | `trojan://` | xray, mihomo |
| Shadowsocks | `ss://` | xray, mihomo |
| VMess | `vmess://` with base64 JSON or a URI | xray, mihomo |
| Hysteria2 | `hysteria2://`, `hy2://`. The default port is 443 | xray, mihomo. Port ranges and `mport` require mihomo |
| TUIC | `tuic://` | mihomo |
| AnyTLS | `anytls://` | mihomo |
| mieru | `mieru://` or `mierus://` | mihomo |
| WireGuard | `wireguard://` or `wg://` with address and parameters, or `awg://` followed by a base64-encoded `.conf` | mihomo |
| AmneziaWG | Same link formats as WireGuard, with [AmneziaWG settings](#wireguard-and-amneziawg) | mihomo |
| SOCKS5 | `socks://`, `socks5://`, `socks5h://` | xray, mihomo |
| HTTP proxy | `http://`, `https://` | xray |

Trojan, TUIC and AnyTLS also default to port 443. A `mieru://` link adds one row per server
in the active profile.

Glitch can list Hysteria 1 servers but cannot connect to them. It skips `socks4://`,
`socks4a://` and `ssr://` links. For ShadowsocksR, send a YAML `ssr` entry.

### Transports and TLS

Use these transport names in the `type` parameter of a server link. In VMess JSON use `net`.

| Protocol | xray | mihomo |
|---|---|---|
| VLESS | `tcp`, `ws`, `grpc`, `httpupgrade`, `xhttp`, `kcp` | `tcp`, `ws`, `grpc`, `httpupgrade`, `xhttp`, `http`, `h2` |
| VMess | `tcp`, `ws`, `grpc`, `httpupgrade`, `xhttp`, `kcp` | `tcp`, `ws`, `grpc`, `httpupgrade`, `h2` |
| Trojan | `tcp`, `ws`, `grpc`, `httpupgrade`, `xhttp`, `kcp` | `tcp`, `ws`, `grpc`, `httpupgrade` |
| Shadowsocks | `tcp`, `ws`, `grpc`, `httpupgrade`, `xhttp`, `kcp` | Plain Shadowsocks or a supported plugin |

VLESS to a public server without TLS, REALITY or VLESS encryption requires mihomo.

With REALITY, xray supports only `tcp`, `grpc` and `xhttp`. On mihomo, use `tcp` or `grpc`
for Trojan and VLESS. VLESS also supports `xhttp`, `http` and `h2` on mihomo.
VMess with REALITY requires xray.

Shadowsocks plugins require mihomo. Set `plugin` in a SIP002 link to `simple-obfs`,
`v2ray-plugin` or `shadow-tls`.

Only mihomo can skip TLS verification with `insecure=1`. To use either engine,
pin the certificate with `pcs` (`pinSHA256` for Hysteria2) and omit `insecure=1`.

For ECH, supply a base64 ECHConfigList in `ech`. A link that asks a specific DNS resolver
for the key requires xray. In Russia, filters drop ECH traffic to Cloudflare, so servers
using the 3x-ui `cloudflare-ech.com+…` preset can fail to answer. For users there, offer
VLESS over TCP with REALITY instead.

### Mixing protocols

The user can select a server or choose **Auto**, which by default favours low ping.
One pool holds up to 50 servers on one engine, even across several subscriptions.
When the list exceeds 50, Glitch normally gives up to ten places to the fastest servers that
answered within six hours of the latest reply, then fills the remaining places by saved ping.

When Glitch chooses the engine, it prefers one that supports the whole pool, favouring xray
if both do. Otherwise it usually picks the engine that supports more of your servers.
Servers that need the other engine remain available for manual selection.
For example, an HTTP proxy and a `wg://` link cannot share a pool.

### Automatic pings

You may see connections from one IP address to many of your servers before the user connects
to the VPN.
Glitch can ping the whole list when the user adds a subscription. A ping requests the user’s
**Ping address** through the server, by default `https://www.google.com/generate_204`.

Before connecting, **Auto** can ping more than 50 servers. It checks when the servers
it can use won’t all fit in one pool, even on a short list split between engines.
It skips the check if ten of those servers (all of them on a shorter list) answered in
the last six hours.
After a disconnect with the link down, it ignores saved replies for this check until a server
answers. Glitch allows six seconds for replies and can connect without one.

Both engines can check the whole pool at once when the VPN starts or connections reset.
While Glitch is open and the device is online, ten seconds without a working connection
can prompt **Auto** to ping servers outside the current pool for up to 30 seconds.
If the link stays down,
Glitch can switch to servers that answer while keeping the active routing groups and geo rules.
It waits five minutes before checking outside the pool again.

Glitch can also ping several servers to choose one for a [download](../guides/downloads.md).
While the Windows Kill switch blocks traffic, Glitch skips the ping after adding a
subscription. **Auto** can still check servers whose settings Glitch recognises as safe.

### Diagnostics

When the user [runs diagnostics](../guides/not-working.md#report), Glitch tests up to
50 servers from the chosen list. It includes the user’s selected server if it belongs to
that list, then prefers servers from **Auto** by ping. Glitch pings the first address in
**Check addresses** through the servers, then tests one server at a time. In this second
step the requests to the check pages carry `User-Agent: GlitchVPN-Diagnostics/1`.

In the report, a `2xx` response passes. Only a custom check can also pass on `301`, `302`, `303`,
`307` or `308` with a single `Location` that resolves to a valid public HTTP or HTTPS address.
Glitch records the status without following the redirect. The report identifies each check
address by scheme, host and port only.

### WireGuard and AmneziaWG

```text
wg://0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef@wg.example.com:51820?publickey=abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789&address=10.0.0.2%2F32#Amsterdam
```

WireGuard links, YAML entries and `.conf` files run on mihomo. For xray, use a `wireguard`
outbound with one peer in Xray JSON. Xray does not carry AmneziaWG.

Use an explicit port and 32-byte keys. In `wg://` and `wireguard://` links, use base64 or
hexadecimal. In a `.conf`, use standard base64 with padding. Supply the client address as
`address` in a link or `Address` in a `.conf`. Without it, the server can appear in the list
but cannot connect. For multiple peers, give each a distinct public key and its own `AllowedIPs`.

| Parameter | Accepted alternatives or default |
|---|---|
| Private key before `@` | `privatekey` or `pk` if the login is empty |
| `publickey` | `peerpublickey`, `pub`, `peerpub` |
| `presharedkey` | `psk` |
| `address` | `ip`, `localaddress` |
| `allowedips` | For one peer, defaults to `0.0.0.0/0,::/0` |
| `keepalive`, `mtu` | Optional |
| `dns` | Accepted and ignored. Set resolvers in the [routing profile](routing.md#dns) |
| `reserved` | Three comma-separated bytes or their base64 encoding |

A nonempty `jc`, `jmin`, `jmax`, `s1`–`s4`, `h1`–`h4` or `i1`–`i5` identifies an AmneziaWG link.
In a `.conf`, put AmneziaWG settings in `[Interface]` or `[Device]`. Values in `[Device]`
take precedence. With a nonzero `HeaderProtectionKey`, set each of `S1` through `S4` to at least 12.

With AmneziaWG 3 and `S4` above zero, your server may receive one empty UDP datagram
inside each tunnel, including during a ping. It goes to `192.0.2.1` on port 9, or
`2001:db8::1` on port 9 if the tunnel has no IPv4 address.

Glitch cannot connect if you combine `J1`–`J3` or `ITime` from AmneziaWG 1.5 with any
of the 3.x settings `HeaderProtectionKey`, `ContentPaddingAddition`,
`RekeyAfterTime`, `RekeyTimeout`, `RejectAfterTime`, `KeepaliveTimeout`, `MaxHandshakeAttempts`,
`RandomTrailers` or `DisableCookies`.

To send several configurations, encode each UTF-8 `.conf` separately in URL-safe base64 without
padding, prepend `awg://` and append an optional `#name`. Put each result on its own line.
Glitch also reads `amneziawg://` with a base64 configuration and `vpn://` exports containing
WireGuard or AmneziaWG client configurations. Service activation and full-access keys are
unsupported.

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
| `routing` | [Routing profile](routing.md) as JSON, base64 JSON, a routing link or `off` |
| `routing-enable` | `0`, `false` or `off` withdraws the profile |
| `per-app-proxy-mode`, `per-app-proxy-list` | [Android app rules](routing.md#apps-in-and-out-of-the-tunnel) |
| `new-url` | Each user’s own [new HTTPS subscription URL](#moving-a-subscription) |
| `new-domain` | Bare ASCII host for the whole panel. Keeps the scheme, port, path and query. `new-url` takes priority |
| `fallback-url` | [Backup subscription URL](responses.md#fallback-url) for failed requests |

For the name, Glitch tries `profile-title`, then `subscription-name`, then the filename in
`Content-Disposition` (`filename*` before `filename`). For the account page, `homepage` is an alias.
For titles and announcements, Glitch reads UTF-8 in headers and `#` lines. For example,
`base64:RXhhbXBsZSBWUE4=` decodes to “Example VPN”.

Repeat the fields you want to keep on each accepted `200`, `204` or `402` response. Glitch clears
missing traffic figures, dates, support and account URLs and the update interval.
Only the primary can change the [fallback](responses.md#fallback-url).
Omitting `announce` leaves the message in the user’s notification centre.
An omitted name keeps the existing name. [Routing has separate withdrawal rules](routing.md#withdrawing-your-rules).
A `304` keeps the metadata but can still [name a new address](#moving-a-subscription).
On a failed update, valid support and account URLs can still update those two buttons.

## Moving a subscription

1. Serve each user’s list at the new HTTPS address.
2. At the old HTTPS address, return `200` with the current list. If only the host changes,
   send `new-domain: new.example.com` for the whole panel. Otherwise, send each user’s own
   link, for example `new-url: https://new.example.com/sub/abc123token`. One shared URL
   gives everyone the same account.
3. Keep sending the list and header for several weeks, and longer than any
   `profile-update-interval` you’ve sent. A closed app or an offline device learns of the move
   only at its next [update](responses.md#retry-schedule). Once you retire the old address,
   users whose devices missed the header need the new link.

Glitch ignores non-ASCII hosts in either header. Use Punycode, for example `.xn--p1ai` for `.рф`.
On a backup response, `new-domain` replaces the host in the primary URL.
Glitch ignores moves from or to HTTP and from a public address to the user’s network.
See [address restrictions](routing.md#addresses-you-name).

The first request to the proposed address carries the same [`x-hwid`](devices.md) if enabled,
without the old address’s cache validators. Repeat any `autorouting` URL you want Glitch to
keep fetching. The previous profile stays in place until you replace or withdraw it.

Glitch tries the new address on each update, even after a `304` or a restart. It switches
without asking the user as soon as the new address supplies servers. While the move is pending,
the old address or its backup can still update the list. An [empty list](responses.md#what-happens-to-the-server-list)
does not clear the servers and a `410` does not stop retries.

To cancel a pending move, serve the list at the old address without a move header.
To bring back devices that already moved, send the old address in a move header from the new one.

Glitch checks the final response for move headers first, even on a refusal or a backup request,
then the first redirect. Without a valid move header, a
[permanent redirect to another host](responses.md#redirects-and-timeouts) can move the subscription.
Glitch tries up to five distinct addresses per update and moves once. If the new list names
another address, Glitch tries it on the next update.

Give each subscription a distinct URL. Glitch merges subscriptions with the same full URL,
including the path and query. It ignores host case, the default port and the name after `#`.
The merge waits until the VPN is idle and Glitch can preserve the user’s routes and edits.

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
Glitch shows traffic and dates on Home. It sends no expiry notifications and does not cut off
access. Set `profile-web-page-url` to your renewal page. For an expired subscription
[without servers](responses.md#when-add-finds-no-servers), **Renew** opens that page
or falls back to `support-url`.

## Announcements

```http
announce: **Maintenance** on Sunday. [Details](https://example.com/status)
```

Glitch shows up to 300 UTF-16 code units in the notification centre, including markup.
Use `**bold**`, `*italic*` and `[label](https://example.com)`. A link opens after a warning
showing its address. Bare URLs remain text.

Repeating the current text produces no new announcement. Changing the text or sending it again
after omitting it adds a new message. The notification centre keeps up to 20 announcements
per provider. You cannot take one back.

Users can disable announcements globally or per subscription. While Glitch is open it can show
the message in the app. In the background Android can display a system notification.

Glitch ignores `announce-url`, `banner-*`, `sub-info-*`, `sub-expire*`, `premium-url` and `hide-*`.
