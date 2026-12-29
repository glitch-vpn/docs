# Responses and errors

## What happens to the server list

| Response | Saved servers | Next automatic request |
|---|---|---|
| `200` with servers | Replace the list with the readable entries | Subscription interval |
| Empty `200` or `204` with [metadata](subscription.md#metadata) | Clear the list unless a move is pending | [Retry schedule](#retry-schedule) |
| `304 Not Modified` | Keep the list and metadata, update the fetch time | Depends on whether there are servers |
| [`402 Payment Required`](#402-payment-required) | Depends on the body | Depends on whether there are servers |
| [Oversized `200` or `402`](#oversized-responses) | Keep the list | Wait at least a day |
| `401`, `403`, `404` | Keep the list | With servers and no pending move, wait at least a day |
| `410 Gone` | Keep the list | Stop scheduled updates after a previous success unless a move is pending |
| `408`, `429`, `5xx`, other unhandled codes or a network error | Keep the list | [Retry schedule](#retry-schedule) |

Glitch tries a saved [fallback URL](#fallback-url) before reporting a failure.
With saved servers, `401`, `403`, `404` and `410` normally show **The provider rejected the update**.
If the plan’s expiry date has passed, Glitch shows **Expired**. A temporary failure shows
**Update failed, will retry**. A device limit or exhausted allowance can explain a refusal instead.

While a [move](subscription.md#moving-a-subscription) is pending, an empty list keeps the saved
servers, even on `204` or `402`. A `410` does not stop updates and `401`, `403` and `404` do not
slow them down. Glitch tries the new address on each update. Until it supplies servers,
Glitch uses the accepted response from the primary or backup, even a `304` or an empty `402`.

No response deletes the subscription. A server removed during a session can stay in use until
that session ends. Enforce access on your servers.

For `200` and `402`, send `Content-Length` or use chunked transfer encoding. Otherwise Glitch
cannot tell whether the download finished. It keeps saved servers on an empty answer and
normally requests a second copy if a nonempty list omits saved servers.
When the download may be incomplete, Glitch adds servers only up to a total of 20,000.

## Oversized responses

If the primary returns a `200` or `402` with a body over 8 MiB or more than 20,000 servers,
Glitch discards that response’s body and headers. A move from an earlier redirect can still apply.
Glitch tries a saved [fallback](#fallback-url) or a pending move. Only a response
with servers can replace the oversized answer.

If no address supplies servers, **Add configuration** and **Update** show **Subscription is too large**.
The saved servers and rules stay in place. Glitch skips quick retries and waits at least
24 hours, even after a restart or with no servers. After reducing the list, ask the user
to select **Try again** or **Update** to fetch it sooner.

For `4xx` other than `402` and for `5xx`, Glitch keeps the status and headers even if the
body exceeds 8 MiB. It ignores the body. A [routing profile](routing.md#format) has its own limits.

## Serving no servers

If you’ve announced a move, first return `200` at the old address with the full server list
and no move header. Until the device receives that list, an empty response leaves a pending
move and the saved servers in place, even after expiry.

To clear the list, send `204` with a recognized subscription field on the next update.

```http
HTTP/1.1 204 No Content
profile-title: Example VPN
profile-web-page-url: https://example.com/account
support-url: https://example.com/support
```

For `200`, an empty body with a recognized header also works. A body of `#` lines clears the
list only if every line sets a recognized field.
`Content-Disposition` alone and the device-limit headers alone do not count.
To clear the list and show a message, leave the body empty and put the message in
[`announce`](subscription.md#announcements). Send a fresh list with `200` when access resumes.

| Other response | Result |
|---|---|
| Empty `200` or `204` without metadata | Failed update. Keep the list and try the fallback |
| `200` with an HTML page, regardless of headers | Failed update. Keep the list and try the fallback. Glitch saves only the support and account URLs |
| `200` with a plain message and no metadata | Failed update. Keep the list and try the fallback |
| `200` with a plain message and recognized headers | Keep the list. With no saved servers, Glitch can show [the message](#what-the-client-shows-of-your-answer) |
| `200` with recognized metadata and a single empty YAML `proxies: []` list, without `proxy-providers` | Clear the list unless a move is pending |
| `200` with `[]`, `{}` or an empty Xray `outbounds` array | Keep the list, even with metadata |
| Only links Glitch does not read, such as `ssr://` or `socks4://` | Keep the list. Glitch accepts the update if it recognizes a scheme or finds metadata |
| Only malformed links such as `vless://example.com` | Keep the list, with metadata or without |
| `304` without a saved list | **No servers**. Glitch ignores any reason or message in the headers and asks again without cache validators |

Glitch recognizes but skips `ssr`, `hy`, `socks4`, `socks4a`, `snell`, `naive`, `brook`,
`juicity` and `masque` links. A valid `hysteria://` link counts as a server and can replace
the saved list even though [neither engine supports Hysteria 1](subscription.md#supported-protocols).

When the list contains no real servers, Glitch shows the names of these placeholders as messages.

- VLESS at `0.0.0.0:1` or SOCKS at `192.0.2.1:1`.
- SOCKS at `127.0.0.1:1080` if the response’s `subscription-userinfo` shows expiry or exhausted traffic.
- An Xray configuration with only `blackhole` outbounds if `announce` matches its name.

Unless a move is pending, a list of placeholders with no unreadable entries clears the
saved list if the subscription URL uses HTTPS or the response has recognized metadata.
Other addresses, even `127.0.0.1:1` or `0.0.0.0:443`, count as real servers and can replace the list.

```text
vless://00000000-0000-0000-0000-000000000000@0.0.0.0:1#Plan%20expired
socks://192.0.2.1:1#Device%20limit%20reached
```

A placeholder named “Device limit reached” supplies text only. Send the
[device-limit header](devices.md#device-limits) to select that reason.

## 402 Payment Required

| Body | Result |
|---|---|
| Usable servers | Update the list and show the plan status |
| Empty, even without metadata | Clear the list unless a move is pending |
| Only links Glitch does not read, such as `ssr://` or `socks4://` | Keep the list |
| Plain message without metadata in the body | Keep the list. With no saved servers, Glitch can show [your message](#what-the-client-shows-of-your-answer) |

If the response supplies no servers, a [device limit](devices.md#device-limits) comes first.
With or without servers, Glitch checks `subscription-userinfo` in this response for expiry,
then exhausted traffic. If none applies, Glitch shows **Payment required**. With saved servers,
the provider page reads **Payment required. Contact the provider**.

If the allowance resets, send a future `subscription-refill-date`. At the reset, the provider
page and list switch from exhausted traffic to payment required without waiting for an update,
unless the plan has expired. Glitch ignores reset dates already past when the response arrives.

Send `200` with servers after payment. A `304` clears the payment status only with a saved list.

## When Add finds no servers

On the **Add configuration** screen, the first matching condition determines the message.

| Condition | Message on Add |
|---|---|
| [Response over the limit](#oversized-responses) | **Subscription is too large** |
| Redirect from HTTPS to HTTP | **Link leads to insecure http** |
| No response | **No internet** if the device is offline, otherwise **Address unreachable** |
| `408` or `5xx` | **Server unavailable (408)** or the corresponding `5xx` code |
| `429` | **Too many requests (429)** |
| `200` with an HTML page | **No subscription at this link** |
| [Device-limit header](devices.md#device-limits) | **Device limit reached** |
| Expiry reached in this response | **Subscription expired** |
| Upload plus download equals or exceeds a positive total in this response | **Traffic used up** |
| `402` | **Payment required** |
| Other `4xx` with no expiry date and a past saved expiry | **Subscription expired** |
| Other `4xx` | **Not found (404)** or a refusal with the code, such as **Rejected by the provider (403)** |
| Unreadable server entries, including unsupported protocols | **Unsupported server format** |
| A plain message with no subscription metadata | **No subscription at this link** |
| None of the above | **No servers** |

When traffic runs out, a future `subscription-refill-date` gives the user the reset date.

On a phone or computer, Add and Home offer the same provider links when there are no servers.

| Reason | First choice | If absent |
|---|---|---|
| Payment required, expired or out of traffic | **Renew** opens `profile-web-page-url` | **Renew** opens `support-url` |
| Device limit | **Account** | **Support** |
| Empty or unreadable list | **Support** | **Account** |

A refusal, **Link leads to insecure http** or **No subscription at this link** offers **Paste link**.
For network failures or missing links, Add offers **Try again** and Home offers **Update**.
Returning from the provider’s page triggers another request.
Choosing **Later** in Add leaves the subscription saved for automatic retries.

On Android TV, Glitch shows `support-url` as text for a refusal and for the reasons in the
table above. Keep the address short. On Home the user can choose **Update** or **Delete**.

On Windows with Kill switch on, the VPN disconnected and downloads set to **Direct**,
**Update** first tries the subscription’s own servers. If none returns the list, Glitch asks
whether to [download without the VPN](../guides/kill-switch.md#download). **Update all** asks once
for all subscriptions. **Add** asks before the first request.

Approval covers one download per subscription, including HTTPS redirects and a new HTTPS
address you supply, even on another host. This direct download skips the fallback, cache
validators, routing profile and geo files. Glitch requests the subscription again after connecting.

## What the client shows of your answer

```http
HTTP/1.1 403 Forbidden
Content-Type: application/json
support-url: https://example.com/support

{"detail":"This link was replaced. Copy the new link from your account."}
```

With no servers, Add and Home show up to 300 UTF-16 code units. Glitch takes `announce` first,
then placeholder names, then a message from the response body. For `402` or a `200` with
subscription metadata, put the metadata in the headers and the message alone in the body.

Send UTF-8 plain text or a JSON object. Glitch reads the body regardless of `Content-Type`.
For JSON it takes the first string in `message`, `detail` or `error`, in that order.
Glitch skips text starting with `<`, JSON arrays and malformed JSON objects. It strips inline
tags, scripts and styles. A message can start with `#`, as in `#403 Account paused`.

Glitch keeps links, including their query strings. It omits the whole message if it repeats
a requested path outside a link, as in `Cannot GET /sub/abc123token`. This includes paths
requested during redirects. Glitch also skips subscription metadata and anything it recognizes
as a server list or configuration, even in base64. Leave out credentials and internal error details.

With saved servers, Glitch also shows up to 300 UTF-16 code units beside the list for
`401`, `403`, `404` or `410`. It omits the message if it treats the failure as temporary,
for example during a pending move. Put the reason first. Some layouts show only
a preview. On Windows, hover over it to read the full message. On TV, open **Details**.

For a `4xx` refusal except `402`, `408` and `429`, the notification centre shows the code and,
when known, the reason (**Device limit reached**, **Subscription expired** or **Traffic used up**).
The notice uses up to 300 UTF-16 code units of filtered body text. Beside saved servers,
Glitch prefers `announce` from the current response. After a restart or a background update,
it can show the matching notice’s text there even if the user dismissed the notice.
Each refusal updates the same notice without reopening it. After a successful update, the next
refusal creates a new notice.

## Fallback URL

```http
fallback-url: https://backup.example.com/sub/abc123token
```

Glitch tries the saved address once after a failed request, including timeouts, refused redirects,
unrecognized empty responses and `401`, `403`, `404` or `410`. It sends the same `x-hwid` if enabled,
without cache validators. An accepted `200`, `204`, `304` or `402` skips the fallback.

A backup that supplies servers takes precedence. If the primary response is
[too large](#oversized-responses) or redirects from HTTPS to HTTP, a backup without servers
cannot replace that result. An oversized backup or one that redirects from HTTPS to HTTP
leaves the primary result in effect. Otherwise an accepted backup takes precedence.

If the backup also fails, its result applies with these exceptions.

- If the backup is unreachable, the primary’s response stands. For a primary `410`, Glitch
  retries both addresses on the usual schedule.
- A backup `401`, `403` or `404` leaves a temporary HTTP failure from the primary in effect.
- A failed backup, even a `410`, respects the primary’s `Retry-After`. Without that wait or
  a pending move, a backup `410` can stop scheduled updates after a previous success.

Only an accepted `200`, `204` or `402` from the primary sets or replaces `fallback-url`.
Repeat it to keep the backup. Omitting it withdraws the backup unless a move is pending.
A `304`, a failed request or the backup’s own response leaves it unchanged, even if the backup
sends `fallback-url`. A move clears the old backup. Send `fallback-url` with the new primary’s first list.
See [address restrictions](routing.md#addresses-you-name).

## Retry schedule

With servers, the user chooses Auto, 1, 4, 12 or 24 hours. Auto uses `profile-update-interval`
or 12 hours. Unless a move is pending, `401`, `403` and `404` raise the interval to at least 24 hours.
Glitch checks for due updates at startup and every 15 minutes while running. Android also schedules
a background check about once an hour.

Without servers, Glitch normally waits 1, 5, 15 and 30 minutes between attempts, then retries hourly.
It can retry when the network returns or the user reopens the app, even after a `410`
stops scheduled checks. Neither event shortens the 24-hour wait after an
[oversized response](#oversized-responses). The user can always request an update.

`Retry-After` accepts seconds or an HTTP date on temporary HTTP failures such as `429` and `503`.
It postpones automatic attempts for up to 24 hours, including across restarts. It does not shorten
a longer wait.

During Add, Glitch can retry a `5xx` or `429` twice, waiting two seconds by default.
A positive `Retry-After` of at most five seconds sets the delay. A longer one ends these quick retries.
Connection, DNS and TLS failures also allow two retries. A timeout allows one retry on the first
attempt. Glitch skips quick retries when it detects that the device is offline.

## Redirects and timeouts

Glitch follows up to five `301`, `302`, `303`, `307` or `308` redirects, including changes of host.
Glitch refuses a redirect from HTTPS to HTTP and shows **Link leads to insecure http**.
It also refuses redirects from public to local addresses.

Over HTTPS, a `301` or `308` to another host can [move the subscription](subscription.md#moving-a-subscription)
from the primary or a proposed address. Move headers take priority. A same-host redirect or
a redirect from a backup alone cannot move the subscription.

For a chain of `301` and `308` redirects, Glitch remembers the last target if its host differs
from the starting host. The first `302`, `303` or `307` and all later redirects apply only to this
download. If the download supplies servers, Glitch saves the permanent target without a second
request. Otherwise it retries that target on each update unless an earlier move is pending.

Allow at most ten seconds to connect, receive the response headers or wait between body chunks.
Glitch allows five minutes for the whole download, including redirects and attempts through
your servers. Each request gets an equal share of the time left among known addresses still to try.
The [body limit](subscription.md#body-formats) is 8 MiB.
