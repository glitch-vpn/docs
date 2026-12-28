---
hide:
  - toc
---

# Share the VPN over Wi-Fi from Windows

If your TV or console can’t run Glitch, connect it to your computer’s Wi-Fi hotspot. The computer needs internet access and a Wi-Fi adapter that supports hotspot mode.

=== "Windows"

    <!-- film hotspot-windows -->

    ### Connect to the VPN on your computer

    On **Home**, click **CONNECT**. Wait for **DISCONNECT** to appear. Keep the computer awake and Glitch running.

    ??? question "How do I switch from proxy to VPN?"
        In **Settings** › **Connection**, choose **VPN** under **Connection mode**. If the proxy is running, Glitch switches to the VPN automatically. Otherwise, connect on **Home**.

    ### Turn on the hotspot

    Open **Settings** › **Connection** and turn on **Wi-Fi hotspot**.

    ??? question "Why can’t I turn on the hotspot?"
        Look below the switch for the reason. Make sure Wi-Fi is on and the computer is online. If your adapter doesn’t support hotspot mode, you’ll need a different one.

    ### Find the Wi-Fi password

    Hover over the new icon in the sidebar. When you see **Wi-Fi hotspot**, click the icon. Wait for **Running**, then click **Share Wi-Fi** to see the network name and password.

    ??? question "What if the VPN disconnects?"
        With **Block connections without VPN** on, your devices stay on Wi-Fi but lose internet access until the VPN reconnects. If you turn it off, they can go online directly. While the [kill switch](kill-switch.md) is on, you can’t turn off this setting.

    ### Join from the TV or console

    Open Wi-Fi settings on the other device. Choose the network shown in Glitch, enter its password and connect. On a phone you can scan the QR code instead.

    ??? question "What if the network doesn’t appear on my TV?"
        On the computer, close **Share Wi-Fi** and click the network name. Under **Band**, choose **2.4 GHz** if it’s listed, then click **Save**. Once the hotspot restarts, check the list of networks on the TV again.

    ### Check the connection

    Close **Share Wi-Fi**. Look for your device under **Devices** and check that the hotspot still says **Running**. Open a site or a streaming app on the device.

    <!-- /film -->

??? question "How can I tell if the hotspot is using the VPN?"
    Check the hotspot status on your computer. **Running** means the VPN is connected. **Running without internet** means Glitch is blocking traffic while the VPN is down. **Running without VPN** means your devices are going online directly. In either of the last two cases, [connect the VPN](connect.md) on your computer. <!-- view hotspot-windows hotspot.blocked,hotspot-windows hotspot.direct -->

??? question "What if the hotspot won’t start?"
    Look for the reason on the hotspot screen. For example, if Wi-Fi is off, turn it on and click **Retry**.

??? question "How do I stop sharing?"
    Turn off **Wi-Fi hotspot** in **Settings** › **Connection**. If you just quit Glitch, the hotspot starts again next time you open it. To stop one device from using the connection, click **Block** beside it. It may stay connected to Wi-Fi, but it can’t get online through the hotspot.

??? question "Can I turn off my computer and still use the VPN on my TV?"
    No. The computer needs to stay on while you’re using its hotspot. If the TV runs Glitch, you can [send it your subscription](tv.md) and connect on the TV itself.
