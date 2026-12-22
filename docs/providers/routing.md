# Routing profiles

A routing profile is a set of rules you ship with a subscription. The user sees it in the settings as a group with
a name, and can edit it, move it or switch it off. Your next profile replaces their edits.

Your rules work only while the user is connected to your servers. When Auto mixes servers of several providers, no
provider's rules apply.

## How a profile reaches the client

Send it in the `routing` header, or in a `#routing:` line of the subscription body. The value is the profile's
JSON, base64 of it, a link, or `off`.

```http
routing: ewogICJuYW1lIjogImV4YW1wbGUtcnVsZXMiLAogICJkaXJlY3QiOiBbImdlb3NpdGU6Y2F0ZWdvcnktcnUiLCAiZ2VvaXA6cnUiXQp9
```

A new profile replaces the last one, whatever its `name`. It applies on the next connection, and so does a
withdrawal.

## Withdrawing your rules

Send either of these:

```http
routing: off
routing-enable: 0
```

Your rules go, together with the geo addresses, the resolvers and the domain strategy. The group stays, switched
on or off as the user left it.

A response without `routing` withdraws nothing: the last profile stays.

## Serving the profile from its own address

```http
routing: glitch://autorouting/add/https://example.com/rules.json
```

The client fetches that address on every update of the subscription, after a `304` too, and while the user has
your group switched off.

