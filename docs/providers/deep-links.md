# Deep links

A `glitch://` link opens the client with something to import. Put it in a bot, on a page or in a QR code.

| Link | Effect |
|---|---|
| `glitch://add/<url>` | Adds a subscription |
| `glitch://import/<data>` | Adds whatever `data` is: a subscription URL, one or several server links, or a raw `.conf` |
| `glitch://routing/add/<base64>` | Adds a [routing profile](routing.md) as a group of the user's own rules, see [Routing links](#routing-links) |

```
glitch://add/https://sub.example.com/abc123token
glitch://import/vless://uuid@server.example.com:443?security=reality&sni=example.com#🇩🇪 Germany
glitch://routing/add/eyJkaXJlY3QiOlsiZG9tYWluOmV4YW1wbGUuY29tIl19
```

`<data>` may be percent-encoded or base64. A link is one line of at most 64 KiB, so encode a raw `.conf` in
base64.

The system opens only `glitch://` in the client. The user can also paste or scan a bare link, such as
`vless://…`.

## The confirmation

Nothing is stored until the user accepts, and no parameter skips the question.

| Link carries | The user sees |
|---|---|
| A subscription URL | The host, with the rest of the address masked until they ask to see it. An `http` URL, or one on the user's own network, carries a warning |
| One server | Its name, protocol, host and port, and its transport and security settings. Keys and passwords are not shown |
| Several servers | The add field, filled with the text of the link |
| A routing profile | Its rules, see [Routing links](#routing-links) |

The client refuses a link it cannot read, with a message. It ignores a link opened while another waits for an
answer.

## Routing links

The client lists every rule of the profile and asks for a name. It marks and counts the rules that can take
traffic out of the VPN: `direct`, `app:`, `process:` and ranges that cover every address.

When the user accepts, the rules, geo addresses, resolvers and domain strategy become a new group of the
user's own, switched on. The group has no tie to your subscription: updates do not reach it. To keep rules up
to date, [ship them with the subscription](routing.md#how-a-profile-reaches-the-client).

The payload is the profile in base64. The example above decodes to:

```json
{"direct":["domain:example.com"]}
```

One rule or geo address the client cannot accept refuses the whole link, and the message names it. In a
profile delivered by a subscription, only that entry is left out.

| Field | In a link |
|---|---|
| `geoip`, `geosite` | `https` and a public address only |
| `dns.servers`, `dns.directServers` | Public resolvers only. Others are left out |
| `name` | Offered as the group's name |

## What a link cannot do

`connect`, `disconnect` and `toggle` do not exist: a web page that switches the VPN off could see the user's
real address.

Encrypted links are refused, because the client could not show the user what is inside. Publish a plain
`https://` URL or a `glitch://add/` link.

## QR codes

Every link above works as a QR code. A code with a subscription URL is a password in a picture, and
screenshots get forwarded. Give each user their own URL, one you can revoke.
