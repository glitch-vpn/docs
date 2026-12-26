---
hide:
  - toc
---

# Block a site while connected

Glitch blocks the site in apps that use the VPN.

=== "Android"

    <!-- film block-site 0 3 5 7 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule**.

    ### Site and subdomains

    Choose **Site** and enter the domain you want to block, for example `games.example.com`. This includes `play.games.example.com`.

    ### Block connections

    Choose **Block**, then **Add**.

    ### Check the list

    Find the domain under **Block**. In a browser that uses the VPN, the site should no longer open.

    <!-- /film -->

=== "Windows"

    <!-- film block-site-windows 0 3 5 7 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule**.

    ### Site and subdomains

    Choose **Site** and enter the domain you want to block, for example `games.example.com`. This includes `play.games.example.com`.

    ### Block connections

    Choose **Block**, then **Add**.

    ### Check the list

    Find the domain under **Block**. In a browser that uses the VPN, the site should no longer open.

    <!-- /film -->

??? question "No Add rule button at the top?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows.

??? question "What if the site already bypasses the VPN?"
    Adding the same site to **Block** moves it out of the other list. To restore the previous route, remove the block and add the [bypass rule](bypass.md) again.

??? question "How do I remove it?"
    Select **×** next to the entry.

[Find another routing rule](routing.md)
