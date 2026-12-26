---
hide:
  - toc
---

# Let a site or an app go without the VPN

If your bank refuses VPN connections, let its site connect directly. For a banking app, [exclude the whole app](bypass-app.md). Android TV lets you choose apps only.

=== "Android"

    <!-- film bypass 0 3 6 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule** in **All through VPN** mode.

    ### Bank website

    Choose **Site** and enter your bank’s domain, for example `bank.example.com`. Keep **Bypass VPN** selected and choose **Add**.

    ### Check the list

    Find the bank’s domain under **Bypass VPN**. Open the site in your browser.

    <!-- /film -->

=== "Windows"

    <!-- film bypass-windows 0 3 6 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule** in **All through VPN** mode.

    ### Bank website

    Choose **Site** and enter your bank’s domain, for example `bank.example.com`. Keep **Bypass VPN** selected and choose **Add**.

    ### Check the list

    Find the bank’s domain under **Bypass VPN**. Open the site in your browser.

    <!-- /film -->

=== "Android TV"

    <!-- film bypass-tv 0 3 4 -->

    ### App routing

    Open **Settings**, move to **Routing**, press Right and open **Split tunneling** with **All through VPN** selected.

    ### Pick apps

    Tick each app with OK, for example *Chrome*. **Bypass VPN** is already selected on the left, so these apps will connect directly.

    ### Check the list

    Check the tick beside *Chrome*, then press Back.

    <!-- /film -->

??? question "No Add rule button at the top?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows.

??? question "Does this include subdomains?"
    Yes. `bank.example.com` includes `pay.bank.example.com`. For just one name, use [full](rule-full.md) with **Direct**.

??? question "How do I remove it?"
    Select **×** next to the site. On TV, open **Split tunneling** and untick the app with OK.

??? question "Why did the excluded app go offline on Android?"
    Android’s **Block connections without VPN** also blocks excluded apps. Check the [kill switch settings](kill-switch.md).

[Find another routing rule](routing.md)
