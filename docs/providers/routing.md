# Routing profiles

A routing profile is an optional set of rules you ship with a subscription. It appears in the user's
settings as a named group they can read and switch off, but not edit. Only the rules of the provider
whose server is connected are in effect — profiles never combine across providers.

## How a profile reaches the client

| Delivery | Form |
|---|---|
| `routing` response header | the profile, base64 of it, a link, or `off` |
| A `#routing:` line in the subscription body | the profile, base64 of it, a link, or `off` |

```http
routing: ewogICJuYW1lIjogImV4YW1wbGUtcnVsZXMiLAogICJkaXJlY3QiOiBbImdlb3NpdGU6Y2F0ZWdvcnktcnUiLCAiZ2VvaXA6cnUiXQp9
```

Any profile the subscription delivers later replaces the one it carries, whatever its `name`.

**Routing reaches the engine when a connection starts.** A profile delivered or withdrawn during a
live session applies on the next connect.

## Withdrawing your rules

```http
routing: off
routing-enable: 0
```

Either spelling empties your group: the rules go, and so do the geo addresses, the resolvers and the
domain strategy that came with them. The group stays, and so does the user's switch on it, so
re-delivering later lands in the state they left it in.

Sending no `routing` at all is not the same. Absence leaves the last profile standing.

## Serving the profile from its own address

```http
routing: glitchvpn://autorouting/add/https://example.com/rules.json
```

The client fetches that address once per refresh and reads the reply as a profile.

| Rule | |
|---|---|
| `http` or `https` only | An `https` subscription cannot name an `http` address |
| One hop | A fetched body naming another `autorouting` address is not followed |
| Not the user's own network | Unless the subscription is served from there too, see [Addresses you name](#addresses-you-name) |
| Kept from the last response that names it | Shown to the user, and fetched again on a `304`. A response without it, or a withdrawal, clears it |
| Not fetched while your group is off | The user's switch on your group stops the fetch |

Withdraw on the subscription response itself. `off` served at an `autorouting` address leaves the
delivered group standing.

## Format

```json
{
  "name": "example-rules",
  "geoip": "https://example.com/geo/geoip.dat",
  "geosite": "https://example.com/geo/geosite.dat",
  "domainStrategy": "ipifnonmatch",
  "dns": {
    "servers": ["https://cloudflare-dns.com/dns-query"],
    "directServers": ["77.88.8.8"]
  },
  "reject": ["geosite:category-ads-all"],
  "direct": ["geosite:category-ru", "geoip:ru", "app:com.my.bank"],
  "proxy": ["example.com", "process:Discord.exe"]
}
```

| Field | |
|---|---|
| `name` | Optional. The label of your group. Without it, the group carries your provider name |
| `reject`, `direct`, `proxy` | The rules, one list per outcome |
| `geoip`, `geosite` | URLs of the files that `geoip:` and `geosite:` entries resolve against |
| `domainStrategy` | `asis` (default), `ipifnonmatch`, or `ipondemand` |
| `dns.servers` | Resolvers for proxied names |
| `dns.directServers` | Resolvers for names routed direct |

Every field is optional, but the profile has to carry something: rules, a `domainStrategy` or `dns`
resolvers. A profile without rules applies its strategy and resolvers. `geoip` and `geosite` count only
alongside rules. A profile that carries nothing is refused, and your previous group stays. Unknown
fields are ignored.

`dns.hosts` is ignored: name your resolver by IP.

## Rule entries

Each entry is typed by its prefix:

| Prefix | Matches | Platforms |
|---|---|---|
| `domain:` | a host and all its subdomains | all |
| `full:` | one host exactly | all |
| `keyword:` | a substring of the host | all |
| `regexp:` | a regular expression over the host | all |
| `geosite:` | a category in your `geosite` file | all |
| `geoip:` | a country or category in your `geoip` file | all |
| `app:` | an Android package name, `com.example.app` | Android |
| `process:` | an executable name, `Discord.exe` | desktop |
| no prefix | an IP or CIDR if it parses as one, otherwise a domain suffix | all |

