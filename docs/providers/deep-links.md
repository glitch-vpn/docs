# Deep links

A deep link hands the client something to import. Put it in a bot, on a page or in a QR code. The
scheme is `glitchvpn://`.

A link from outside the client opens a confirmation, and nothing is stored until the user accepts. No
parameter skips it. See [The confirmation](#the-confirmation).

| Link | Effect |
|---|---|
| `glitchvpn://add/<url>` | Add a subscription by URL |
| `glitchvpn://import/<data>` | Detect what `data` is — a subscription URL, one link, several links, or a raw `.conf` |
| `glitchvpn://routing/add/<base64>` | Add a [routing profile](routing.md) as a group of the user's own rules, see [Routing links](#routing-links) |

```
glitchvpn://add/https://sub.example.com/abc123token
glitchvpn://import/vless://uuid@server.example.com:443?security=reality&sni=example.com#🇩🇪 Germany
glitchvpn://routing/add/eyJkaXJlY3QiOlsiZG9tYWluOmV4YW1wbGUuY29tIl19
```

`<data>` may be percent-encoded or base64. Base64 a raw `.conf`: a multi-line INI does not survive
most places a link gets pasted.

A bare protocol link works too. Paste `vless://…` into the add sheet, or open it if the system routes
it to the client.

## The confirmation

What the confirmation shows depends on the link:

| Link carries | The user sees |
|---|---|
| A subscription URL | The address with everything after the host masked, with the option to show or copy it. An `http` URL, or one at an address on the user's own network, carries a warning |
| One server | Its name, protocol, host and port, and its transport and security settings. Keys and passwords are never shown |
| Several servers | No confirmation of its own: the add field is filled with the link's text, as a paste fills it, and the user adds from there |
| A routing profile | A drawer, see [Routing links](#routing-links) |

A link that cannot be read, or that is encrypted, is refused with a message. A link opened while
another is being confirmed is ignored.

## Routing links

A routing link opens a drawer that asks the user for a name and lists every rule of the profile.
Rules that send traffic outside the VPN (a `direct` rule, an `app:` or `process:` rule, a range
covering the whole address space) are marked and counted.

On Add, the rules, geo addresses, resolvers and domain strategy become a group of the user's own,
named as they chose and switched on. The user can rename, switch off or delete it. The link is never
tied to a subscription, and it never changes the user's other groups.

The payload is the profile in base64. The example above decodes to:

```json
{"direct":["domain:example.com"]}
```

A link has no subscription behind it, so its addresses are held to the strictest rules:

| Field | |
|---|---|
| `geoip`, `geosite` | `https` and public only |
| `dns.servers`, `dns.directServers` | Public resolvers only |
| `name` | Suggested as the group's name; the user can change it |

## No control links

`connect`, `disconnect` and `toggle` are not part of the scheme. A page that controls the tunnel can
uncover the user's real address, or choose which subscription carries their traffic.

## No encrypted links

The client cannot import an obfuscated payload, because the confirmation sheet has nothing to show.
Publish a plain `https://` subscription URL, or a `glitchvpn://add/` link.

## QR codes

Anything above works as a QR code, scanned from the add sheet.

A QR code carrying a subscription URL is a credential in a picture that does not expire, and
screenshots travel further than links do. Use a per-user URL you can revoke.
