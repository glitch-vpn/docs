---
hide:
  - toc
---

# Block sites by part of a domain name

A `keyword` rule looks for the text anywhere in the domain name. For example, blocking `playtest` blocks both `playtest.example.org` and `myplaytest.example.com`. To block just the first one, use an [exact match](rule-full.md) with **Block**.

=== "Android"

    <!-- film rules -->

    ### Open your rules

    In **Settings**, turn on **Advanced settings**. Open **Routing**, tap **My rules** and scroll down to **Rules**.

    ### Enter part of the domain

    Tap **Add rule**. Select `keyword` and enter `playtest`.

    ### Block matching sites

    Under **Action**, select **Block** and tap **Add**.

    ### Check the rule

    In the table, `reject` next to `playtest` means Glitch blocks sites with `playtest` in the domain name.

    <!-- /film -->

=== "Windows"

    <!-- film rules-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Enter part of the domain

    Under **Rules**, click **Add rule**. Select `keyword` and enter `playtest`.

    ### Block matching sites

    Under **Action**, select **Block** and click **Add**.

    ### Check the rule

    In the table, `reject` next to `playtest` means Glitch blocks sites with `playtest` in the domain name.

    <!-- /film -->

## Which rule type do I need?

- [Bypass the VPN for a domain and its subdomains · `domain`](rule-domain.md)
- [Create a rule for one exact hostname · `full`](rule-full.md)
- [Block trackers with numbered hostnames · `regexp`](rule-regexp.md)
- [Block a category of sites · `geosite`](rule-geosite.md)
- [Use the VPN for an address range · `ip/cidr`](rule-ip.md)
- [Bypass the VPN for a country’s IP ranges · `geoip`](rule-geoip.md)
- [Bypass the VPN for an Android app · `app`](rule-app.md)
- [Keep a Windows program offline while the VPN is on · `process`](rule-process.md)

By default, `ip/cidr` and `geoip` match connections made by IP address. For a site you open by name, [enter its domain](rule-domain.md) or [choose a country](route-country.md).

## Which action should I choose?

- **Proxy** sends connections through the VPN. The table shows `proxy`.
- **Direct** bypasses the VPN. The table shows `direct`.
- **Block** stops the connection. The table shows `reject`.
- **Server** lets you pick [one server](route-to-server.md) or [a chain](route-chain.md). The table shows the server names.

For an Android app, you can choose **Direct** or **Proxy**. For a Windows program, you can also choose **Block**.

## Enter several rules at once

Under **My rules**, switch from **Table** to **Text**. Keep the lines you still need. Deleting a line and selecting **Save** removes that rule.

Add one rule per line, starting with the action. For a block, type `block` even though the table shows `reject`. Enter IP addresses and ranges without the `ip/cidr:` prefix.

```
direct domain:library.example.org
direct 192.168.0.0/16
block keyword:playtest
proxy full:catalog.library.example.org
```

Select **Save**. If the button is unavailable, correct the line shown in the error. Rules for a specific server or chain stay in the table. Switch to **Table** to edit them.

## Which rule wins? { #order }

For sites and IP addresses, Glitch uses the first active group with a matching rule. To give a different group priority, [move it higher in the list](priority.md).

Within a group, a more specific match wins. For example, a `full` rule for `catalog.library.example.org` is more specific than a `domain` rule for `library.example.org`. That lets you [use the VPN for the catalogue](rule-full.md) and open the rest of the library site directly.

1. For hostnames, Glitch checks `full` first, then `domain` from the most specific subdomain to the parent domain. Next come `keyword` and `regexp`, then `geosite` and whole domain endings like `de`.
2. For IP addresses, narrower ranges take priority over wider ones. Both come before `geoip`.
3. For equally specific matches, the order is **Block**, **Direct**, **Server**, **Proxy**.

On Android, the first rule for an app usually wins. For a Windows program, **Block** takes priority over **Direct**, then **Proxy**, regardless of group order. [See how provider rules affect apps](priority.md).

When no rule matches, **Catch All** above the groups sets the default route. Choose **proxy** for the VPN or **direct** to bypass it.

## Edit or remove a rule

In **Table** view, open the rule, make your changes and select **Save**.

- On Android, tap the row to open the rule. To remove it, tap **Delete** in the form.
- On Windows, click the pencil to edit or **×** to remove the rule.

If you removed a rule by mistake, select **Undo** in the message that appears.

??? question "Why did a rule stop working?"
    Select **Errors** or **Unsupported** in the table and read the message under the rule. For a missing category or country, [refresh the geo file](profiles.md#geo-files). If your engine doesn’t support the rule, [switch engines](compatibility.md). Then [check the route](inspector.md).

[Other routing rules](routing.md)
