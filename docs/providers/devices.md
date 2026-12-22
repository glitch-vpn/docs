# Identifying devices

The client sends one identifier with every subscription request, in the header panels already read:

```http
x-hwid: 8f14e45f-ea2c-4f9c-b1ab-6c5f4d2e7a13
```

It is a random UUID made when the app is installed. Nothing in it comes from the hardware, and no other
client computes the same value. Reinstalling the app or clearing its data makes a new one. Two installs on
one computer are two identifiers.

The `User-Agent` names the client's version and the system, `android` or `windows`. The client sends no
model, OS version or locale.

## The user can switch it off

The identifier is on by default. With **Share HWID with providers** off in the settings, the client sends no
`x-hwid` at all.

A subscription cannot switch it back on. The client ignores `subscription-always-hwid-enable` and
`subscription-alternative-hwid-enabled`.

## Device limits

"At most N devices per subscription" works, with two things to plan for:

- **A reinstall takes a slot.** With a limit of 1, a user who resets their phone is locked out. Leave
  headroom, drop the oldest identifier when a new one arrives, or let the user free a slot.
- **A user who switched `x-hwid` off sends nothing.** Count all such requests as one device. If you refuse
  them, the user sees a broken subscription.

A limit that must hold against reinstalls cannot rest on `x-hwid`. Give each user their own subscription URL
and limit concurrent sessions on your servers.
