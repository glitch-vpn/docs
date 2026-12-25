# Routing

Start with what you want to change. On a phone or Windows, use **Settings** › **Routing**. If you see groups instead of **Add rule** at the top, turn off **Advanced settings** for the simple lists. Your rules stay saved.

On Android TV you can [block ads and trackers](block-ads.md), [exclude apps](bypass-app.md) or [choose which apps use the VPN](only-selected.md).

## Exceptions and blocks

With **All through VPN**, list exceptions. With **Selected only**, list what should use the VPN. Changing modes changes the default for other traffic.

- [Open a bank website directly](bypass.md)
- [Keep one browser outside the VPN](bypass-app.md)
- [Use the VPN only for selected apps](only-selected.md)
- [Use the VPN for a work portal](only-site.md)
- [Block a distracting site](block-site.md)
- [Block ads and trackers](block-ads.md)
- [Connect directly to services in one country](route-country.md)
- [Exclude an IP address or network](route-address.md)

## A different server

- [Pick an exit for one site](route-to-server.md)
- [Connect through two or three servers in order](route-chain.md)

## Advanced rules { #matchers }

Use **Advanced settings** when you need to specify exactly what a rule matches. For conflicts, see [which rule wins](rules.md).

- [Library and all subdomains · `domain`](rule-domain.md)
- [One exact catalogue hostname · `full`](rule-full.md)
- [Names containing a fragment · `keyword`](rules.md)
- [Numbered trackers · `regexp`](rule-regexp.md)
- [Domains from a category · `geosite`](rule-geosite.md)
- [A work network by address range · `ip/cidr`](rule-ip.md)
- [A country’s addresses without a domain list · `geoip`](rule-geoip.md)
- [Android app in a group · `app`](rule-app.md)
- [Block a Windows executable · `process`](rule-process.md)

[Group priority](priority.md) · [Import a profile](profiles.md) · [Check a request](inspector.md)
