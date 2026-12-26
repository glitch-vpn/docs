---
hide:
  - toc
---

# Block sites by a word in the domain

A `keyword` rule for `playtest` blocks both `playtest.example.org` and `myplaytest.example.com`. For [one exact name](rule-full.md), choose `full`.

=== "Android"

    <!-- film rules 0 3 6 8 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings**, then open **Routing** › **My rules**.

    ### Match a name

    Under **Rules** select **Add rule**. Choose `keyword` and enter `playtest`.

    ### Block matches

    Choose **Block**, then **Add**.

    ### Check the rule

    Look for `reject` beside `playtest`.

    <!-- /film -->

=== "Windows"

    <!-- film rules-windows 0 3 6 8 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings**, then open **Routing** › **My rules**.

    ### Match a name

    Under **Rules** select **Add rule**. Choose `keyword` and enter `playtest`.

    ### Block matches

    Choose **Block**, then **Add**.

    ### Check the rule

    Look for `reject` beside `playtest`.

    <!-- /film -->

## Choose a match

- [Domain and subdomains · domain](rule-domain.md)
- [Exact name · full](rule-full.md)
- [Name pattern · regexp](rule-regexp.md)
- [Domain list · geosite](rule-geosite.md)
- [Address range · ip/cidr](rule-ip.md)
- [Country addresses · geoip](rule-geoip.md)
- [Android app · app](rule-app.md)
- [Windows program · process](rule-process.md)

By default, `ip/cidr` and `geoip` match connections made by IP address. For sites opened by name, use [domain](rule-domain.md) or a [country rule](route-country.md).

**Proxy** sends traffic through the VPN, **Direct** bypasses it and **Block** stops the connection. For a domain or IP address, **Server** lets you choose [one server](route-to-server.md) or a [chain](route-chain.md).

## Enter several rules at once

Switch from **Table** to **Text**. Keep the lines you still need and add one rule per line, starting with the action. Choose **Save** to apply the whole list.

```
direct domain:library.example.org
direct 192.168.0.0/16
block keyword:playtest
proxy full:catalog.library.example.org
```

## Which rule wins?

For sites and IP addresses, the first active group with a matching rule wins. [Move a group higher](priority.md) to give it priority.

Within a group, more specific rules take priority.

1. For names, `full` comes first, then `domain` (more specific domains first), then `keyword` and `regexp`, then `geosite` and whole domain endings like `de`.
2. For IP addresses, narrower ranges come before wider ones. Both come before `geoip`.
3. For equally specific matches, the order is **Block**, **Direct**, **Server**, **Proxy**.

[Windows processes](rule-process.md) follow their own order.

**Catch All** sets the default for unmatched traffic. Choose **proxy** for the VPN or **direct** for a direct connection.

## Fix or remove a rule

In **Text**, correct the line named in the error and choose **Save**. Edit rules with a specific server in **Table**.

In **Table** on Android, tap a row to edit the rule. To remove it, tap **Delete** in the form. On Windows, click the pencil to edit or **×** to remove. **Undo** restores the rule.

??? question "A rule stopped working after a change?"
    Select **Errors** or **Unsupported** and read the reason under the rule. Correct the value, refresh the [geo file](profiles.md) or [change the engine](compatibility.md). Then [check the route](inspector.md).

[Find another routing rule](routing.md)
