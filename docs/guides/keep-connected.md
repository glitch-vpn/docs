---
hide:
  - toc
---

# Keep the VPN from turning off

=== "Android"

    <!-- film keep-connected 0 2 4 6 -->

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

    Check **VPN access**. If Android needs permission, open the row and review the request.

    <!-- /film -->

=== "Windows"

    <!-- film keep-connected-windows 0 2 4 -->

    ### General settings

    Open **Settings** and select **General**.

    ### Start and connect

    Turn on **Launch at sign-in**. Just below it, turn on **Connect on launch**.

    ### Next sign-in

    Leave both switches on. At the next sign-in Glitch starts and connects to your selected server.

    <!-- /film -->

=== "Android TV"

    <!-- film keep-connected-tv 0 2 4 -->

    ### Connection settings

    Open **Settings**, choose **Connection** and press Right.

    ### Start and connect

    Press OK on **Start automatically**. This also turns on **Connect on launch**.

    ### VPN permission

    Check **VPN access**. If permission is missing, select the row and confirm the Android request.

    <!-- /film -->

??? question "Another VPN took over?"
    Android allows one active VPN at a time. Disconnect the other app before starting Glitch again.

??? question "How do I close Glitch completely on Windows?"
    **Launch at sign-in** alone starts Glitch in the tray. **Connect on launch** starts the connection. With **Minimize to tray on close** on in **Settings** › **General**, closing the window leaves the VPN running. Right-click the tray icon and choose Quit Glitch to disconnect and exit. [Kill switch](kill-switch.md) can still block traffic after exit.
