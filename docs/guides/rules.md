---
hide:
  - toc
---

# Block names containing a keyword

Use `keyword` when the same fragment occurs in different domains. The example `ads` also catches `downloads.example.org`. For ad filtering, prefer the [ready-made list](block-ads.md). [Compare rule types](routing.md).

=== "Android"

    <!-- film rules 0 3 6 9 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings**, then open **Routing**. Choose **My rules** if another group is open.

    ### Match a name

    Under **Rules** select **Add rule**. Choose `keyword` and enter `ads`.

    ??? question "Which sites will match?"
        Any name containing `ads` matches, even if the site has no ads. Use `full` to match one exact name.

    ### Block matches

    Choose **Block**, then **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Find `ads` in the group. The block applies on the next connection.

    <!-- /film -->

=== "Windows"

    <!-- film rules-windows 0 3 6 9 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings**, then open **Routing**. Choose **My rules** if another group is open.

    ### Match a name

    Under **Rules** select **Add rule**. Choose `keyword` and enter `ads`.

    ??? question "Which sites will match?"
        Any name containing `ads` matches, even if the site has no ads. Use `full` to match one exact name.

    ### Block matches

    Choose **Block**, then **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Find `ads` in the group. The block applies on the next connection.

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

**Proxy** sends matches through the VPN, **Direct** bypasses it and **Block** stops the connection. **Server** lets you choose [one server](route-to-server.md) or a [chain](route-chain.md) for a name or address. Android apps can only use **Direct** or **Proxy**. Windows processes can also use **Block**.

## Enter several rules at once

Switch from **Table** to **Text**. Enter one rule per line, starting with the action.

```
direct domain:example.com
direct 192.168.0.0/16
block keyword:ads
proxy full:catalog.library.example.org
```

## Which rule wins?

For a site or address, the first applicable group with a match wins. Drag a group higher to give it priority. On Android, hold its handle first. Check **See what applies to a server** for the server you use.

Within that group, names are checked from `full` to `domain` (longer suffix first), then `keyword` and `regexp`, then `geosite`. Narrower IP ranges beat wider ones, and both beat `geoip`. For equally specific matches, **Block** wins over **Direct**, then **Proxy**. [Windows processes](rule-process.md) follow their own order.

**Catch All** sets the default for unmatched traffic. Choose **proxy** for the VPN or **direct** for a direct connection.

[Find another routing rule](routing.md)

## Fix or remove a rule

In **Text**, keep existing lines you still need. Correct the first line named in the error, for example change `blok keyword:ads` to `block keyword:ads`. Choose **Save** once the errors are gone. Move a line by cutting and pasting it before saving. For priority between groups, [move the group](priority.md). Rules with a specific server stay in **Table**.

In **Table**, tap a row on Android or click its pencil on Windows to edit it. To remove the example block, hold the row on Android or tick it on Windows, then choose **Delete**. **Undo** in the message restores it. Reconnect and retry the same site. If the keyword caught other sites, replace it with [one exact host](rule-full.md).

??? question "A rule stopped working after a change?"
    Filter by **Errors** to find invalid values or **Unsupported** to see what the current mode or engine leaves out. Read the reason under the row. Correct it or [change the engine](compatibility.md), select **All**, reconnect and [check the route](inspector.md).
