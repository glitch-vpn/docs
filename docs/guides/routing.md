# Routing

Open **Settings** › **Routing** to choose which sites and apps use the VPN.

??? question "Why do I see groups instead of Add rule?"
    You’re in advanced settings. Open **Settings** on your phone or **Settings** › **General** on Windows. Turn off **Advanced settings** and go back to **Routing**. Enabled groups still apply to [the servers you chose](priority.md).

On Android TV you can [choose a DNS server](dns.md#tv), [block ads and trackers](block-ads.md#tv), [exclude apps](bypass-app.md#tv) or [choose which apps use the VPN](only-selected.md#tv).

## Exceptions and blocks

To use the VPN for most sites and apps, select **All through VPN** and add exceptions. If you only need the VPN for a few sites or apps, choose **Selected only** and add them to the list. Glitch reconnects automatically if the changes affect your current connection.

- [Bypass the VPN for a website or app](bypass.md)
- [Exclude an app from the VPN](bypass-app.md)
- [Use the VPN only for the apps you choose](only-selected.md)
- [Use the VPN for one site](only-site.md)
- [Block a site while the VPN is on](block-site.md)
- [Block ads and trackers](block-ads.md)
- [Bypass the VPN for sites in one country](route-country.md)
- [Bypass the VPN for an IP address or range](route-address.md)

## Provider rules

On your phone or Windows, open a group under **Provider rules** to see the rules your provider sent. The switch beside its name turns the whole group on or off.

??? question "Why are some of my provider’s rules missing?"
    Glitch leaves out some rules that bypass the VPN for too many sites, including single-character keywords and patterns that match unrelated sites. Glitch keeps the other usable entries.

If you and your provider have different rules for the same site, use **Priority** to choose which list Glitch checks first. Select **My rules** for your list or **Provider rules** for theirs. [Check which rules apply to a server](priority.md).

## Use a different server

- [Choose a server for one site](route-to-server.md)
- [Use a chain of servers for one site](route-chain.md)

## Advanced rules { #matchers }

To choose precisely what a rule matches, turn on **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows. Then return to **Routing**.

For a site you visit by name, use a domain rule. By default, an IP rule only matches connections made to the address itself. [What happens if several rules match?](rules.md#order)

- [Bypass the VPN for a domain and its subdomains · `domain`](rule-domain.md)
- [Create a rule for one exact hostname · `full`](rule-full.md)
- [Block sites by part of a domain name · `keyword`](rules.md)
- [Block trackers with numbered hostnames · `regexp`](rule-regexp.md)
- [Block a category of sites · `geosite`](rule-geosite.md)
- [Use the VPN for an address range · `ip/cidr`](rule-ip.md)
- [Bypass the VPN for a country’s IP ranges · `geoip`](rule-geoip.md)
- [Bypass the VPN for an Android app · `app`](rule-app.md)
- [Keep a Windows program offline while the VPN is on · `process`](rule-process.md)

[Which rules apply to a server?](priority.md) · [Copy or transfer routing rules](profiles.md) · [Routing Inspector](inspector.md)