`app:` and `process:` are not synonyms:

- **`app:` is Android.** The rule goes to the operating system's own split tunneling, not to the
  routing engine.
- **`process:` is desktop.** The executable name is matched by the client's own dialer. Android has
  no equivalent.

To cover an application on both, send both: `app:com.example.app` and `process:Example.exe`. Each is
ignored on the platform it does not apply to. A rule for a platform the user is not on is shown as
unsupported rather than dropped silently.

`domain:` and `full:` match on label boundaries and ignore surrounding dots, so `domain:.ru` and
`domain:ru` are one rule covering every `*.ru`. `keyword:` is a plain substring and keeps its dots.

`geosite:` accepts the attribute form, `geosite:cn@ads`, and a category whose own name contains `!`,
such as `geosite:geolocation-!cn`. `geoip:` accepts the inverse form, `geoip:!ru`.

## Outcomes and precedence

**Reject beats direct beats proxy** — by outcome, not by list position or by how narrow a rule is. If
`geoip:ru` is direct and one address inside it is in your proxy list, direct wins.

Unmatched traffic follows the user's Catch All setting, which you cannot set. The default is to
tunnel everything, so a profile assuming unlisted traffic goes direct will see all of the user's
traffic.

## Addresses you name

Every address in a profile — the geo files, the resolvers, an `autorouting` address — is held to two
rules, measured against the subscription that carried it.

| | |
|---|---|
| The transport may not drop | An `https` subscription may not name an `http` address, and no redirect in the chain may leave TLS |
| Not the user's own network | Loopback, private, link-local and shared-address ranges, IPv6 included, and the names `localhost`, `*.localhost` and `*.local`, however the address is spelled. A subscription served from a LAN address may name LAN addresses freely |

What a broken rule costs depends on the field:

| Field | |
|---|---|
| `geoip`, `geosite` | The whole profile is refused |
| `dns.servers`, `dns.directServers` | That entry is dropped and the rest of the list applies. A list that empties leaves your DNS unapplied |
| `autorouting` | The profile is skipped and the subscription still loads |

A resolver is also dropped when it asks for whichever resolvers the network hands out (`system`,
`dhcp://`), or when the client cannot read it.

The rule reads the address you wrote, not where it resolves.

## Android apps are not rejected

On Android an `app:` rule includes an application in the tunnel or excludes it.
**An `app:` rule that rejects is refused**, not treated as direct.
Desktop `process:` rules are matched inside the client, where reject works.

Changing which applications are in the tunnel takes effect on the next connection.

## Apps in and out of the tunnel

The `per-app-proxy-mode` and `per-app-proxy-list` headers, or the same two as `#` lines in the body,
name apps to keep out of the tunnel, or the only apps to send through it. Send both:

```
per-app-proxy-mode: bypass
per-app-proxy-list: com.google.chrome,com.meta.instagram
```

| | |
|---|---|
| `bypass` | Each listed app becomes an `app:` rule with the outcome `direct` in your rule group |
| `on` | Each listed app becomes an `app:` rule with the outcome `proxy`, and only the listed apps go through the tunnel |
| `off`, any other value, or no mode | Nothing is applied |

The list is comma-separated, and spaces and square brackets around an entry are ignored. An entry
must be an Android package name: two or more dot-separated parts, each starting with a letter and
holding only letters, digits and `_`, at most 255 characters. An entry that is not one is dropped
and named in the status line, and the rest apply. The first 500 apps count; the rest are dropped.

Each response replaces the apps the last one listed. A response without the list, or without `bypass`
or `on`, removes them. Your profile's own `app:` rules are not touched either way. The client's own
app is never taken into a list.

The user's own app rules meet yours by the order of rule groups: where the user's group is read first,
their rule for the same app decides. `on` acts only while every server of the session is yours; in a
pool across providers it is ignored. If the user's rules leave none of your `on` apps in the tunnel,
the user's own choices apply. A group the user switched off takes no apps.

