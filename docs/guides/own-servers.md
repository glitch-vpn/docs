---
hide:
  - toc
---

# Add and edit your own servers

Servers you add using individual links such as `vless://…` appear under **My own servers**. For a list that updates automatically, [add a subscription](connect.md).

Once you’ve added a server, you can [connect to it](change-server.md) straight away. The steps for renaming, editing and deleting servers are optional.

=== "Android"

    <!-- film own-servers -->

    ### Add the links

    Copy the server link. If you’re copying several links, put each one on its own line. On the home screen, tap **+**{ title="Add configuration" }, then **Paste**. Make sure all the links are there and tap **Add**.

    ??? question "Why did Glitch add fewer servers than I pasted?"
        Glitch skips duplicates. The message after you add the links tells you how many servers were already in the group and how many entries Glitch couldn’t read or save. If a server is missing, copy its entire link and add it separately.

    ### Rename a server

    Tap the server name below the connect button. In the example it says **Auto**. Open **My own servers**. Touch and hold a server such as *North*, then tap **Rename**. Type a new name, such as *Office*, and confirm it on the keyboard.

    ### Replace a config

    Copy the entire new config for the server. Touch and hold *Office* and tap **Edit config**. Tap **Paste** to replace all the text, then **Save**. The server keeps its name. If you’re connected to it, Glitch reconnects automatically.

    ### Remove one server

    Saving takes you back to the home screen. Tap the server name (**Auto** in the example), then **My own servers**. Touch and hold the server you want to remove, such as *South*. Tap **Delete**, check the name and tap **Delete** again.

    <!-- /film -->

=== "Windows"

    <!-- film own-servers-windows -->

    ### Add the links

    Copy the server link. If you’re copying several links, put each one on its own line. On the home screen, click **+**{ title="Add configuration" }, then **Paste**. Make sure all the links are there and click **Add**.

    ??? question "Why did Glitch add fewer servers than I pasted?"
        Glitch skips duplicates. The message after you add the links tells you how many servers were already in the group and how many entries Glitch couldn’t read or save. If a server is missing, copy its entire link and add it separately.

    ### Rename a server

    Click **Change** next to the server name, then **My own servers**. Right-click a server such as *North* and choose **Rename**. Enter a new name, such as *Office*, and press Enter.

    ### Replace a config

    Copy the entire new config for the server. Right-click *Office* and choose **Edit config**. Click **Paste** to replace all the text, then **Save**. The server keeps its name. If you’re connected to it, Glitch reconnects automatically.

    ### Remove one server

    Saving takes you back to the home screen. Click **Change**, then **My own servers**. Right-click the server you want to remove, such as *South*. Choose **Delete**, check the name and click **Delete** again.

    <!-- /film -->

=== "Android TV"

    <!-- film own-servers-tv -->

    ### Add a list

    If you see a QR code during setup, select **Other ways**. On the home screen, select the **+**{ title="Add configuration" } tile at the end of the row. If there are no tiles, select **Add configuration**. Choose **Import from file**. Open a text file with one server link per line, such as `servers.txt`. Check the list and select **Add**.

    ??? question "What if I don’t see Import from file?"
        Select **Type a link**, enter the entire link and select **Save**, then **Add**.

    ### Rename a server

    Highlight **My own servers** and press Down. Move to a server such as *North*, hold OK on your remote and select **Rename**. Type a new name, such as *Office*. Press Back to close the keyboard and select **Save**.

    ### TV · display the address and code

    First, check that the server with the new config is in **My own servers** on your phone. If it’s missing, add it as shown on the Android tab. On the TV, highlight *Office* and hold OK. Select **Edit config**. Leave the address and code on screen.

    ### Phone · send the new config

    Connect your phone to the same network as the TV. Tap the server name below the connect button (**Auto** in the example), then **My own servers**. Touch and hold the server whose config you want to use, such as *West*. Tap **Send to TV**. Enter the **Address** including the port and the **Code** shown on the TV. Tap **Connect**, then **Send**.

    ### TV · check the address and protocol

    On the TV, check the address and protocol, then select **Save**. The server keeps the name *Office*.

    ### Delete a server

    Highlight the server you want to remove, such as *South*, and hold OK. Select **Delete**, check the name and select **Delete** again.

    <!-- /film -->

Deleting a server you’re using disconnects the VPN. On a phone or computer, you can restore the server by selecting **Undo** before the message disappears.

## WireGuard and AmneziaWG { #wireguard }

On a phone or computer, you can paste the entire config, including `[Interface]` and `[Peer]`, in place of a server link. Keep the private key in the config and don’t share it.

??? question "Why does my AmneziaWG server see a packet to a reserved address?"
    Glitch sends an empty UDP packet first so the server won’t drop your first data packet. This happens once per tunnel when you connect or check ping with AmneziaWG 3 and `S4` above zero. The packet goes to port 9 at `192.0.2.1`, or `2001:db8::1` if the tunnel has no IPv4 address. The server may forward it.

??? question "How do I add a server during setup?"
    On a phone or Windows, select **Paste link or config**. Select **Paste**, check the link and select **Add**. Choose **Next** to [set up your home screen](layouts.md).

??? question "Why is Edit config missing?"
    Your provider manages servers in a subscription. [Update the subscription](subscriptions.md) to get their changes.

??? question "How do I copy just one server?"
    Open **My own servers**. On a phone, touch and hold the server. On Windows, right-click it. On a TV, highlight it and hold OK. Choose **Share**.

    If a QR code appears, scan it with your other device. On a phone or computer you can also copy the link or the whole config. Both contain access keys, so keep the screen and the copy private.
