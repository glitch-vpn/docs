# Deep links

To open Glitch with a subscription ready to add, put the complete URL after `glitch://add/`.

```text
glitch://add/https://sub.example.com/abc123token
```

For a website or bot, see [A button for your users](your-users.md).

## Import formats

| Link | Payload |
|---|---|
| `glitch://add/<data>` | Subscription URL or server configuration |
| `glitch://import/<data>` | Same inputs as `add/` |
| `glitch://routing/add/<data>` | [Routing profile](#routing-links) for a group of the user’s own |

A link must fit on one line, up to 65,536 UTF-16 code units including the prefix.
For `add/` and `import/`, Glitch tries the payload as written, then percent-decoded, then
base64-decoded. Use UTF-8 and URL-safe base64 without padding for multiline data such as
a WireGuard configuration or several server links, one per line.

### Subscription URL with a query

Percent-encode the entire subscription URL once to keep the query inside the payload.
This example imports `https://sub.example.com/abc123token?format=links&lang=en`.

```text
glitch://add/https%3A%2F%2Fsub.example.com%2Fabc123token%3Fformat%3Dlinks%26lang%3Den
```

Use a path for the subscription. An HTTP or HTTPS address with a login or name that fits the
[proxy link format](subscription.md#socks5-and-http-proxies) imports a proxy instead.

### One server

```text
glitch://import/trojan://example-one@de.example.com:443?security=tls&sni=de.example.com#Frankfurt
```

The user can also paste or scan a bare subscription URL or server link. Send one subscription
URL per message. With several different subscription URLs, **Add configuration** shows
**Only one link is allowed**.

Use `glitch://` to launch the installed app from a page. The scheme has no `connect`,
`disconnect` or `toggle` command. Glitch also reads `happ://` and `incy://` imports pasted
into the app. Encrypted import links are refused.

### A bot button that opens a web page

Put the complete, percent-encoded deep link in one query parameter. When the user pastes
this HTTPS address into Glitch and selects **Add**, Glitch fetches the subscription
at `sub.example.com` without opening the web page.

```text
https://example.com/open?link=glitch%3A%2F%2Fimport%2Fhttps%3A%2F%2Fsub.example.com%2Fabc123token
```

For users who open the page in a browser, include an [Open in Glitch button](your-users.md#website).

## The confirmation

When a link opens Glitch or the user scans a QR code, Glitch asks for confirmation.
No link parameter can skip this step. Glitch can ignore a second link until the import finishes.

| Input | What the user can check |
|---|---|
| Subscription | Scheme, host and port. The rest is masked by default. HTTP and local addresses carry a warning |
| One server | Name, protocol, host, port and available settings such as transport, SNI and path |
| Several servers | The list in the Add screen |
| Routing profile | Rules and proposed group name |

If the first request returns no servers, the subscription can remain saved.
See [what Add shows and when Glitch tries again](responses.md#when-add-finds-no-servers).

## Routing links

```text
glitch://routing/add/eyJkaXJlY3QiOlsiZG9tYWluOmV4YW1wbGUuY29tIl19
```

The payload is the following UTF-8 JSON object in base64. `routing/onadd/` also works.

```json
{"direct":["domain:example.com"]}
```

Glitch suggests `name` or, if absent, the host of a supplied geo URL. The user reviews the
rules and names the group. Glitch highlights `direct` rules, `app:` and `process:` entries and
ranges covering an entire address family.

| Field | Import rule |
|---|---|
| `reject`, `direct`, `proxy` | An invalid rule rejects the link. Duplicates keep the first entry in `reject`, `direct`, `proxy` order |
| `routes` | Rejected, even as an empty list. [Named targets](routing.md#route-by-server-name) require a subscription |
| `geoip`, `geosite` | Use public HTTPS URLs with ASCII hosts. A disallowed URL rejects the link |
| `dns.servers`, `dns.directServers` | Use public resolvers. Glitch drops disallowed entries and strips URL fragments |
| `domainStrategy` | Glitch drops unknown values |

The group starts enabled and belongs to the user. Your subscription updates cannot change it.
To maintain the rules yourself, [send the profile with the subscription](routing.md#how-a-profile-reaches-the-client).
`glitch://autorouting/add/` works only inside a subscription response.

## QR codes

For a subscription QR code, encode just the private HTTPS URL or the complete `glitch://add/` link.
Use a short URL and give each user a separate, revocable link. Anyone with a copy of the QR code
can read the URL.
