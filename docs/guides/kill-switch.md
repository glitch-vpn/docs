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

## Download a subscription on Windows { #download }

If you see **Download blocked by Kill switch** and already have a saved server, connect to it in VPN mode and retry the download.

If you need this subscription to connect, you can let Glitch download it once without the VPN. The site will see your IP address. If the link starts with `http://`, others on the network can also read the link.

Check that the domain above the button matches the domain in your provider’s link. If you trust the site, click **Allow**. If the site redirects you to a different domain, port or protocol, Glitch will ask again. Check the new address before allowing it. <!-- view kill-switch-windows killSwitch.download -->

If your provider sends a new subscription link and the old link returns no servers, Glitch asks you to allow the new download separately, even on the same domain.

Glitch downloads the subscription directly, regardless of your [download settings](downloads.md). The kill switch stays on. Update subscriptions one at a time. Glitch won’t offer **Allow** when you update several at once.

If you see **Kill switch** instead of **Allow**, you’ll need to turn off the block to download without a VPN. While it’s off, all apps can connect directly to the internet. Click **Kill switch**, turn it off under **Connection** and retry the download. Turn the kill switch back on as soon as the download finishes.
