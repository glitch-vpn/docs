---
hide:
  - toc
---

# Share the VPN over Wi-Fi from Windows

If your TV or console can’t run Glitch, connect it to your computer’s Wi-Fi hotspot. The computer needs internet access and a Wi-Fi adapter that can host a hotspot.

=== "Windows"

    <!-- film hotspot-windows 0 1 4 6 10 -->

    ### Connect the computer

    On **Home**, click **CONNECT**. Wait for **DISCONNECT** to appear. Keep the computer awake and Glitch running.

    ??? question "Using a proxy?"
        In **Settings** › **Connection**, choose **VPN** under **Connection mode**. If the proxy is running, Glitch switches to the VPN automatically. Otherwise, connect on **Home**.

    ### Turn on the hotspot

    Open **Settings** › **Connection** and turn on **Wi-Fi hotspot**.

    ??? question "Can’t turn it on?"
        Check the reason below the switch. Make sure the computer is online and Wi-Fi is on. If the adapter can’t host a hotspot, you’ll need a different adapter.

    ### Find the Wi-Fi password

    Click **Wi-Fi hotspot** in the sidebar. Wait for **Running**, then click **Share Wi-Fi** to see the network name and password.

    ??? question "What if the VPN disconnects?"
        Leave **Block connections without VPN** on. Devices stay on Wi-Fi but lose internet access until the VPN returns. With this switch off, they can go online without the VPN. The [kill switch](kill-switch.md) keeps it on.

    ### Join from the TV or console

    Open Wi-Fi settings on the other device. Choose the network shown in Glitch, enter its password and connect. On a phone you can scan the QR code instead.

    ??? question "Network missing?"
        On the computer, close **Share Wi-Fi** and click the row with the network name. If available, choose **2.4 GHz** under **Band**, then **Save**. This restarts the hotspot. Look for the network again.

    ### Check the connection

    Close **Share Wi-Fi**. Look for your device under **Devices** and check that the hotspot still says **Running**. Open a site or a streaming app on the device.

    <!-- /film -->

??? question "Wi-Fi connected but no internet?"
    **Running without internet** means Glitch is blocking traffic while the VPN is down. **Running without VPN** means devices are going online directly. In either case, [connect the VPN](connect.md) on the computer. If startup failed, fix the problem shown on the hotspot screen and click **Retry**.

??? question "How do I stop sharing?"
    Turn off **Wi-Fi hotspot** in **Settings** › **Connection**. If you just quit Glitch, the hotspot starts again next time you open it. To stop one device from using the connection, click **Block** beside it. It may still appear on Wi-Fi.

??? question "Can I use the TV without keeping the computer on?"
    If the TV runs Glitch, [send it the subscription](tv.md) and connect on the TV itself.
