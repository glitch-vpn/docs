---
hide:
  - toc
---

# Block a site while connected

Stop a distracting site from opening during a work session. The rule applies to traffic handled by Glitch while connected.

=== "Android"

    <!-- film block-site 0 3 5 8 -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule**.

    ### Site and subdomains

    Choose **Site** and enter `games.example.com`. This includes `play.games.example.com`.

    ### Block connections

    Choose **Block**, then **Add**. If connected, select **Reconnect**.

    ### Check the list

    Find the site under **Block**. Try a new connection in a browser that uses the VPN.

    <!-- /film -->

=== "Windows"

    <!-- film block-site-windows 0 3 5 8 -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule**.

    ### Site and subdomains

    Choose **Site** and enter `games.example.com`. This includes `play.games.example.com`.

    ### Block connections

    Choose **Block**, then **Add**. If connected, select **Reconnect**.

    ### Check the list

    Find the site under **Block**. Try a new connection in a browser that uses the VPN.

    <!-- /film -->

??? question "What if the site already bypasses the VPN?"
    Adding the same site to **Block** moves it out of the other list. To restore access, remove the block and add the [bypass rule](bypass.md) again.

??? question "How do I remove it?"
    Select **×** next to the entry and reconnect.

[Find another routing rule](routing.md)
