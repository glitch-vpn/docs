---
hide:
  - toc
---

# Exclude an app from the VPN

Exclude a browser and every site you open in it will bypass the VPN. Other apps keep their usual routes. For just one site, [exclude its domain](bypass.md).

=== "Android"

    <!-- film bypass-app -->

    ### Start a new rule

    Open **Settings** › **Routing**. Make sure **All through VPN** is selected, then tap **Add rule**.

    ### Choose an app

    Tap **App**. Check the box next to an app such as *Chrome*. Leave **Bypass VPN** selected.

    ### Save your selection

    Tap **Add 1**. If you picked more than one app, the number on the button shows how many you selected.

    ### Check the list

    You should see *Chrome* under **Bypass VPN**.

    <!-- /film -->

    ??? question "Why does Glitch say “Not supported in Proxy mode”?"
        Android needs a VPN connection to apply app rules. Open **Settings** › **Connection** › **Connection mode** and choose **VPN**.

=== "Windows"

    <!-- film bypass-app-windows -->

    ### Start a new rule

    Open **Settings** › **Routing**. Make sure **All through VPN** is selected, then click **Add rule**.

    ### Choose an app

    Click **App**. Check the box next to an app such as *Microsoft Edge*. Leave **Bypass VPN** selected.

    ### Save your selection

    Click **Add 1**. If you picked more than one app, the number on the button shows how many you selected.

    ### Check the list

    Look for the filename under **Bypass VPN**. For Microsoft Edge, it’s `msedge.exe`.

    <!-- /film -->

=== "Android TV"

    <!-- film bypass-tv -->

    ### Open the app list { #tv }

    Open **Settings**, highlight **Routing** and press Right on your remote. With **All through VPN** selected, open **Split tunneling**.

    ### Choose an app

    Highlight an app such as *Chrome* and press OK. With **Bypass VPN** selected on the left, Chrome connects directly to every site you visit.

    ### Check your selection

    Look for a check mark next to *Chrome*, then press Back on your remote to apply the change.

    <!-- /film -->

??? question "Why isn’t my Android app on the list?"
    Clear **Hide system apps** below the search box on your phone or to the left of the list on your TV.

??? question "Where’s the Add rule button?"
    If you don’t see it at the top, turn off **Advanced settings**. You’ll find the switch in **Settings** on your phone or **Settings** › **General** on Windows. Then go back to **Routing**.

??? question "What if my Windows program isn’t listed?"
    Start the program and click **Running**, or click **Browse…** and choose its `.exe` file. The rule applies to every program with that filename, in any folder.

??? question "How do I remove an exception?"
    Select **×** next to the app under **Bypass VPN**. On your TV, open **Split tunneling**, highlight the app and press OK to clear the check mark. Then press Back.

??? question "Why did my Android app lose internet access when I excluded it?"
    When **Block connections without VPN** is on, Android won’t let excluded apps go online. [Check your kill switch settings](kill-switch.md).

[Other routing rules](routing.md)
