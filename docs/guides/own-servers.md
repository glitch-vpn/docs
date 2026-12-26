---
hide:
  - toc
---

# Add and edit your own servers

A server link such as `vless://…` sets up one connection. For a provider’s list that updates automatically, [add a subscription](connect.md).

=== "Android"

    <!-- film own-servers 0 4 9 13 -->

    ### Add the links

    Copy one server link or a list with one link per line. On Home choose **+**{ title="Add configuration" } › **Paste**. Check the text and choose **Add**.

    ??? question "Fewer servers than lines?"
        Check the counts after adding. Glitch skips duplicates and reports entries it couldn’t read or save. Copy just the missing links in full and add them again.

    ### Find the server

    Tap the server below the connection button (here **Auto**), then **My own servers**. Hold a server (here *North*) and choose **Rename**. Enter a name (here *Office*) and confirm on the keyboard.

    ### Replace a config

    Hold that server (*Office*) and choose **Edit config**. Copy one complete config, tap **Paste** to replace the contents, then **Save**. If you’re connected to that server, Glitch reconnects automatically.

    ### Remove one server

    Saving returns you to Home. Tap the server (**Auto**) › **My own servers** again. Hold the unwanted server (here *South*), choose **Delete**, check the name and confirm with **Delete**.

    <!-- /film -->

=== "Windows"

    <!-- film own-servers-windows 0 4 9 13 -->

    ### Add the links

    Copy one server link or a list with one link per line. On Home choose **+**{ title="Add configuration" } › **Paste**. Check the text and choose **Add**.

    ??? question "Fewer servers than lines?"
        Check the counts after adding. Glitch skips duplicates and reports entries it couldn’t read or save. Copy just the missing links in full and add them again.

    ### Find the server

    Click **Change** beside the server, then **My own servers**. Right-click a server (here *North*) and choose **Rename**. Enter a name (here *Office*) and press Enter.

    ### Replace a config

    Open the menu on that server (*Office*) and choose **Edit config**. Copy one complete config, click **Paste** to replace the contents, then **Save**. If you’re connected to that server, Glitch reconnects automatically.

    ### Remove one server

    Saving returns you to Home. Click **Change** › **My own servers** again. Right-click the unwanted server (here *South*), choose **Delete**, check the name and confirm with **Delete**.

    <!-- /film -->

=== "Android TV"

    <!-- film own-servers-tv 0 4 8 11 20 -->

    ### Add a list

    On Home select the last tile, **+**{ title="Add configuration" }, or **Add configuration** if you have no subscriptions or servers. Choose **Import from file**. Open a text file with one server link per line (here `servers.txt`). Check it and choose **Add**.

    ??? question "Just one link or no file picker?"
        Choose **Type a link**, enter the link, then choose **Save** and **Add**. On first launch choose **Other ways** under the QR code first.

    ### Rename a server

    Move to **My own servers** and press Down. Hold OK on a server (here *North*) and choose **Rename**. Enter a name, press Back to close the keyboard and choose **Save**.

    ### Start an edit

    Hold OK on that server (here *Office*) and choose **Edit config**. Leave the address and code on the TV.

    ### Send the replacement

    On a phone on the same network, tap the server on Home (here **Auto**) › **My own servers**. Hold the replacement server (here *West*) and tap **Send to TV**. Enter the **Address** including the port and the **Code**, then tap **Connect** and **Send**. Check the replacement on the TV and choose **Save**.

    ### Delete a server

    Hold OK on the unwanted row (here *South*), choose **Delete**, check the name and confirm with **Delete**.

    <!-- /film -->

Deleting a server in use disconnects the VPN.

??? question "First time opening Glitch?"
    On Android and Windows choose **Paste link or config**. After adding the servers, finish [Home setup](layouts.md).

??? question "Why is Edit config missing?"
    Your provider manages servers in a subscription. [Update the subscription](subscriptions.md) to get their changes.

??? question "How do I copy just one server?"
    Open the menu of a server in **My own servers** and choose **Share**. If a QR code appears, scan it with your other device. On a phone or computer you can also copy the link or the whole config. It contains access keys. Keep the screen and the copy private.
