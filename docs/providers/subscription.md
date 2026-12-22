# Subscription format

A subscription is a URL the user adds to the client. The client reads the servers from the body and everything else from
the response headers, and fetches the URL again on a schedule.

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
| AmneziaWG | `awg://`, `wireguard://` or `wg://` with AmneziaWG parameters, or a raw `.conf` in the body | mihomo |
| WireGuard | `wireguard://`, `wg://`, or a raw `.conf` in the body | mihomo |
| SOCKS5 | `socks://`, `socks5://`, `socks5h://` | xray, mihomo |
| HTTP proxy | `http://`, `https://` | xray |

`socks4://`, `ssr://` and `hysteria://` (version 1) are not supported.

A link the client cannot read never costs the user the rest: the client skips it and loads the other servers.

### Links the client reads like the rest of the field

**WireGuard:** `wireguard://<private key>@host:port?publickey=…&address=…#name`. The port is required, and a link without
an address gets none.

| Parameter | Other names |
|---|---|
| private key, in the login | `privatekey`, `pk` |
| `publickey` | `peerpublickey`, `pub`, `peerpub` |
| `presharedkey` | `psk` |
| `address` | `ip`, `localaddress` |
| `allowedips`, by default `0.0.0.0/0, ::/0` | |
| `keepalive`, `mtu`, `dns` | |
| `reserved`: `a,b,c` or base64 of three bytes | |

Any of `jc`, `jmin`, `jmax`, `s1`–`s4`, `h1`–`h4` or `i1`–`i5` makes it AmneziaWG.

**SOCKS5:** `socks5://user:pass@host:port#name`. The login may also be base64 of `user:pass`.

**HTTP proxy:** `http://user:pass@host:port#name`, or `https://` for a proxy behind TLS, with `sni` and `pcs` (a pinned
certificate). An `https://` link with `insecure=1`, `allowInsecure=1` or `allow_insecure=1` is refused. An HTTP proxy
carries no UDP, so UDP is dropped.

- An `http://` or `https://` line counts as a server only when the response carries one of your subscription headers or a
  metadata line. It needs a port, an empty path or `/`, and no parameters but `sni` and `pcs`.
- Percent-encode `/` and `@` in a password. The login ends at the last `@`, and a link with a bare `/` or `@` in the
  login is refused, unless the login is base64 of `user:pass` or a WireGuard key.
- `socks5://` and `http://` send the login and every destination in the clear. The client marks such a server as
  unencrypted.

### What you mix decides which engine runs the whole subscription

The servers of a subscription connect as one group, on one engine. VLESS, VMess, Trojan, Shadowsocks, SOCKS5 and HTTP
proxies run on xray. One Hysteria2, TUIC, AnyTLS, WireGuard or AmneziaWG server moves the whole group to mihomo.

- `mux` and `xudp` work only on xray. The uTLS fingerprints and balancer strategies differ too. If your VLESS servers are
  tuned for xray, serve the others as a separate subscription.
- mihomo does not carry HTTP proxies. A group that holds both has no engine for all of it.

### At most 50 servers balance at once

In a larger subscription, Auto uses the 50 servers with the best last ping. The user can still pick any server by hand.

## Body formats

| Body | Read as |
|---|---|
| Base64 | The whole body in base64, one link per line inside. URL-safe base64 and missing padding are fine |
| Plain text | One link per line |
| Clash / mihomo YAML | The servers in `proxies:`. The client does not read `rules:` and `proxy-groups:`, so send rules as a [routing profile](routing.md) |
| A raw WireGuard or AmneziaWG `.conf` | One server. `Jc`, `Jmin`, `Jmax`, `S1`–`S4`, `H1`–`H4` or `I1`–`I5` make it AmneziaWG |

A body with `[Interface]` anywhere is read as one `.conf`, so you cannot mix a config with links. For several AmneziaWG
servers, send one `awg://` line each.

A response over 8 MB counts as a failed update. A link may be up to 64 KiB.

## Server names

The name is the URL fragment, percent-encoded or not: `#🇩🇪 Germany`.

The first flag emoji becomes the server's country icon and leaves the name, together with a separator after it (`|`, `-`,
`·`, `:`, `/`). Other emoji stay. The client does not guess a country from letters. A server without a flag gets the
country of its exit once the user has connected through it.

