# Responses and errors

A failed update never takes servers away: the user keeps the last list and can connect. The client tries again
on the subscription's schedule. Only `410` stops it.

## Success

| Response | Client | User sees |
|---|---|---|
| `200` with links | Replaces the server list. Servers that stayed keep their ping history | The new list and the time of the update |
| `200` with some entries the client cannot parse | Takes the valid servers, skips the rest | The valid servers. When the user updated this subscription by hand, also a message with what was skipped and why |
| `304 Not Modified` | Keeps the list | The time of the update |

Send `304` when nothing changed and the request carries `If-None-Match` or `If-Modified-Since`.

## Serving no servers

To empty the list, send `204`, or `200` with an empty body, and at least one of your headers (`profile-title`,
`subscription-userinfo` or another from [Metadata](subscription.md#metadata)). A metadata line in the body
works too. Do this when a payment lapsed and you expect the user back. The next answer with links restores the
list.

| Response | Client |
|---|---|
| No links, with your header or metadata line | Clears the list. The subscription stays |
| No links and nothing of yours: an empty body, an HTML page, a "we moved" page | Keeps the list, tries the fallback, then retries as after a [transient failure](#transient-failures) |
| Links of [unsupported protocols](subscription.md#supported-protocols) only | Keeps the list |
| Your header, and links that are all broken | Clears the list |

Without your headers, an empty answer could come from a captive portal or a broken deploy.
`Content-Disposition` does not count as yours: any web server sends it.

## `402 Payment Required`

The subscription's status line reads ""Payment required. Contact the provider"", and the notification centre says
that the subscription has ended. Both clear on the next answer that is not a `402`.

The servers stay in the list and the user can still connect, so your servers decide whether unpaid access
works. Updates go on as usual and pick the payment up.

| You send | Result |
|---|---|
| `402` with the usual list | Servers updated, notice shown |
| `402` with an empty body | Servers cleared, notice shown |
| `402` with a body the client cannot read | Servers kept, notice shown |
| `200` after the payment | Notice gone, list restored |

Set `profile-web-page-url` and `support-url`: the user reaches you through them. Send `expire` in
`subscription-userinfo` as well. It says when access ends; `402` says that it has.

## The fallback is always tried

The client tries your `fallback-url` after every failed fetch: a refused connection, a timeout, a `5xx`, and
`401`, `403`, `404` and `410` too. A network that blocks your domain can answer `403` in your name.

After an answer it accepts (`200`, `204`, `304` or `402`), the client does not try the fallback.

The sections below apply when the fallback has failed too. If your main address gave a `5xx` or an empty
answer without your headers, a `401`, `403` or `404` from the fallback still counts as transient. A `410` from
the fallback always ends the subscription.

The fallback address follows the rules in [Addresses you name](routing.md#addresses-you-name).

## Rejected subscriptions

| Response | Retries | Status line |
|---|---|---|
| `401`, `403`, `404` | Once a day, for as long as the subscription is there | ""The provider rejected the update"" |
| `410 Gone` | None | ""This subscription has ended"" |

The notification centre also shows the status code and
[the text of your answer](#what-the-client-shows-of-your-answer).

Send `403` for an account you may reinstate and `410` for one that is finished. The user can always update by
hand, so a `410` sent by mistake can be undone.

A subscription with an interval longer than a day keeps its interval. One that has never been fetched is
tried every hour, whatever the answer.

### Only the user removes a subscription

No status code deletes a subscription or drops a live connection.

To move a subscription to another address, send
[`new-url` or `new-domain`](subscription.md#metadata). The user confirms, and the servers and settings stay.
Do not send `410` to force a move: you lose everyone who does not add the new link by hand.

## What the client shows of your answer

When you refuse an update with a `4xx`, the user reads your text. Write them a sentence: what happened and what
to do.

```http
HTTP/1.1 403 Forbidden
Content-Type: text/plain; charset=utf-8

Your plan ended on 14 March. To renew, write to @example_support in Telegram.
```

The notification centre shows ""Couldn't update the subscription"", `HTTP 403` and the first 200 characters of the
body.

- Send plain text in UTF-8. The client removes HTML tags, scripts and styles, and shows JSON as it is.
- Addresses in the text cannot be tapped. The **Account** and **Support** buttons come from
  `profile-web-page-url` and `support-url`.
- The first text stays until an update succeeds. If you change it in between, the user does not see the
  change.
- Leave out stack traces, internal names and tokens. The user sees those too.

This covers every `4xx` except `402`, `408` and `429`. The client never shows the body of any other answer.

## Transient failures

The client retries on the subscription's schedule for as long as it takes. The status line reads ""Update failed,
will retry"".

| Response | Notes |
|---|---|
| `408` | |
| `429` | The client waits as long as `Retry-After` says, up to a day |
| `5xx` | |
| Any other code | A `4xx` also shows the user [your text](#what-the-client-shows-of-your-answer) |
| Refused connection, DNS or TLS failure, timeout | |

## Redirects

The client follows `301`, `302`, `303`, `307` and `308`, up to five in a row, to another host too. It does not
store the new address. To change it for good, send `new-url`.

A redirect from `https` to `http` is refused. So is one to the user's own network, unless the subscription is
served from there.

## Timeouts and schedule

The client gives up after ten seconds without data, or after five minutes in all.

It fetches a subscription on its interval, at app start when the interval has passed, and when the user asks. On
Android it also checks in the background, about once an hour, which subscriptions are due. The user picks the
interval: Auto, 1, 4, 12 or 24 hours. Auto follows your `profile-update-interval`, or 12 hours without it.

While the user is adding a subscription, the client retries a `5xx` or a `429` twice, unless `Retry-After` asks
for more than 5 seconds.