- The address follows the rules in [Addresses you name](#addresses-you-name).
- The answer has to be a profile. A second `autorouting` link in it is not followed.
- A new response without this header makes the client forget the address. The rules stay.
- `off` at this address does nothing. Withdraw in the response of the subscription.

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
| `name` | The label of your group. Without it, the group carries your provider name |
| `reject`, `direct`, `proxy` | The rules, one list per outcome |
| `geoip`, `geosite` | URLs of the files that `geoip:` and `geosite:` entries read, see [Geo databases](geo.md) |
| `domainStrategy` | `asis` (default), `ipifnonmatch` or `ipondemand`, see [below](#domainstrategy) |
| `dns.servers` | Resolvers for names that go through the VPN |
| `dns.directServers` | Resolvers for names that go direct |

Every field is optional, but there have to be rules, a `domainStrategy` or resolvers. The client ignores fields it
does not know, and `dns.hosts`: name your resolver by IP.

### What the client leaves out

The client leaves out an entry it cannot apply, takes the rest, and shows the user how many entries it left out:

- an entry with an unknown prefix or no value;
- an `app:` entry in `reject`;
- `0.0.0.0/0`, `::/0`, or ranges that together cover the whole internet, in `direct`;
- `geoip:!…` in `direct`;
- an IPv4 address written as IPv6, such as `::ffff:1.2.3.4`;
- a geo address or a resolver that breaks the rules in [Addresses you name](#addresses-you-name);
- an unknown `domainStrategy`.

It refuses the whole profile when nothing is left, when the text is not a JSON object, or when `reject`, `direct`
or `proxy` is not a list. Your last profile then stays.

## Rule entries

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
| no prefix | an IP or a range if it reads as one, otherwise a host and its subdomains | all |

For an application on both platforms, send both `app:com.example.app` and `process:Example.exe`. Each platform
ignores the other's entry.

Dots around a name do not matter in `domain:` and `full:`: `domain:.ru` and `domain:ru` both cover every `*.ru`. In
`keyword:` they count.

`geosite:` takes an attribute, `geosite:cn@ads`, and names with `!` inside, `geosite:geolocation-!cn`. `geoip:`
takes the inverse form, `geoip:!ru`, in `reject` and `proxy`.

## Outcomes and precedence

Within your group the more specific entry wins, in this order:

1. `full:`
2. `domain:`, the one with more labels first
3. an address or a range, the narrower first
4. `keyword:` and `regexp:`
5. `geosite:` and `geoip:`

With `geoip:ru` in `direct` and one Russian address in `proxy`, that address goes through the VPN.

Between equally specific entries, reject beats direct and direct beats proxy. A reject by name also beats a direct or
proxy entry by address, and the other way round.

`process:` rules do not follow this order or the order of groups. Among them too, reject beats direct and direct beats
proxy. An application's direct or proxy rule beats the ones for sites, but a rejected site stays rejected for it.

Between groups, the one the user placed higher wins.

Traffic that no rule matches follows the user's **Catch All** setting, which you cannot set. By default it goes through
the VPN. If your rules assume that the rest goes direct, all of it will come to your servers.

## Addresses you name

The geo files, the resolvers, an `autorouting` address and a `fallback-url` follow the same rules:

- An `https` subscription may not name an `http` address, and an `https` address may not redirect to `http`.
- An address may not be on the user's own network, unless the subscription is served from there. That covers loopback,
  private, link-local and shared ranges, IPv6 included, `localhost`, names without a dot, and names ending in
  `.localhost`, `.local`, `.localdomain`, `.lan`, `.home`, `.home.arpa`, `.internal`, `.intranet`, `.corp` or
  `.private`.

The client checks the address as you wrote it, not what it resolves to.

| An address that breaks a rule | What happens |
|---|---|
| `geoip`, `geosite` | Your rules read the user's [default files](geo.md) |
| `dns.servers`, `dns.directServers` | The other resolvers in the list apply |
| `autorouting` | The client does not fetch the profile. The subscription loads |
| `fallback-url` | There is no fallback |

The client also drops `system` and `dhcp://` as resolvers: they stand for whatever the user's network hands out.

## Android apps are not rejected

An `app:` rule keeps an application in the VPN or out of it. Android cannot block one, so the client leaves out an
`app:` entry in `reject`. On the desktop, `process:` works in all three lists.

## Apps in and out of the tunnel

Two headers, or the same two as `#` lines in the body, name Android apps to keep out of the VPN or the only ones to
let in. Send both:

```
per-app-proxy-mode: bypass
per-app-proxy-list: com.google.chrome,com.meta.instagram
```

| Mode | |
|---|---|
| `bypass` | The listed apps go direct |
| `on` | Only the listed apps go through the VPN |
| `off`, any other value, or no mode | Nothing |

The apps become `app:` rules in your group. Each response replaces the last list, and a response without the list
or without `bypass` or `on` removes it. The `app:` rules of your profile stay.

The list holds Android package names of up to 255 characters, separated by commas. The client takes the first 500 and
drops an entry that is not a package name.

If the user has a rule of their own for the same app, the group placed higher wins. `on` works only while all servers
of the connection are yours. If the user's rules leave none of your apps in the VPN, the client ignores your `on`.

On Windows the list has no effect.

## DNS

A resolver is an IP or a name, with a port if you need one, or a URL: `https://` for DoH, `tls://` for DoT, `quic://`
or `tcp://`. `tls://` works only on mihomo. The client cuts off anything after `#`.

The user decides whether your resolvers and `domainStrategy` apply:

- In the standard settings, which the client starts with, they apply when the user sets **DNS server** to
  **Provider**.
- With **Advanced settings** on, the servers, the direct servers and the strategy each come from the highest group that
  sets them.

## `domainStrategy`

It decides whether the router looks up the address of a site opened by name, so that rules by address can match it. Only
xray has it. mihomo ignores it, and mihomo carries every subscription with a Hysteria2, TUIC, AnyTLS, WireGuard or
AmneziaWG server.

Under `asis`, the default, `geoip:ru` does not match a site opened by name. Add the names: `geosite:category-ru` and
`domain:ru`. Do not count on `ipifnonmatch` instead, since [the user decides](#dns) whether it applies.

With `ipifnonmatch` or `ipondemand`, xray sends its lookups to `dns.servers` through the VPN and does not use
`dns.directServers`. That is with FakeIp on and Catch All through the VPN, as the client starts.

## Other formats accepted

A profile in this shape works as it is:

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
| `DomainStrategy` | `domainStrategy`, in any case |
| `RemoteDNSDomain`, `RemoteDNSIP`, `RemoteDns` | `dns.servers` |
| `DomesticDNSDomain`, `DomesticDNSIP`, `DomesticDns` | `dns.directServers` |

The client ignores the rest:

| Field | Why |
|---|---|
| `GlobalProxy` | Catch All is the user's setting. Rules written for `GlobalProxy: false` behave differently here |
| `RemoteDNSType`, `DomesticDNSType` | The scheme of the URL says whether a resolver is DoH |
| `DnsHosts` | Name your resolver by IP |
| `FakeDNS` | FakeIp is the user's setting, on by default |
| `LastUpdated` | The last profile delivered is the one in use |