If you change only the name, the server keeps its place in the user's favourites. Any other change in the link makes it a
new server.

## Metadata

Send each parameter as a response header or as a body line that starts with `#`. The header wins over the body.

=== "Headers"

    ```http
    HTTP/1.1 200 OK
    profile-title: Example VPN
    subscription-userinfo: upload=0; download=2153701362; total=107374182400; expire=1790951622
    profile-update-interval: 12
    support-url: https://t.me/example_support
    profile-web-page-url: https://example.com/account
    ```

=== "In the body"

    ```
    #profile-title: Example VPN
    #subscription-userinfo: upload=0; download=2153701362; total=0; expire=1790951622
    vless://uuid@server1.example.com:443#🇩🇪 Germany
    ```

| Parameter | Value | Effect |
|---|---|---|
| `profile-title` | text or `base64:…` | The name of the subscription. The user cannot change it. Up to about 25 characters fit |
| `subscription-userinfo` | `key=value; …` | [Traffic and expiry](#traffic-and-expiry) |
| `subscription-refill-date` | Unix seconds | The date the traffic resets. Shown even with `subscription-userinfo: 0` |
| `profile-update-interval` | whole hours, 1 or more | How often to update while the user leaves the interval on Auto. Without it, or with any other value, every 12 hours |
| `support-url` | URL | The **Support** button. An invalid URL hides it |
| `profile-web-page-url` | URL | The **Account** button. An invalid URL hides it |
| `announce` | text or `base64:…` | Your announcement in the notification centre, up to 300 characters. A response without it withdraws the last one. See [what it can hold](index.md#what-this-client-does-not-do) |
| `routing` | a profile, base64 of it, a link, or `off` | Your [routing profile](routing.md) |
| `routing-enable` | `0`, `off` or `false` | Withdraws your rules, as `routing: off` does. Other values do nothing |
| `per-app-proxy-mode`, `per-app-proxy-list` | see the page | [Android apps in and out of the VPN](routing.md#apps-in-and-out-of-the-tunnel) |
| `new-url` | URL | The subscription has moved. The client asks the user before it changes the address. An `https` subscription cannot move to `http`, nor a public one to the user's own network |
| `new-domain` | host | The same, for the host alone. `new-url` wins when you send both |
| `fallback-url` | URL | A second address to try [when the first one fails](responses.md#the-fallback-is-always-tried). The client keeps it until a response comes without it |

A `base64:` value is UTF-8 text. Without `profile-title` the client takes `subscription-name`, then the file name in
`content-disposition`. Without `profile-web-page-url` it takes `homepage`. It ignores `announce-url`, `banner-*`,
`sub-info-*`, `sub-expire*` and `premium-url`.

Set both `support-url` and `profile-web-page-url`. When an update is refused or a payment is due, they are how the user
reaches you. **Renew** on the notice about an ending subscription opens `profile-web-page-url`, or `support-url` without
it.

### Traffic and expiry

```
subscription-userinfo: upload=0; download=2153701362; total=107374182400; expire=1790951622
```

| Field | Meaning |
|---|---|
| `upload`, `download` | Bytes. The client shows their sum as used traffic |
| `total` | The limit in bytes. `0` is unlimited |
| `expire` | Unix seconds. A value above `32000000000` is read as milliseconds |

At the limit the traffic bar turns red, and after `expire` the subscription is marked as expired. The servers keep working
until you stop serving them.

The client notifies the user 3 days and 1 day before `expire`, and when it passes. The user can turn these notices off.

`subscription-userinfo: 0` hides the traffic and the expiry date.

## The request the client makes

```http
GET /your/path HTTP/1.1
User-Agent: Glitch/<version> (<platform>)
Accept: */*
x-hwid: <random uuid, made when the app was installed>
```

`<platform>` is `android` or `windows`. If your panel picks a format by `User-Agent`, match `Glitch/`.

The client adds `If-None-Match` and `If-Modified-Since` when your last answer had an `ETag` or `Last-Modified`. The user
can switch `x-hwid` off, see [Identifying devices](devices.md).

Serve the subscription over `https`. The client warns the user about an `http` address or one on their own network, and
refuses a redirect from `https` to `http`.

[Responses and errors](responses.md) says what the client does with each status code.
