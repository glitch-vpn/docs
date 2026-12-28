---
hide:
  - toc
---

# Block a site while the VPN is on

One rule blocks the site and its subdomains. On Android, a browser you’ve excluded from the VPN can still open the site.

Glitch can’t block individual sites on Android TV.

=== "Android"

    <!-- film block-site -->

    ### Start a new rule

    Open **Settings** › **Routing** and tap **Add rule**.

    ### Enter the domain

    Tap **Site** and enter the domain you want to block. For example, `games.example.com` also covers `play.games.example.com`.

    ### Block the site

    Select **Block**, then tap **Add**.

    ### Check that the site is blocked

    The domain should appear under **Block**. Open the site in a browser that uses the VPN. The page should fail to load.

    <!-- /film -->

=== "Windows"

    <!-- film block-site-windows -->

    ### Start a new rule

    Open **Settings** › **Routing** and click **Add rule**.

    ### Enter the domain

    Click **Site** and enter the domain you want to block. For example, `games.example.com` also covers `play.games.example.com`.

    ### Block the site

    Select **Block**, then click **Add**.

    ### Check that the site is blocked

    The domain should appear under **Block**. Open the site in a browser that uses the VPN. The page should fail to load.

    <!-- /film -->

??? question "Where’s the Add rule button?"
    If you don’t see it at the top, turn off **Advanced settings**. You’ll find the switch in **Settings** on your phone or **Settings** › **General** on Windows. Then go back to **Routing**.

??? question "What if the site already bypasses the VPN?"
    Glitch moves the domain from **Bypass VPN** to **Block**. To open the site directly again, [add it back to your exceptions](bypass.md).

??? question "How do I unblock the site?"
    Under **Block**, select **×** next to the domain.

[Other routing rules](routing.md)
