---
hide:
  - toc
---

# Kill switch: no internet without the VPN

If the VPN disconnects, the kill switch blocks internet access until the VPN connects again.

=== "Android"

    <!-- film kill-switch 0 3 5 7 -->

    ### Android VPN settings

    [Connect once](connect.md) so Android lists Glitch. In **Settings** open **Connection** and tap **Kill switch**.

    ### Keep the VPN on

    Tap the **Settings** gear beside Glitch. Turn on **Always-on VPN**.

    ### Block other connections

    Turn on **Block connections without VPN** and confirm with **Turn on**.

    ??? question "What about excluded apps?"
        Apps [outside the VPN](bypass.md) lose internet access while the block is on.

    ### Check the switch

    Check both switches. To restore access without the VPN, turn off **Block connections without VPN** on this screen. Names vary by phone.

    <!-- /film -->

=== "Windows"

    <!-- film kill-switch-windows 0 2 4 5 -->

    ### Connection settings

    Use the [installed version](install.md). The portable ZIP has no kill switch. Open **Settings** › **Connection** and select **VPN**. In either proxy mode the switch appears only if it’s already on.

    ### Enable the block

    Switch on **Kill switch** and click **Turn on**.

    ### Confirm in time

    Click **Keep** before the countdown ends. If you lose access, let the countdown finish to undo the change.

    ### Restore access

    The switch stays on after you disconnect, close Glitch or restart Windows. Turn it off in **Connection**.

    ??? question "What if Glitch won’t open?"
        In the Windows Start menu, run *Turn off Glitch kill switch*. Approve the administrator prompt to remove the block.

    <!-- /film -->
