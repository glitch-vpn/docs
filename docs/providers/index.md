# For providers

A standard subscription endpoint works with Glitch as it is.

## A working subscription

Return a list of links, one per line, plain or base64, and set two headers:

```http
HTTP/1.1 200 OK
profile-title: Example VPN
subscription-userinfo: upload=0; download=2153701362; total=107374182400; expire=1790951622

vless://uuid@server1.example.com:443?security=reality&sni=example.com#🇩🇪 Germany
vless://uuid@server2.example.com:443?security=reality&sni=example.com#🇳🇱 Netherlands
```

Everything else is optional:

- [Subscription format](subscription.md): protocols, body formats, headers
- [Responses and errors](responses.md): which status codes end a subscription, and what the user sees
- [Routing profiles](routing.md): rules you ship with a subscription
- [Geo databases](geo.md): `.dat` files
- [Deep links](deep-links.md): `glitch://`
- [Identifying devices](devices.md): `x-hwid`

## What this client does not do

**Identify the hardware.** `x-hwid` is a random identifier made when the app is installed. A reinstall
makes a new one, and the user can switch it off. See [Identifying devices](devices.md) before you set a
device limit.

**Enforce your limits.** The client shows traffic and the expiry date and cuts nothing off. To stop a
subscription, stop serving it.

**Show banners.** Your `announce` appears in the notification centre under your name: up to 300 characters,
with `**bold**`, `*italic*` and `[text](address)` links. A link opens after a warning that shows the
whole address. A new announcement also arrives as a system notification on Android, and as a message in
the app while it is open. The user can turn announcements off, yours or everyone's.

## What the user controls

- Where traffic goes when no rule matches it: through the VPN or direct.
- Whether IPv6 and UDP are blocked.
- Whether your rules apply, and in what order with the user's own. The user can also edit your rules; your
  next profile replaces the edits.
- Which DNS server is used. See [DNS](routing.md#dns).

The client ignores parameters that try to set these.
