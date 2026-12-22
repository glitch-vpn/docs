# Glitch VPN

Glitch VPN is an open-source VPN client for Android and Windows, with no accounts and no backend of
its own. You bring the servers: a subscription link your provider gave you, or a config you paste in.

The app connects only to:

- your servers;
- the subscription URLs you added;
- the geo files your own rules or a routing profile name;
- a routing-profile address a subscription names;
- an IP echo service, with one request per connection, through the tunnel;
- when the user starts a diagnostics run for a provider's support, that provider's servers and the
  check addresses the user can see and change, always through the server under test;
- GitHub Releases, when the user taps Check for updates.

It sends no telemetry, no analytics and no crash reports, not behind a flag and not opt-in.

## For providers

- **[Subscription format](providers/subscription.md)** — protocols, body formats, metadata headers
- **[Responses and errors](providers/responses.md)** — status codes, and what each one tells the user
- **[Routing profiles](providers/routing.md)** — rules you can ship with a subscription
- **[Geo databases](providers/geo.md)** — serving `.dat` files, and the tag trap to avoid
- **[Deep links](providers/deep-links.md)** — `glitchvpn://`
- **[Identifying devices](providers/devices.md)** — what `x-hwid` is, and what it is not

## Source

[glitch-vpn/glitch](https://github.com/glitch-vpn/glitch) on GitHub.
