---
hide:
  - toc
---

# Exclude an app from the VPN

Use one browser for local sites and keep your other apps on the VPN. If only one site needs this, [exclude its domain](bypass.md).

=== "Android"

    <!-- film bypass-app 0 3 5 6 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule** in **All through VPN** mode.

    ### Choose the app

    Choose **App**, tick *Chrome* and keep **Bypass VPN** selected.

    ### Save the exception

    Choose **Add 1**.

    ### Check the list

    Find *Chrome* under **Bypass VPN**.

    <!-- /film -->

    ??? question "Does the rule say “Not supported in Proxy mode”?"
        In **Settings** › **Connection** › **Connection mode**, choose **VPN**.

=== "Windows"

    <!-- film bypass-app-windows 0 3 5 6 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule** in **All through VPN** mode.

    ### Choose the app

    Choose **App**, tick *Microsoft Edge* and keep **Bypass VPN** selected.

    ### Save the exception

    Choose **Add 1**.

    ### Check the list

    Find `msedge.exe` under **Bypass VPN**.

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

??? question "Why did the excluded app go offline on Android?"
    Android’s **Block connections without VPN** also blocks excluded apps. Check the [kill switch settings](kill-switch.md).

??? question "Can’t find a Windows program?"
    Choose **Running** while the program is open, or use **Browse…** to pick its `.exe` file. Glitch matches the filename in any folder.

[Find another routing rule](routing.md)
