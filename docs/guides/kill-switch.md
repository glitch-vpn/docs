---
hide:
  - toc
---

# Kill switch: no internet without the VPN

If the VPN disconnects, the kill switch blocks internet access. You can get back online by reconnecting to the VPN or turning off the kill switch.

=== "Android"

    <!-- film kill-switch -->

    ### Open Android’s VPN settings

    In Glitch, open **Settings** › **Connection** and tap **Kill switch**. If Glitch asks for VPN access, approve the request.

    ??? question "What if Kill switch is missing?"
        Under **Connection mode**, select **VPN**, then tap **Kill switch**.

    ??? question "How do I grant VPN access?"
        Tap **Continue** in Glitch. Check that Android’s prompt names Glitch, then approve it.

    ### Keep the VPN on

    Tap the **Settings** gear next to Glitch and turn on **Always-on VPN**. The names may vary slightly on your phone.

    ### Block connections outside the VPN

    Turn on **Block connections without VPN** and confirm with **Turn on**.

    ??? question "Can apps I excluded still get online?"
        No. Android blocks internet access for [excluded apps](bypass-app.md) even when the VPN is connected.

    ### Check both switches

    Both switches should be on. To allow internet access without the VPN again, turn off **Block connections without VPN** here.

    <!-- /film -->

=== "Windows"

    <!-- film kill-switch-windows -->

    ### Select VPN mode

    You’ll need to [install Glitch](install.md) to turn on the kill switch. The portable ZIP doesn’t offer this option. Open **Settings** › **Connection** and select **VPN**. In either proxy mode, the switch only appears if it’s already on.

    ### Turn on the kill switch

    Switch on **Kill switch** and click **Turn on**. This also enables **Launch at sign-in**.

    ### Confirm the block

    Click **Keep** within 15 seconds to keep the block in place.

    ??? question "What if I change my mind during the countdown?"
        Click **Turn off** or let the countdown finish. Glitch will turn the block off.

    ### Restore internet access without the VPN

    The block stays in place when you disconnect, quit Glitch or restart Windows. To remove it, go back to **Connection** and turn the switch off.

    ??? question "Why am I offline when I sign in?"
        Glitch can start without connecting. Click the *Kill switch is blocking the internet* notification to connect. If you haven’t selected a server, Glitch opens so you can [choose one](change-server.md). To connect automatically at sign-in, go to **Settings** › **General** and turn on **Connect on launch**.

    ??? question "How do I turn it off if Glitch won’t open?"
        In the Windows Start menu, run *Turn off Glitch kill switch*. Approve the administrator prompt to remove the block.

    <!-- /film -->

## What happens to open connections on Windows with Kill switch off? { #open }

When the VPN starts, Glitch tries to close outgoing TCP connections over IPv4 that would use the tunnel. Programs can then reconnect through the VPN. Even a download you’ve set to bypass the VPN may stop once. Local network connections stay open.

Wait for **Connected**, then restart the program so it opens a fresh connection. Glitch tries to block existing UDP and IPv6 TCP connections to the internet for 40 seconds. After that, a program can still bypass the VPN if it keeps using the same UDP socket or if its IPv6 connection was idle for all 40 seconds.

If the VPN goes down, **VPN is off, connecting** means programs can go online directly while Glitch restores the VPN. The message appears on Home and in the system tray. If the window is hidden, Glitch also shows a notification.

??? question "Can Auto check servers while Kill switch blocks internet access on Windows?"
    Yes. The VPN service checks only servers whose settings it recognizes as safe. It uses your device’s DNS to look up their names.

## Download a subscription on Windows { #download }

With **Kill switch** on and the VPN disconnected, click **Update**. If [**Download updates**](downloads.md) is set to **Direct**, Glitch first tries the subscription’s own servers. If none returns the list, Glitch asks **Update "Example VPN" bypassing Kill switch?**

Click **Update** to download once without the VPN. To use the VPN, click **Cancel**, connect and try again. <!-- view kill-switch-windows killSwitch.download -->

- **Update all subscriptions bypassing Kill switch?** Click **Update all** to confirm once for all subscriptions.
- **Add subscription bypassing Kill switch?** Click **Add** to download the new subscription.

The kill switch stays on. Your approval covers one direct download per subscription, including HTTPS redirects and a new HTTPS link from your provider. Each site sees your IP address. With `http://`, others on the network can also read the link.

If you select **Through a server**, Glitch uses that server for manual and scheduled updates to subscriptions and geo files without asking.
