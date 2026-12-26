# Routing

On a phone or Windows, open **Settings** › **Routing**.

??? question "Groups instead of Add rule at the top?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows. Enabled groups still apply to [the servers you chose](priority.md).

On Android TV you can [choose a DNS server](dns.md), [block ads and trackers](block-ads.md), [exclude apps](bypass-app.md) or [choose which apps use the VPN](only-selected.md).

## Exceptions and blocks

With **All through VPN**, list exceptions. With **Selected only**, choose what uses the VPN. If you’re connected, Glitch reconnects automatically after a change.

- [Open a bank website directly](bypass.md)
- [Keep one browser outside the VPN](bypass-app.md)
- [Use the VPN only for selected apps](only-selected.md)
- [Use the VPN for a work portal](only-site.md)
- [Block a distracting site](block-site.md)
- [Block ads and trackers](block-ads.md)
- [Bypass the VPN for sites in one country](route-country.md)
- [Exclude an IP address or network](route-address.md)

## Provider rules

On a phone or Windows, open a group under **Provider rules** to see its entries. Use the switch beside the group to turn it on or off. Under **Priority**, choose **My rules** to check your list first or **Provider rules** to check the provider’s list first. [See which rules apply](priority.md).

## A different server

- [Pick an exit for one site](route-to-server.md)
- [Connect through two or three servers in order](route-chain.md)

## Advanced rules { #matchers }

Turn on **Advanced settings** to choose what a rule matches. By default, IP rules only match connections made by address. For sites opened by name, choose a domain rule. [Which rule wins?](rules.md)

- [Library and all subdomains · `domain`](rule-domain.md)
- [One exact catalogue hostname · `full`](rule-full.md)
- [Block sites by a word in the domain · `keyword`](rules.md)
- [Numbered trackers · `regexp`](rule-regexp.md)
- [Domains from a category · `geosite`](rule-geosite.md)
- [A work network by address range · `ip/cidr`](rule-ip.md)
- [A country’s addresses without a domain list · `geoip`](rule-geoip.md)
- [Android app in a group · `app`](rule-app.md)
- [Block a Windows executable · `process`](rule-process.md)

[Group priority](priority.md) · [Import a profile](profiles.md) · [Check a request](inspector.md)
