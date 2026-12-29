# Routing profiles

## How a profile reaches the client

Send a JSON object in the `routing` response header or on a `#routing:` line in a list of server links.
This example sends one exact host through the VPN and the rest of `example.com` direct.

```http
routing: {"direct":["domain:example.com"],"proxy":["full:mail.example.com"]}
```

For non-ASCII text, send the UTF-8 JSON in base64. Both forms below
send `{"direct":["domain:example.com"]}`.

```http
routing: eyJkaXJlY3QiOlsiZG9tYWluOmV4YW1wbGUuY29tIl19
```

```text
#routing: glitch://routing/add/eyJkaXJlY3QiOlsiZG9tYWluOmV4YW1wbGUuY29tIl19
```

Glitch stores one rule group per subscription. A new group starts enabled at the end of the list.
If **My rules** is last among several groups, your group goes just above it.
Each accepted profile replaces the previous one, including user edits, but preserves
the group’s position and on/off setting.

The rules apply when the group is enabled and the connection uses only servers from that
subscription. If you supply a new profile or withdraw the rules during such a connection,
Glitch reconnects automatically. If **Auto** combines subscriptions, no provider group applies.

## Serving the profile from its own address

```http
routing: glitch://autorouting/add/https://example.com/rules.json
```

Return `200` with the JSON, its base64 encoding or a `glitch://routing/add/` link.
The same [size and time limits](responses.md#redirects-and-timeouts) apply as for the subscription.
Glitch fetches the profile when it receives the address and again when the subscription returns
`304`, even with the group switched off. The profile request has no `x-hwid`.

A failed request, a nested `autorouting` link or `off` at the profile URL leaves the previous profile
in place. If the next full response omits `routing`, Glitch forgets the URL and keeps the rules.
Both `routing` and `autorouting` also accept `onadd/` in place of `add/`.

## Withdrawing your rules

Send `routing: off` or `routing: glitch://routing/off` in the subscription response.
You can also set `routing-enable` to `0`, `false` or `off`. These values take precedence over `routing`.

Glitch keeps the group’s position and on/off setting. It clears the rules, geo URLs, DNS settings
and domain strategy. Omit the [per-app list](#apps-in-and-out-of-the-tunnel) too. Glitch can
still add those app rules to the same group when `routing` is `off`.

## Format

```json
{
  "name": "Example VPN",
  "reject": ["geosite:category-ads-all"],
  "direct": ["domain:example.com", "geoip:de"],
  "proxy": ["full:mail.example.com"],
  "geoip": "https://example.com/geo/geoip.dat",
  "geosite": "https://example.com/geo/geosite.dat",
  "dns": {
    "servers": ["https://dns.example.com/dns-query"],
    "directServers": ["192.0.2.53"]
  },
  "domainStrategy": "ipifnonmatch"
}
```

| Field | Value |
|---|---|
| `name` | Group label. Defaults to the subscription name |
| `reject` | List of destinations to block |
| `direct` | List of destinations to reach outside the VPN |
| `proxy` | List of destinations to send through the selected VPN connection |
| `routes` | [Destinations for specific servers or chains](#route-by-server-name) |
| `geoip`, `geosite` | URLs of [geo databases](geo.md) used by this group |
| `dns.servers`, `dns.directServers` | [DNS resolvers](#dns) for VPN and direct traffic, respectively |
| `domainStrategy` | [When to look up destination addresses](#domainstrategy) |

Supply at least one usable rule, DNS list or domain strategy. A name and file URLs alone are insufficient.
Glitch ignores unknown fields and `dns.hosts`.

Keep the profile within 50,000 rules across all lists, including all `match` entries in `routes`.
Glitch counts recognized rules before it removes duplicates or skips broad matches.
If the profile exceeds this limit or a separate profile download exceeds 8 MiB,
Glitch reports **Subscription is too large** and keeps the previous profile.
The [server list](responses.md#what-happens-to-the-server-list) still updates as usual.

## Route by server name

Use `routes` to send selected destinations through another server in the same subscription.
For example, publish two servers with distinct names.

```text
trojan://example-one@de.example.com:443?security=tls&sni=de.example.com#Frankfurt
trojan://example-two@nl.example.com:443?security=tls&sni=nl.example.com#Amsterdam
```

Send this profile with those links. Traffic to `video.example.com` and its subdomains goes through
Amsterdam. Traffic to `mail.example.com` goes through Frankfurt first and exits in Amsterdam.

```json
{
  "routes": [
    {"server": "Amsterdam", "match": ["domain:video.example.com"]},
    {"chain": ["Frankfurt", "Amsterdam"], "match": ["full:mail.example.com"]}
  ]
}
```

- Use exactly one of `server` or `chain` per route. A chain takes two or three distinct names, entry first.
  Give each hop a different server configuration. Changing only the label does not create another hop.
- All hops must work on the same engine. For xray chains, use VLESS, VMess, Shadowsocks, Trojan
  or Hysteria2 links, or Xray outbounds. Supply [ECH keys](subscription.md#transports-and-tls)
  inline for every hop that uses ECH, including the first.
- `match` is a list of [rule entries](#rule-entries). Glitch skips `app:` and `process:` here.
  If two routes repeat a matcher, the first keeps it.
- Copy the decoded name, including case. Glitch trims and collapses whitespace. `Amsterdam` matches
  `🇳🇱 Amsterdam` too. A flag in the rule must match the flag in the server link. A country learned
  from the exit address does not count.
- Glitch looks up names again on each connection. Keep names stable when you rotate credentials.
  If several servers share a name, `server` uses them as a group. A chain takes the first match for each hop.
- A missing or unsupported target blocks matching traffic. Glitch never shortens a broken chain.
  If the matcher itself needs a missing [geo file](geo.md), the rule is skipped until the file is ready.

| Limit | Scope |
|---|---|
| 256 route objects | One `routes` array |
| 10,000 distinct valid matchers | All `match` lists together. Malformed values can also use space |
| 256 UTF-16 code units | Name after removing the flag and cleaning whitespace. Longer names cannot match |
| 64 target servers, 16 target groups and 16 chains | All active rules in one connection, including the user’s rules |

Standalone [routing links](deep-links.md#routing-links) reject `routes`.

## Rule entries

| Entry | Matches |
|---|---|
| `full:mail.example.com` | Exactly that host |
| `domain:example.com` or `example.com` | That host and all its subdomains |
| `192.0.2.5` or `192.0.2.0/24` | An IP address or CIDR range. IPv6 works too |
| `keyword:video` | A substring of the host |
| `regexp:^video[0-9]+[.]example[.]com$` | A regular expression over the host |
| `geosite:category-ads-all` | A domain list in `geosite` |
| `geoip:de` | An address list in `geoip` |
| `app:com.example.app` | An Android package in VPN mode, in `direct` or `proxy` |
| `process:Example.exe` | A Windows executable, in `reject`, `direct` or `proxy` |

Use lowercase prefixes. `domain:` and `full:` ignore surrounding dots. `keyword:` keeps them.
Glitch accepts `*.example.com` without warning, but it matches nothing. Use `example.com`
for the host and its subdomains.

For an app on both platforms, include both entries. Each platform ignores the other’s entry.

`geosite:` accepts attributes such as `geosite:cn@ads` and names such as `geosite:geolocation-!cn`.
`geoip:!de` matches addresses outside the list and is allowed in `reject`, `proxy` and `routes`.

## Outcomes and precedence

For sites and addresses, the first matching group in the user’s list of enabled groups wins.
Within a group, Glitch checks entries in this order.

1. `full:`
2. `domain:` with two or more labels, more labels first
3. IP addresses and ranges, narrower first
4. `keyword:` and `regexp:`
5. `geosite:`, `geoip:` and single-label suffixes such as `domain:com`

Ties go to `reject`, then `direct`, then `routes` in order, then `proxy`.
A winning block by name also overrides a non-blocking result by address and vice versa.

Windows process rules ignore group order. For the same process, `reject` wins over `direct`,
then `proxy`. A process rule can override a site’s path but cannot override a site block.

Unmatched internet traffic follows the user’s **Catch All** setting, through the VPN by default.
The user also controls IPv6 and UDP blocking. No profile can override those blocks.

## What the client leaves out

Glitch skips invalid entries and shows the number skipped. These include unknown prefixes,
empty values, invalid regular expressions, `app:` in `reject` and IPv4-mapped IPv6 addresses.
In `direct` it also drops inverted `geoip:` entries and ranges that individually or together cover
the public address space of an IP family.

Use specific sites in `direct`. Glitch skips one-character keywords such as `keyword:a`.
It also skips patterns such as `regexp:.*` that match every hostname in a sample of unrelated sites.
Glitch tests each regular expression separately, with and without regard to case.
A skipped exception can leave a broader rule in effect.

Glitch keeps the previous profile if the new one has no usable content, is not a JSON object,
or supplies a non-null rule list of the wrong type. A malformed `routes` field rejects the entire
profile, including a null or oversized list, an invalid target, a repeated hop name or a missing
`match` list. A blank target name or one longer than 288 UTF-16 code units after cleaning is invalid.

## Addresses you name

Use public HTTPS URLs with ASCII hostnames for `geoip`, `geosite`, `autorouting` and `fallback-url`.
If the subscription or a redirect used HTTPS, Glitch refuses HTTP URLs. An HTTPS request cannot
redirect to HTTP. A separately fetched profile also inherits restrictions from its own redirects.
[Subscription moves](subscription.md#moving-a-subscription) require HTTPS at both addresses.

A local address is allowed only when the subscription and the route that delivered the setting
stayed on the user’s network. Glitch checks the written host, including loopback, private,
link-local and shared ranges, single-label names and the following suffixes.

```text
.localhost .local .localdomain .lan .home .home.arpa .internal .intranet .corp .private
```

| Refused address | Result |
|---|---|
| `geoip` or `geosite` | The URL is dropped. The rules inherit the [default file](geo.md#which-file-a-rule-uses) |
| DNS resolver | Glitch skips that resolver |
| `autorouting` | The subscription still loads. The previous rules stay |
| `fallback-url` | Glitch ignores the address. The [primary’s fallback rules](responses.md#fallback-url) apply as if omitted |
| `new-url` or `new-domain` | Glitch ignores the proposed address |

## Apps in and out of the tunnel

To keep a banking app outside the VPN, use `bypass`. Send both headers or the corresponding
`#` lines. They apply in Android VPN mode.

```http
per-app-proxy-mode: bypass
per-app-proxy-list: com.example.browser,com.example.bank
```

Glitch adds one rule per listed app to your subscription’s group. The first app rule in group
order normally wins. Turning the group off also turns off the list. Only the user chooses
between **All through VPN** and **Selected only**.

| `per-app-proxy-mode` | **All through VPN** | **Selected only** |
|---|---|---|
| `bypass` (`direct` rule) | Listed apps go direct | No change |
| `on` (`proxy` rule) | No change | Listed and user-selected apps use the VPN |

Under **Selected only**, your `bypass` rule cannot exclude an app the user selected. If the user
has selected no installed apps and has rules to send sites or addresses through the VPN or block
them, Glitch skips your `on` list so those rules apply in every app. Both exceptions also apply
to `app:` rules in your profile.

Before starting a VPN in **Selected only**, Glitch checks which listed apps are installed.
It skips missing apps. If Android cannot check even one package, Glitch refuses the connection
and shows **VPN failed to start**. This applies to your `on` list and to `app:` entries in `proxy`.

Separate package names with commas. Use at least two dot-separated parts, each starting with a
letter and containing only ASCII letters, digits or underscores. Glitch skips invalid names and
keeps up to 500 distinct names of at most 255 characters each. A list longer than 128,000 characters
is discarded in full. Glitch excludes its own app from the list.

A replacement response without the list removes the list’s rules. The same applies if
`per-app-proxy-mode` is `off`, missing or unknown. A `304` keeps the list.
To withdraw `app:` rules in the profile, replace or withdraw the profile itself.

## DNS

Send up to 16 resolvers each in `dns.servers` and `dns.directServers`, at most 512 UTF-16
code units per entry. Glitch counts extra or overlong entries among those left out.

Use an IP address or hostname with an optional port, or a resolver URL. Both engines accept
`https://` and `tcp://`. Use `tls://` for DNS over TLS on mihomo. On xray, `quic://` works only
for direct lookups. Glitch strips `#` and everything after it. For a public subscription, avoid
local addresses, `system` and `dhcp://`. HTTPS delivery also rules out cleartext HTTP resolvers.

- In standard settings, the default is **Automatic**. To use your resolvers, the user selects
  **Provider** under **DNS server** and connects through your subscription.
- With **Advanced settings** on, Glitch takes each resolver list and the domain strategy separately
  from the highest active group with a usable value for that field.

On mihomo, when a UDP destination needs a lookup, Glitch asks the VPN resolvers through
the server carrying the datagram. Make sure your resolvers are reachable from that server.
WireGuard and AmneziaWG look up names inside their own tunnels.

With **Enable FakeIp** off and **Catch All** set to **direct**, an app can use the
VPN while its DNS queries go direct. Glitch warns under **Enable FakeIp** when an active,
supported app or process rule sends traffic through the VPN.

## domainStrategy

In standard settings, your strategy applies only with **Provider** selected under **DNS server**.
For **Advanced settings**, see [DNS](#dns).

| Value | When xray looks up the IP address for routing |
|---|---|
| `asis` (default) | No extra lookup for a destination given by name |
| `ipifnonmatch` | If the name did not match |
| `ipondemand` | When an address rule needs it |

Values are case-insensitive. Glitch drops unknown values. With **Enable FakeIp** on and **Catch All**
through the VPN, the last two strategies use `dns.servers` for routing lookups and ignore
`dns.directServers`. mihomo ignores `domainStrategy`. Include domain rules when you need to match
sites opened by name.

## Other formats accepted

Glitch also reads this JSON format. Keep its field names separate from the format above.
If you mix them, Glitch reads the lowercase format. Both accept `routes`.

```json
{
  "Name": "Example VPN",
  "Geoipurl": "https://example.com/geo/geoip.dat",
  "DomainStrategy": "IPIfNonMatch",
  "RemoteDNSDomain": "https://dns.example.com/dns-query",
  "BlockSites": ["full:ads.example.com"],
  "DirectIp": ["geoip:de"],
  "ProxySites": ["domain:example.com"]
}
```

| Field | Read as |
|---|---|
| `Name` | `name` |
| `BlockSites`, `BlockIp` | `reject` |
| `DirectSites`, `DirectIp` | `direct` |
| `ProxySites`, `ProxyIp` | `proxy` |
| `Geoipurl`, `Geositeurl` | `geoip`, `geosite` |
| `DomainStrategy` | `domainStrategy` |
| `RemoteDNSDomain`, `RemoteDNSIP`, `RemoteDns` | `dns.servers` in this order |
| `DomesticDNSDomain`, `DomesticDNSIP`, `DomesticDns` | `dns.directServers` in this order |

Glitch ignores `GlobalProxy`, `FakeDNS`, `DnsHosts`, `RemoteDNSType`, `DomesticDNSType` and
`LastUpdated`. The resolver URL supplies the protocol.
