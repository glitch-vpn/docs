# Responses and errors

Every failure keeps the previously loaded servers in place and usable. A transient failure is retried on
the subscription's own schedule; only `410` stops automatic retries.

## Success

| Response | Client | User sees |
|---|---|---|
| `200` with a parseable body | Replaces the server list. Servers that disappeared are removed, new ones added, existing ones keep their ping history | The list, and the header's "updated" time |
| `200` with entries the client cannot parse | Keeps every valid server, skips the rest | The valid servers, plus a note naming how many entries were skipped and why |
| `304 Not Modified` | Keeps the current list | The "updated" time refreshes |

When nothing changed and the client sent `If-None-Match` or `If-Modified-Since`, send `304`.

## Serving no servers

A successful response carrying no server links means this subscription currently has none — when it
carries your word for it: at least one subscription header (`subscription-userinfo`, `profile-title`
and the others under [Metadata](subscription.md#metadata)) or a metadata line in the body.
`Content-Disposition` alone does not count; any web server sends it.

| Response | Client | User sees |
|---|---|---|
| `200` with an empty body and a subscription header | Clears the server list. The subscription stays | The subscription with no servers, and when it last updated |
| `200` with only metadata lines and no links | The same | The same |
| `204 No Content` with a subscription header | The same | The same |
| `200` with an empty body and no subscription header | An error: the list stays, the fallback is tried, then retried as a transient failure | The list, and that it could not be refreshed right now |
| `200` with no line of a proxy scheme — an HTML page, a "moved to https://…" page, a `wss://` address — and no subscription header | The same | The same |
| `204 No Content` with no subscription header | The same | The same |

Use this to suspend access without ending the subscription — a lapsed payment, an account you expect to
reinstate. The next response with links restores the list; the stored URL, name and history are untouched.

**A body whose links are all unsupported is different.** The client keeps the previous list and tells the
user how many entries were skipped and why.

An empty or unreadable answer without your headers reads as someone else's — a broken deploy, a
captive portal, a host that took over your domain — and leaves the list alone. To empty the list on
purpose, send your subscription headers with it.

## `402 Payment Required`

A notice, not a failure. The subscription's header gains a line telling the user payment is required and
to contact you. It clears on the next response that is not a `402`.

**Nothing is taken away.** The server list is kept, the servers stay connectable, and refreshing
continues on the normal schedule, so payment is picked up automatically. Your servers decide whether
unpaid access keeps working.

The user contacts you through the website and support buttons on that header, so set
`profile-web-page-url` and `support-url`. Without them the notice names you and goes nowhere.

The body is read as for any other successful response:

| You send | Result |
|---|---|
| `402` with the usual list | Servers updated as normal, plus the notice |
| `402` with an empty body | Servers cleared, plus the notice |
| `402` whose body cannot be read | Servers kept, plus the notice |
| `200` after payment | Notice gone, list restored |

`402` states a billing state now; `expire` in `subscription-userinfo` is a date the client displays. Use
both: the date says when access lapses, the `402` says it has.

## The fallback is always tried

`fallback-url`, when you provide one, is tried on **every** failed fetch: refused connections and
timeouts, `5xx`, and `401` / `403` / `404` / `410`. A status code is a statement by the host that
answered, not a fact about the subscription. A blocking middlebox answers `403` for a domain it dislikes,
and a hijacked host can answer anything. The fallback costs one request, and without it a blocked primary
host loses you every user's subscription.

It is not tried for `200`, `304` or `402` — those are answers — except a `200` that carries no servers and
none of your headers, which is tried like a failure. A fallback's `401`, `403` or `404` never leaves the
subscription worse off than the primary's answer: after a `200` like that or a `5xx`, it still counts as a
transient failure. A fallback's `410` always ends the subscription. The sections below apply once the fallback has answered the same way.

The address follows the same rules as a profile's. An `https` subscription may not name an `http`
fallback. Neither may name the user's own network unless the subscription is served from there. See
[Addresses you name](routing.md#addresses-you-name).

## Rejected subscriptions

The subscription's header gains a line: **the subscription could not be updated, contact _your name_** —
the name from `profile-title`. The website and support buttons on that header are how the user acts on it.

| Response | Retries | Reasoning |
|---|---|---|
| `401 Unauthorized` | Once a day, never stops | The token is not accepted. Recoverable if it was a deployment mistake |
| `403 Forbidden` | Once a day, never stops | Same. A censoring middlebox produces this code most often, and blocks outlast any window |
| `404 Not Found` | Once a day, never stops | The path is missing here. A migration or a broken deploy looks like this |
| `410 Gone` | Stops immediately | You have said the subscription is over. Retrying that answer is noise |

A subscription whose own interval is longer than a day keeps it. Manual refresh always works, so after a
`410` a fix on your side is picked up when the user refreshes.

A subscription that has been fetched at least once is retried as above. One whose very first fetch fails,
and which the user chose to keep, is retried every hour whatever the answer, until it is fetched once.

Use `403` for an account you intend to reinstate and `410` for one that is finished.

### Only the user removes a subscription

No response code deletes a subscription: it holds the user's URL, server list and history. `410` marks it
ended and stops refreshing it. Removing the entry is an action in the subscription's own menu.

To move a subscription, send `new-url` or `new-domain`: the user confirms, everything else is kept. A
`410` sent to force a migration loses every user who never taps Remove and adds the new link.

A refresh never tears down a live connection. A session on one of this subscription's servers continues,
and the server it uses survives until the session ends.

## Transient failures

Retried indefinitely on the subscription's own schedule. The user is told the subscription could not be
refreshed right now, and is not asked to do anything.

| Response | Notes |
|---|---|
| `408 Request Timeout` | |
| `429 Too Many Requests` | `Retry-After` is honoured when present, up to a day |
| `5xx` | Any server error |
| Anything else unrecognised | A proxy inventing a code should not end a subscription |
| Connection refused, DNS failure, TLS failure, timeout | Not a status code, handled the same way |

## Redirects

`301`, `302`, `303`, `307` and `308` are followed, up to five hops, including to another host; every hop
is a `GET`. The final URL applies to that fetch only; it does not replace the stored subscription URL.

A `Location` naming loopback or a private address is followed only when both the subscription's own
address and the hop that sent it are themselves inside the user's network.

## What the client never shows

**Your response body is never displayed**, on an error or on success. Answer `403` with
`{"error": "Renew at example.com/pay"}` and the user still sees the client's own wording for a rejected
subscription. The same goes for response headers, HTML error pages and reason phrases.

Your own text appears in two places: the name from `profile-title`, which the message names, and your
`announce` line in the notification centre. The website and support buttons come from
`profile-web-page-url` and `support-url`. See [For providers](index.md#what-this-client-does-not-do).

## Timeouts and rate limits

A request that has produced nothing for ten seconds is abandoned and counts as transient.

The client fetches a subscription on its interval, when the user asks it to, and once at app start if the
interval has elapsed. It does not poll. The interval is the user's, per subscription: Auto, 1, 4, 12 or
24 hours. Auto follows your `profile-update-interval`, and 12 hours when you send none.

When the user adds a subscription, a `5xx`, or a `429` whose `Retry-After` is a few seconds, is retried
twice while the user waits; a longer `Retry-After` is not waited out.