Android only. On Windows the apps are kept and have no effect.

## DNS

`dns.servers` and `dns.directServers` accept a plain IP or name, with or without a port, and an IPv6
literal bracketed or bare. They also accept a URL with a scheme: `https://` for DoH, `tls://` for DoT,
`quic://`, `tcp://`. Entries the client keeps reach the engine as written, without any `#…` part. The engine
judges them: `tls://` works on mihomo and not on xray.

**Your DNS and `domainStrategy` need the user's consent.** The setting **Allow providers use their own
settings**, off by default, hands both over. Until then yours are stored and theirs are used. Turned
on, yours take over as a whole, field by field, with theirs filling in what you left empty.

Only the awg engine, when the user pins it, takes a single plain resolver: the first one in
`dns.servers`. mihomo, which carries AmneziaWG by default, applies your DNS in full.

## `domainStrategy`

`asis` (the default), `ipifnonmatch`, or `ipondemand` — whether the router resolves a request that
arrived as a domain so that IP rules can match it.

**Only xray has this concept.** A subscription carried by mihomo — any that contains a Hysteria2,
WireGuard or AmneziaWG server — drops the value, as does the awg engine.

If your rule set does not need it, leave `domainStrategy` at `asis`. The lookups happen before the
client knows whether a name is proxied, so they leave through the direct path in the clear.

## Geo files

A tag that your `geoip` or `geosite` file does not contain matches nothing — the most common way a
profile silently does less than intended. [Geo databases](geo.md) covers it in full.

## Other formats accepted

A profile you already generate in this shape needs no rewriting:

```json
{
  "Name": "example-rules",
  "Geoipurl": "https://example.com/geo/geoip.dat",
  "Geositeurl": "https://example.com/geo/geosite.dat",
  "DomainStrategy": "IPIfNonMatch",
  "RemoteDNSDomain": "https://cloudflare-dns.com/dns-query",
  "RemoteDNSIP": "1.1.1.1",
  "DomesticDNSIP": "77.88.8.8",
  "DnsHosts": { "cloudflare-dns.com": "1.1.1.1" },
  "BlockSites": ["geosite:category-ads-all"],
  "BlockIp": [],
  "DirectSites": ["geosite:category-ru"],
  "DirectIp": ["geoip:ru"],
  "ProxySites": ["example.com"],
  "ProxyIp": [],
  "GlobalProxy": "true",
  "FakeDNS": "false",
  "LastUpdated": "1790951622"
}
```

| Field | Read as |
|---|---|
| `Name` | `name` |
| `BlockSites`, `BlockIp` | `reject` |
| `DirectSites`, `DirectIp` | `direct` |
| `ProxySites`, `ProxyIp` | `proxy` |
| `Geoipurl`, `Geositeurl` | `geoip`, `geosite` |
| `DomainStrategy` | `domainStrategy`, case-insensitively |
| `RemoteDNSDomain`, `RemoteDNSIP`, `RemoteDns` | `dns.servers` |
| `DomesticDNSDomain`, `DomesticDNSIP`, `DomesticDns` | `dns.directServers` |

These fields are read and ignored:

| Field | Why |
|---|---|
| `GlobalProxy` | Catch All is the user's setting, so a profile written for `GlobalProxy: false` behaves differently here |
| `RemoteDNSType`, `DomesticDNSType` | The scheme in the URL already says whether a resolver is DoH |
| `DnsHosts` | As `dns.hosts`: name your resolver by IP |
| `FakeDNS` | FakeIp is the user's setting, on by default. It keeps domain rules matching traffic that never asked the client to resolve anything |
| `LastUpdated` | A newer fetch replaces the profile it carries, so freshness needs no timestamp |

## What a profile cannot do

- Change the user's Catch All, IPv6 or UDP settings.
- Turn the device identifier on.
- Hide anything from the user, including its own rules — they are always visible and can always be
  switched off.
- Reach the user's other subscriptions.
