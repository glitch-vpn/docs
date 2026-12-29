# Glitch

Glitch is a VPN client. Add a subscription link from your provider, or a config of your own.

[I got a link from my provider](guides/connect.md){ .md-button .md-button--primary }
[I run a VPN service](providers/index.md){ .md-button }

## Guides

- [Install or update Glitch](guides/install.md)
- [Connect with a subscription link](guides/connect.md)
- [Add and edit your own servers](guides/own-servers.md)
- [How to switch servers](guides/change-server.md)
- [The VPN won’t connect or websites won’t load](guides/not-working.md)
- [Routing](guides/routing.md) — choose which sites and apps use the VPN
- [Share the VPN over Wi-Fi from Windows](guides/hotspot.md) — for a TV or console
- [All guides](guides/index.md)

## For providers

- [Subscription format](providers/subscription.md): protocols, body formats, headers
- [Responses and errors](providers/responses.md): status codes, and what the user sees for each
- [Routing profiles](providers/routing.md): rules you ship with a subscription
- [Geo databases](providers/geo.md): `.dat` files, and why a tag can be missing
- [Deep links](providers/deep-links.md): `glitch://`
- [Identifying devices](providers/devices.md): `x-hwid`
- [A button for your users](providers/your-users.md): a link that opens Glitch, and guides to send

## What the app connects to

- Your servers. Glitch can ping the whole list when you add a subscription, even before you turn on the VPN. [Auto](guides/change-server.md#auto) can check servers before connecting and while reconnecting.
- The subscription addresses you add and any replacement, fallback, redirect or routing profile addresses the provider supplies. Subscription requests include a random [installation ID](guides/subscriptions.md#hwid) by default.
- GitHub for updates to the built-in v2fly geo files your rules use, about every 30 days for IP lists and every 7 days for domain lists. If an update fails, Glitch checks again daily. Glitch also checks geo file addresses you or your provider specify for active rules.
- The DNS servers you choose or your routing profile specifies. The default is Cloudflare’s `1.1.1.1`. An IPv6-only WireGuard tunnel also uses `2606:4700:4700::1111` by default.
- Glitch looks up VPN server names outside the tunnel. It can ask your device’s DNS server, the one you or a routing profile set, Cloudflare or Google. If a server link specifies a DNS server for an ECH key, Glitch asks it outside the tunnel.
- The [ping address](guides/change-server.md#ping), also used to check the connection, through the server. The default is `https://www.google.com/generate_204`.
- Cloudflare through the server to show your exit IP and country when you connect, change server or get the connection back. If Cloudflare doesn’t answer, Glitch asks ipify for the IP alone.
- GitHub Releases for [app updates](guides/install.md). With **Test versions** on, Glitch also reads the list of releases on GitHub. These requests carry no identifier. Glitch normally checks at most once a day. On Windows, if the automatic check fails outside the VPN, Glitch tries once more when the VPN connects. [Turn off automatic checks](guides/notifications.md#updates).
- Your other device when you transfer a config, logs, a report or routes from the [Routing Inspector](guides/inspector.md) over the local network.
- When you run [diagnostics](guides/not-working.md#report), the servers you’re testing and, through them, the check addresses you can see and change.

When you connect or check a server’s ping, Windows may download missing certificates or Microsoft’s list of trusted roots. Others on your network can read requests sent over plain HTTP.

With [AmneziaWG 3](guides/own-servers.md#wireguard) and `S4` above zero, Glitch sends one empty UDP packet through each tunnel to a reserved address.

On Windows, when the VPN service isn’t running, Glitch can test whether [Kill switch](guides/kill-switch.md) blocks traffic by attempting an empty connection to a reserved address (`192.0.2.1` or `2001:db8::1`).

When you [allow one subscription download](guides/kill-switch.md#download) on Windows, Glitch asks your device’s DNS server for the site’s address outside the VPN. If it gets no answer, it asks the configured DNS servers or, if none are set, Cloudflare and Google over HTTPS.

Glitch sends no telemetry, analytics or crash reports.

## Source

[glitch-vpn/glitch](https://github.com/glitch-vpn/glitch) on GitHub.
