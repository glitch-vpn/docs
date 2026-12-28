---
hide:
  - toc
---

# Send a subscription to Android TV

Connect your TV and your phone or computer to the same network. Open Glitch on both devices. You’ll need a [subscription in Glitch](connect.md) on the device you’re sending from.

If you have a link or file, you can [add it with the remote](#remote). If you can’t install Glitch on your TV or streaming box, you can [share a VPN connection from Windows over Wi-Fi](hotspot.md).

=== "From a phone"

    <!-- film tv -->

    ### TV · display the code

    The *QR code* appears automatically during setup. To open it from the home screen, select the **+** tile at the end of the row or **Add configuration** if there are no tiles. Then select **Receive from phone or computer**.

    ### Phone · scan the TV code

    Point your phone’s camera at the QR code on the TV. Open the link your camera offers and tap **Connect** in Glitch.

    ??? question "How do I send a subscription if my camera can’t read the code?"
        On the Glitch home screen, tap the server name below the connect button. Open **⋮** next to your subscription and tap **Send to TV**. Look below the QR code on the TV. Enter the full address, including the number after the colon, and the six-character code. Tap **Connect**. You’ve already picked the subscription, so tap **Send** and continue on the TV.

    ### Phone · send the subscription

    Tap your subscription, even if it’s the only one listed. In the example, it’s *Example VPN*. Check that the TV name is yours, then tap **Send**.

    ### TV · add the subscription

    Check that the domain on the TV matches the one in your provider’s link. Glitch hides the rest of the link with asterisks. Highlight **Add** and press OK on your remote.

    ### TV · find your servers

    On **Subscription added** or **Subscription details**, check the server count and select **Done**. Look for your provider’s tile on the home screen. If you’re setting up Glitch for the first time, you’ll see **Not connected** below the power icon.

    <!-- /film -->

=== "From a computer"

    <!-- film tv-windows -->

    ### TV · find the address and code

    The *QR code* appears automatically during setup. To open it from the home screen, select the **+** tile at the end of the row or **Add configuration** if there are no tiles. Then select **Receive from phone or computer**. Leave the address and code below the QR code on screen.

    ### Windows · choose a subscription

    On the home screen, click **Change** next to the server name. Click **⋮**{ title="More options" } next to your subscription and choose **Send to TV**.

    ### Windows · enter the address and code

    In **Address**, type the full address from the TV, including the colon and port. In **Code**, enter the six characters. Click **Connect**.

    ??? question "Why is Connect greyed out?"
        Check both fields against the TV screen. The address needs a port number after the colon and the code needs six characters. You can leave out the hyphen.

    ### Windows · send the subscription

    Make sure you see the right TV name and subscription, then click **Send**.

    ??? question "Why don’t I see a list of subscriptions?"
        You already chose the subscription when you opened the provider’s menu.

    ### TV · add the subscription

    Check that the domain on the TV matches the one in your provider’s link. Glitch hides the rest of the link with asterisks. Highlight **Add** and press OK on your remote.

    ### TV · find your servers

    On **Subscription added** or **Subscription details**, check the server count and select **Done**. Look for your provider’s tile on the home screen. If you’re setting up Glitch for the first time, you’ll see **Not connected** below the power icon.

    <!-- /film -->

[Start the VPN on TV](connect.md#tv-vpn) · [Subscription on TV but no servers?](subscriptions.md#no-servers)

??? question "What if the code expires?"
    Select **New code** on the TV. You have two minutes to scan the new QR code or enter the address and code shown below it.

??? question "Why can’t Glitch reach my TV?"
    Check that both devices are on the same network. If one is on guest Wi-Fi, switch it to the main network and connect again.

## Add a link or file with the remote { #remote }

During setup, select **Other ways** below the QR code. On the home screen, select the **+** tile at the end of the row. If there are no tiles, select **Add configuration**.

- For a link, select **Type a link**. Enter the full address with the on-screen keyboard and select **Save**.
- For a file, plug the drive into the TV. Select **Import from file**, open the drive and choose the file. If that option is missing, type the link or send the subscription from another device.

Check the domain or server list on the TV and select **Add**. For a subscription, check the server count and select **Done**. If you added [individual servers](own-servers.md), look for them under **My own servers** on the home screen.
