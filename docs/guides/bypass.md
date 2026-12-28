---
hide:
  - toc
---

# Bypass the VPN for a website or app

If your bank’s website won’t load with the VPN on, add an exception for it. Your browser will connect to the bank directly. You can leave the VPN on for other sites.

If you use a banking app, [exclude the app instead](bypass-app.md). On Android TV, you can only exclude whole apps.

=== "Android"

    <!-- film bypass -->

    ### Start a new rule

    Open **Settings** › **Routing**. Make sure **All through VPN** is selected, then tap **Add rule**.

    ### Enter your bank’s domain

    Tap **Site**. Enter just the domain. If the address is `https://bank.example.com`, type `bank.example.com`. Leave **Bypass VPN** selected and tap **Add**.

    ### Reopen the site

    Your bank’s domain should appear under **Bypass VPN**. Leave the VPN on and open the site again in your browser.

    <!-- /film -->

=== "Windows"

    <!-- film bypass-windows -->

    ### Start a new rule

    Open **Settings** › **Routing**. Make sure **All through VPN** is selected, then click **Add rule**.

    ### Enter your bank’s domain

    Click **Site**. Enter just the domain. If the address is `https://bank.example.com`, type `bank.example.com`. Leave **Bypass VPN** selected and click **Add**.

    ### Reopen the site

    Your bank’s domain should appear under **Bypass VPN**. Leave the VPN on and open the site again in your browser.

    <!-- /film -->

=== "Android TV"

    <!-- film bypass-tv -->

    ### Open the app list

    Open **Settings**, highlight **Routing** and press Right on your remote. With **All through VPN** selected, open **Split tunneling**.

    ### Choose an app

    Highlight an app such as *Chrome* and press OK. With **Bypass VPN** selected on the left, Chrome connects directly to every site you visit.

    ### Check your selection

    Look for a check mark next to *Chrome*, then press Back on your remote.

    <!-- /film -->

??? question "Where’s the Add rule button?"
    If you don’t see it at the top, turn off **Advanced settings**. You’ll find the switch in **Settings** on your phone or **Settings** › **General** on Windows. Then go back to **Routing**.

??? question "Do I need to add subdomains separately?"
    No. If you add `bank.example.com`, then `pay.bank.example.com` will also bypass the VPN. To exclude just `bank.example.com`, [create a `full` rule](rule-full.md) with **Direct** instead of adding a site.

??? question "How do I remove an exception?"
    Select **×** next to the domain. On your TV, open **Split tunneling**, highlight the app and press OK to clear the check mark. Then press Back.

??? question "Why did my Android app lose internet access when I excluded it?"
    When **Block connections without VPN** is on, Android won’t let excluded apps go online. [Check your kill switch settings](kill-switch.md).

[Other routing rules](routing.md)
