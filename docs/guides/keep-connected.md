---
hide:
  - toc
---

# Keep the VPN from turning off

=== "Android"

    <!-- film keep-connected 0 2 4 6 pending -->

    ### Background activity

    Open **Settings** and tap **Connection**.

    ??? question "Why does the VPN stop?"
        Android can stop background apps to save battery. That can stop Glitch too.

    ### Battery settings

    Tap **Battery usage**, then **Allow**. Check that the row reads **Unrestricted**.

    ??? question "Xiaomi, Redmi or POCO?"
        If you see **Autostart**, open it and allow Glitch to start automatically there too.

    ### After a restart

    Turn on **Start automatically**. This also turns on **Connect on launch**.

    ### Check access

    Check **VPN access**. If Android needs permission, tap the row and approve the VPN request for Glitch. If **VPN status** shows a warning, tap it and allow notifications.

    <!-- /film -->

=== "Windows"

    <!-- film keep-connected-windows 0 2 4 -->

    ### General settings

    Open **Settings** and select **General**.

    ### Start and connect

    Turn on **Launch at sign-in**. Just below it, turn on **Connect on launch**.

    ### Next sign-in

    Leave both switches on. At the next sign-in Glitch starts and connects to your selected server. If the VPN needs administrator rights, open Glitch from the tray, click **CONNECT** and approve the Windows prompt.

    <!-- /film -->

=== "Android TV"

    <!-- film keep-connected-tv 0 2 4 pending -->

    ### Connection settings

    Open **Settings**, choose **Connection** and press Right.

    ### Start and connect

    Move down to **Start automatically** and press OK once. This also turns on **Connect on launch**.

    ### VPN permission

    Check **VPN access**. If permission is missing, select the row and confirm the Android request.

    <!-- /film -->

??? question "Another VPN took over?"
    Android allows one active VPN at a time. Disconnect the other app before starting Glitch again.

??? question "How do I close Glitch completely on Windows?"
    If **Minimize to tray on close** is enabled in **Settings** › **General**, closing the window leaves the VPN running. Right-click the tray icon and choose Quit Glitch to disconnect and exit. [Kill switch](kill-switch.md) can still block traffic after exit.
