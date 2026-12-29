---
hide:
  - toc
---

# Connect to the VPN automatically

=== "Android"

    <!-- film keep-connected -->

    ### Open connection settings

    Open **Settings** and tap **Connection**.

    ??? question "Why does the VPN stop?"
        Android can close Glitch to save battery power. When that happens, the VPN stops too.

    ### Let Glitch run in the background

    Tap **Battery usage**, then **Allow**. If Android opens battery settings instead, remove the restrictions for Glitch there. Back in Glitch, look for **Unrestricted**.

    ??? question "What else should I check on a Xiaomi, Redmi or POCO phone?"
        If you see **Autostart**, open it and allow Glitch to start automatically there too.

    ### Start Glitch when your phone restarts

    Turn on **Start automatically**. This also turns on **Connect on launch**.

    ### Check Android permissions

    Look for **Allowed** next to **VPN access**. If Glitch doesn’t have access, tap the row and approve the VPN request. If **VPN status** says **Off**, tap it and allow notifications. After your next restart, check that Glitch connected to the VPN automatically.

    <!-- /film -->

=== "Windows"

    <!-- film keep-connected-windows -->

    ### Open general settings

    Open **Settings** and select **General**.

    ### Start Glitch and connect at sign-in

    Turn on **Launch at sign-in**. Just below it, turn on **Connect on launch**.

    ### Check the connection next time you sign in

    Glitch starts in the background. Click its icon near the clock and look for **Connected**. If the VPN needs administrator access, click **CONNECT** and approve the Windows prompt.

    <!-- /film -->

=== "Android TV"

    <!-- film keep-connected-tv -->

    ### Open connection settings

    Open **Settings**, highlight **Connection** and press Right on your remote.

    ### Start Glitch when your TV restarts

    Look just below **Connect on launch**. If **Start automatically** is off, highlight it and press OK. Both switches should now be on.

    ### Check VPN access

    Look for **Allowed** under **VPN access**. If Glitch doesn’t have access, highlight the row, press OK and approve the Android request. Next time you restart the TV, check that Glitch connected automatically.

    <!-- /film -->

??? question "Android started the VPN, but sites won’t load with Auto. What should I do?"
    Open Glitch. With **Always-on VPN** and the app closed, **Auto** can’t [look for a working server outside its current list](change-server.md#auto) until you open the app.

??? question "Why did Glitch disconnect when I started another VPN?"
    Android allows only one VPN at a time. Disconnect in the other app, then reconnect in Glitch.

??? question "What happens when I switch from Ethernet to Wi-Fi on Windows?"
    Glitch reconnects to the VPN servers on the other network. If you see “**VPN is off, connecting**”, [wait for the VPN to come back](not-working.md#messages) before you resume browsing.

??? question "How do I close Glitch completely on Windows?"
    If **Minimize to tray on close** is on in **Settings** › **General**, the VPN keeps running when you close the window. To disconnect and exit, right-click the Glitch icon near the clock and choose *Quit Glitch*. The [kill switch](kill-switch.md) can still block internet access after you quit.
