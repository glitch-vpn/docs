---
hide:
  - toc
---

# Exclude an app from the VPN

Use one browser for local sites and keep your other apps on the VPN. If only one site needs this, [exclude its domain](bypass.md).

=== "Android"

    <!-- film bypass-app 0 3 5 7 -->

    ### Routing

    Open **Settings** › **Routing**. With **All through VPN** selected, choose **Add rule**.

    ### Choose the app

    Choose **App**. Tick *Chrome* to let that browser open sites directly. Keep **Bypass VPN** selected.

    ### Save the exception

    Select **Add 1**. The number follows your selection. If connected, select **Reconnect**.

    ### Check the list

    Find *Chrome* in **Bypass VPN**. Open a new tab in that browser.

    <!-- /film -->

=== "Windows"

    <!-- film bypass-app-windows 0 3 5 7 -->

    ### Routing

    Open **Settings** › **Routing**. With **All through VPN** selected, choose **Add rule**.

    ### Choose the app

    Choose **App**. Tick *Microsoft Edge* to let that browser open sites directly. Keep **Bypass VPN** selected.

    ### Save the exception

    Select **Add 1**. The number follows your selection. If connected, select **Reconnect**.

    ### Check the list

    Find *Microsoft Edge* in **Bypass VPN**. Open a new tab in that browser.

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

??? question "Why did the excluded app go offline on Android?"
    Android’s **Block connections without VPN** also blocks excluded apps. Check the [kill switch settings](kill-switch.md).

??? question "Can’t find a Windows program?"
    Choose **Running** while the program is open, or use **Browse…** to pick its `.exe` file. Glitch matches the filename in any folder.

[Find another routing rule](routing.md)
