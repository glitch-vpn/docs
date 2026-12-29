# Identifying devices

## The request header

```http
x-hwid: e76b4f291d803a5c67f2b9190dc43ea8
```

The first time Glitch needs an ID, it generates 32 random lowercase hex digits and stores the ID
with the app’s data.
It uses the same ID for all subscriptions, redirects and [fallback requests](responses.md#fallback-url).
The [proposed address](subscription.md#moving-a-subscription) also receives it on the first request,
even on another host and before the move takes effect.
Requests for separate routing profiles and geo files omit the header.

**Share HWID with providers** is on by default. Turning it off stops Glitch sending the header
but keeps the ID. Glitch ignores `subscription-always-hwid-enable` and
`subscription-alternative-hwid-enabled`.

On a phone or computer, the user can turn on **Advanced settings** in **Settings**, then open
**Connection** to copy the ID or select **Change HWID** and confirm with **Change**. On Android TV,
**Settings** › **Connection** shows the ID and lets the user change it. The change applies to
all subscriptions.

The [User-Agent](subscription.md#the-request-the-client-makes) gives the app version and platform.
Glitch sends no hardware identifier, device model, OS version or locale.

## Device limits

When all slots are taken, return no servers. Send the device-limit header and a link
where the user can free a slot.

```http
HTTP/1.1 403 Forbidden
x-hwid-max-devices-reached: true
profile-web-page-url: https://example.com/devices
support-url: https://example.com/support
Content-Type: text/plain; charset=utf-8

Remove an old device from your account to free a slot.
```

On a phone or computer, **Add configuration** and Home show **Device limit reached** when there
are no servers. They offer **Account** or, if there is no account link, **Support**. A `403` keeps
any saved servers. To [clear the list](responses.md#serving-no-servers), send `204` with
`profile-title` as well as the device-limit header. While a [move](subscription.md#moving-a-subscription)
is pending, even a `204` keeps the saved servers.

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

Count distinct values within each subscription. One device can use several slots if the user
changes the HWID, clears app data or reinstalls with fresh data. The request gives you no way to
pair a new value with the old one. Handle requests without `x-hwid` separately.
Enforce any limit on simultaneous connections on your servers.
Allow for [automatic pings](subscription.md#automatic-pings) from one device to many servers
before the user connects.
