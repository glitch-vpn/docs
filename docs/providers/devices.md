# Identifying devices

## The request header

```http
x-hwid: e76b4f291d803a5c67f2b9190dc43ea8
```

When Glitch first needs an identifier, it generates a random string of 32 lowercase hex digits.
It stores the value with the app’s data
and uses it across subscriptions, including redirects and [fallback requests](responses.md#fallback-url).
Requests for separate routing profiles and geo files omit it.

**Share HWID with providers** is on by default. When the user turns it off, the header is absent.
Turning it back on reuses the stored value. Glitch ignores `subscription-always-hwid-enable` and
`subscription-alternative-hwid-enabled`.

The [User-Agent](subscription.md#the-request-the-client-makes) gives the app version and platform.
Glitch sends no hardware identifier, device model, OS version or locale.

## Device limits

To tell a user who is adding a subscription that all slots are taken, return no servers and set
`x-hwid-max-devices-reached: true`. Include a link where they can free a slot.

```http
HTTP/1.1 403 Forbidden
x-hwid-max-devices-reached: true
profile-web-page-url: https://example.com/devices
support-url: https://example.com/support
Content-Type: text/plain; charset=utf-8

Remove a device from your account and try again.
```

On a phone or computer, Add and Home show **Device limit reached** when there are no servers.
They offer **Account** or, if there is no account link, **Support**. A `403` keeps any saved servers. To [clear the list](responses.md#serving-no-servers),
send `204` with `profile-title` as well as the device-limit header.

| Response headers | Device limit detected |
|---|---|
| `x-hwid-max-devices-reached: true` | Yes |
| `x-hwid-limit: true` alone | Yes |
| `x-hwid-limit: true` and `x-hwid-not-supported: true` without `x-hwid-max-devices-reached` | No |
| `x-hwid-not-supported: true` alone, or a message in the body alone | No |

Use the literal value `true`. Case and surrounding whitespace do not matter. These are HTTP headers
only. A usable server list takes precedence, as do `408`, `429` and server errors.
See [how Glitch chooses the message](responses.md#when-add-finds-no-servers).

## Counting devices

Count the identifier within each subscription. Clearing app data or reinstalling with fresh data
creates a new identifier. Let users release old slots. Decide how to handle requests without
`x-hwid` separately. If you need a limit on simultaneous connections, enforce it on your servers.
