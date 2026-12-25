---
hide:
  - toc
---

# Let a site or an app go without the VPN

If your bank refuses VPN connections, let its site connect directly. For a banking app, [exclude the whole app](bypass-app.md). Android TV lets you choose apps only.

=== "Android"

    <!-- film bypass 0 3 6 7 -->

    ### Routing

    Open **Settings** › **Routing**. With **All through VPN** selected, choose **Add rule**.

    ### Bank website

    Choose **Site** and enter the bank’s domain, for example `bank.example.com`. Leave **Bypass VPN** selected and choose **Add**.

    ### Apply the rule

    If connected, select **Reconnect**. Otherwise the rule takes effect next time you connect.

    ### Check the list

    Find `bank.example.com` under **Bypass VPN**. Open the site in your browser.

    <!-- /film -->

=== "Windows"

    <!-- film bypass-windows 0 3 6 7 -->

    ### Routing

    Open **Settings** › **Routing**. With **All through VPN** selected, choose **Add rule**.

    ### Bank website

    Choose **Site** and enter the bank’s domain, for example `bank.example.com`. Leave **Bypass VPN** selected and choose **Add**.

    ### Apply the rule

    If connected, select **Reconnect**. Otherwise the rule takes effect next time you connect.

    ### Check the list

    Find `bank.example.com` under **Bypass VPN**. Open the site in your browser.

    <!-- /film -->

=== "Android TV"

    <!-- film bypass-tv 0 3 4 -->

    ### App routing

    Open **Settings**, then **Routing**. With **All through VPN** selected, open **Split tunneling**.

    ### Pick apps

    Tick each app with OK, for example *Chrome*. **Bypass VPN** is already selected on the left, so these apps will connect directly.

    ### Apply

    Press Back and check the app count. Reconnect if the VPN is running.

    <!-- /film -->

??? question "Does this include subdomains?"
    Yes. `bank.example.com` includes `pay.bank.example.com`. To exclude just one name, use [full](rule-full.md).

??? question "How do I remove it?"
    Select **×** next to the entry and reconnect.

??? question "Why did the excluded app go offline on Android?"
    Android’s **Block connections without VPN** also blocks excluded apps. Check the [kill switch settings](kill-switch.md).

[Find another routing rule](routing.md)
