# Glitch

Glitch is a VPN client. Add a subscription link from your provider, or a config of your own.

[I got a link from my provider](guides/connect.md){ .md-button .md-button--primary }
[I run a VPN service](providers/index.md){ .md-button }

## Guides

- [Install or update Glitch](guides/install.md)
- [Add a subscription and connect](guides/connect.md)
- [My own servers](guides/own-servers.md)
- [Change server, Auto and ping](guides/change-server.md)
- [It doesn't connect, or sites don't open](guides/not-working.md)
- [Choose which sites and apps use the VPN](guides/routing.md)
- [Share the VPN with a TV or console over Wi-Fi](guides/hotspot.md)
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

- your servers;
- the subscription URLs you added, and the fallback URL a subscription names;
- the address of a routing profile, when a subscription names one;
- v2fly’s releases on GitHub to check for updates to the built-in geo files in use, about every
  30 days for address lists and every 7 days for domain lists;
- geo file addresses you or your provider specify for active rules;
- a DNS server: `1.1.1.1`, unless you choose another;
- the ping address: `https://www.google.com/generate_204`, unless you change it;
- Cloudflare, or ipify when Cloudflare does not answer, to show your exit's IP and country. The app asks
  through the VPN when you connect, change server or get the connection back;
- GitHub Releases, at most once a day, to look for a new version. Turn it off in **Settings** ›
  **Notifications** › **App updates**;
- your other device, while you send a config to it over the local network;
- when you run diagnostics for a provider's support: that provider's servers and, through them, the check
  addresses you can see and change.

It sends no telemetry, analytics or crash reports.

## Source

[glitch-vpn/glitch](https://github.com/glitch-vpn/glitch) on GitHub.
