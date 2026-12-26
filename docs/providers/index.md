# For providers

## A working subscription

Give each user a private HTTPS URL such as `https://sub.example.com/abc123token`.
Return one server link per line. Replace the example hosts and credentials with your own.
Set `Content-Length` to the size of your body in bytes or use chunked transfer encoding.

```http
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8
profile-title: Example VPN
subscription-userinfo: upload=0; download=2153701362; total=107374182400; expire=1893456000
profile-web-page-url: https://example.com/account
support-url: https://example.com/support

trojan://example-one@de.example.com:443?security=tls&sni=de.example.com#Frankfurt
trojan://example-two@nl.example.com:443?security=tls&sni=nl.example.com#Amsterdam
```

Enforce limits on your servers. Glitch keeps the saved list after a failed update.

## Integration reference

| Task | Page |
|---|---|
| Choose a body format, set headers or read the request | [Subscription format](subscription.md) |
| Clear a list, explain a refusal or control retries | [Responses and errors](responses.md) |
| Count device IDs and report a device limit | [Identifying devices](devices.md) |
| Set DNS, bypass apps or route a site through a named server | [Routing profiles](routing.md) |
| Publish and check `geoip` and `geosite` lists | [Geo databases](geo.md) |
| Encode a subscription, server or rule group for import | [Deep links](deep-links.md) |
| Add an Open in Glitch button or send setup instructions | [A button for your users](your-users.md) |

The user chooses which rule groups apply, their order, where unmatched traffic goes and
whether to block IPv6 or UDP. In standard settings, your DNS resolvers apply only if the user
selects **Provider** under **DNS server**. With **Advanced settings** on, each
[DNS resolver list](routing.md#dns) comes from the first active group that supplies it.
