# Responses and errors

## What happens to the server list

| Response | Saved servers | Next automatic request |
|---|---|---|
| `200` with servers | Replace the list with the readable entries | Subscription interval |
| Empty `200` or `204` with [metadata](subscription.md#metadata) | Clear the list | [Empty list schedule](#retry-schedule) |
| `304 Not Modified` | Keep the list and metadata, update the fetch time | Depends on whether there are servers |
| [`402 Payment Required`](#402-payment-required) | Depends on the body | Depends on whether there are servers |
| `401`, `403`, `404` | Keep the list | With servers, wait at least a day |
| `410 Gone` | Keep the list | After a previous success, stop scheduled updates |
| `408`, `429`, `5xx`, other unhandled codes or a network error | Keep the list | [Retry schedule](#retry-schedule) |

For `401`, `403` and `404`, the status reads **The provider rejected the update**.
For `410` it reads **This subscription has ended**. A temporary failure shows
**Update failed, will retry**. Glitch tries a saved [fallback URL](#fallback-url) first.
No response deletes the subscription or disconnects a running session. A server removed during
a session can stay in use until that session ends. Enforce access on your servers.

## Serving no servers

To clear a list deliberately, send a recognized subscription field even when there is no body.

```http
HTTP/1.1 204 No Content
profile-title: Example VPN
profile-web-page-url: https://example.com/account
support-url: https://example.com/support
```

For `200`, an empty body or a body containing only `#` metadata lines also works with at least
one recognized field. `Content-Disposition` alone and the device-limit headers alone do not count.
To clear the list and show a message, leave the body empty and put the message in
[`announce`](subscription.md#announcements). Send a fresh list with `200` when access resumes.

| Other response | Result |
|---|---|
| Empty `200` or `204` without metadata | Failed update. Keep the list and try the fallback |
| `200` with an HTML page or plain message, no server links and no metadata | Failed update. Keep the list |
| `200` with an HTML page or plain message, no server links and recognized metadata | Glitch accepts the update, keeps the list and never shows the body |
| Only unsupported links such as `ssr://` or `socks4://` | Keep the list. Glitch accepts the update if it recognizes the protocol or finds metadata |
| Only links Glitch cannot read, such as `vless://example.com` | Keep the list, with metadata or without |
| `304` without a saved list | Still no servers. Glitch asks again without cache validators |

If only unsupported protocols are present, Glitch recognizes `ssr`, `hy`, `socks4`, `socks4a`,
`snell`, `naive`, `brook`, `juicity` and `masque` as server links. A list containing
only unknown schemes and no metadata fails the update.

Glitch treats only VLESS at `0.0.0.0:1` and SOCKS at `192.0.2.1:1` as placeholders, and only
when **all** parsed servers are such links. Any other server, even one at `127.0.0.1:1` or
`0.0.0.0:443`, counts as a real one and replaces the saved list.

Glitch reads placeholder names as messages. They clear the list over HTTPS or with
recognized metadata. Over HTTP without metadata a `200` leaves the saved list alone.

```text
vless://00000000-0000-0000-0000-000000000000@0.0.0.0:1#Plan%20expired
socks://192.0.2.1:1#Device%20limit%20reached
```

A placeholder named “Device limit reached” supplies text only. Send the
[device-limit header](devices.md#device-limits) to select that reason.

## 402 Payment Required

| Body | Result |
|---|---|
| Usable servers | Update the list and show the payment status |
| Empty, even without metadata | Clear the list |
| Only unsupported schemes | Keep the list |
| Plain message without metadata | Keep the list and use the message on Add |

Glitch processes `402` as a subscription response, including its metadata. The status reads
**Payment required. Contact the provider**. There is no subscription-end notification.
Send `200` with servers after payment. A `304` also clears the payment status but cannot restore servers.

## When Add finds no servers

Glitch checks the following conditions in order. The first match determines the message.
If an update leaves a usable list in place, the user can still choose those servers.

| Condition | Message on Add |
|---|---|
| No response | **No internet** if the device is offline, otherwise **Address unreachable** |
| `408` or `5xx` | **Server unavailable** with the code |
| `429` | **Too many requests (429)** |
| [Device-limit header](devices.md#device-limits) | **Device limit reached** |
| `402`, expiry reached, or upload plus download at or above a positive total | **Subscription expired**, or **Traffic used up** if the saved allowance is exhausted and the date has not passed |
| Other `4xx` | **Not found (404)** or **Rejected by the provider** with the code |
| Unreadable server entries, including unsupported protocols | **Unsupported server format** |
| None of the above | **No servers** |

For a refusal, Glitch can use the saved expiry if the response supplies none. When traffic runs out,
a future `subscription-refill-date` gives the user the reset date. If the Windows Kill switch
blocks the request, Add shows **Download blocked by Kill switch**.

On a phone or computer, Add and Home offer the same provider links when there are no servers.

| Reason | First choice | If absent |
|---|---|---|
| Expired or out of traffic | **Renew** opens `profile-web-page-url` | **Renew** opens `support-url` |
| Device limit | **Account** | **Support** |
| Empty or unreadable list | **Support** | **Account** |

A refusal offers **Paste link**. For network failures or missing links, Add offers **Try again**
and Home offers **Update**. Returning from the provider’s page triggers another request.
Choosing **Later** in Add leaves the subscription saved for automatic retries.

## What the client shows of your answer

```http
HTTP/1.1 403 Forbidden
Content-Type: application/json
support-url: https://example.com/support

{"detail":"This link was replaced. Copy the new link from your account."}
```

**Add and Home** show up to 300 UTF-16 code units. Glitch takes `announce` first, then placeholder names,
then the body of an HTTP error (`400` or higher). Send UTF-8 plain text or a JSON object.
Glitch checks for a string in `message`, `detail` and `error`, in that order.
HTML pages and JSON arrays supply no message here. For `402`, send the message alone in the body
and put metadata in the headers.

**The notification centre** records a `4xx` refusal except `402`, `408` and `429`. It shows the code
and up to 200 UTF-16 code units of the body, stripping HTML tags, scripts and styles. JSON appears as text.
The first refusal stays until an update succeeds. Leave out credentials and internal error details.

## Fallback URL

```http
fallback-url: https://backup.example.com/sub/abc123token
```

Glitch tries the saved address once after a failed request, including timeouts, refused redirects,
unrecognized empty responses and `401`, `403`, `404` or `410`. It sends the same `x-hwid` if enabled,
without cache validators. An accepted `200`, `204`, `304` or `402` skips the fallback.

The fallback result applies unless one of these conditions holds.

- The primary returned an HTTP response and the fallback did not respond.
- The primary returned a temporary HTTP failure and the fallback returned `401`, `403` or `404`.
- Both responses were temporary failures and the primary supplied a valid `Retry-After`.

In those cases Glitch keeps the primary response. If the primary returned `410` and the fallback
could not be reached, Glitch treats the failure as temporary and tries both addresses again
on the usual schedule. A `410` from the fallback always takes effect.

Repeat `fallback-url` in each replacement response, including one served by the fallback.
A `304` keeps the address. See [address restrictions](routing.md#addresses-you-name).

## Retry schedule

**With servers**, the user chooses Auto, 1, 4, 12 or 24 hours. Auto uses `profile-update-interval`
or 12 hours. A `401`, `403` or `404` raises the interval to at least 24 hours. Glitch checks for due
updates at startup and every 15 minutes while running. Android also schedules a background check
about once an hour.

**Without servers**, the waits between scheduled attempts are 1, 5, 15 and 30 minutes, then one hour
each. Glitch can try sooner when the network returns or the user reopens the app. On resume it
normally waits until a minute has passed since the last attempt. It can try immediately after
an offline failure if the network is back. Network returns trigger at most one retry round every
ten seconds. A direct switch from Wi-Fi to mobile data need not trigger a retry.
A `410` stops scheduled checks only after a previous successful response. An empty subscription
can still be checked on app or network return. The user can always request an update.

**`Retry-After`** accepts seconds or an HTTP date on temporary HTTP failures such as `429` and `503`.
It postpones automatic attempts for up to 24 hours, including across restarts. It does not shorten
a longer wait.

**During Add**, Glitch can retry a `5xx` or `429` twice, waiting two seconds by default.
A positive `Retry-After` of at most five seconds sets the delay. A longer one ends these quick retries.
Connection, DNS and TLS failures also allow two retries. A timeout allows one retry on the first
attempt. Glitch skips quick retries when it detects that the device is offline.

## Redirects and timeouts

Glitch follows up to five `301`, `302`, `303`, `307` or `308` redirects, including changes of host.
It refuses HTTPS to HTTP and public to local redirects. Redirects leave the saved URL unchanged.
To move permanently, send [`new-url` or `new-domain`](subscription.md#metadata) for confirmation.

Allow at most ten seconds to connect, receive the response headers or wait between body chunks.
The body has a five-minute total limit and an [8 MiB size limit](subscription.md#body-formats).
