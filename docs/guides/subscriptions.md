---
hide:
  - toc
---

# Update, add or delete a subscription

=== "Android"

    <!-- film subscriptions 0 3 7 -->

    ### Update a subscription

    Select the server on Home, then your provider (here **Auto** and *Example VPN*). Select the **Update** arrow.

    ??? question "When do I need this?"
        Glitch normally updates automatically. Update by hand after renewing if you still see the old limits. The arrow beside **Choose a provider** updates all subscriptions.

    ### Add another provider

    Copy the new link. On Home select **+**{ title="Add configuration" }, **Paste**, then **Add**. Check the provider and select **Done**.

    ### Delete a subscription

    Select the server on Home (here **Auto**), then **⋮**{ title="More options" } beside the subscription. Choose **Delete**, check the name and confirm with **Delete**. If you’re connected through this provider, Glitch disconnects.

    ??? question "What gets removed?"
        The subscription, its servers and its routing group disappear from this device.

    <!-- /film -->

=== "Windows"

    <!-- film subscriptions-windows 0 4 8 -->

    ### Update a subscription

    On Home select **Change** beside the server, then your provider, here *Example VPN*. Select the **Update** arrow, then **×**{ title="Close" }.

    ??? question "When do I need this?"
        Glitch normally updates automatically. Update by hand after renewing if you still see the old limits. The arrow beside **Choose a provider** updates all subscriptions.

    ### Add another provider

    Copy the new link. On Home select **+**{ title="Add configuration" }, **Paste**, then **Add**. Check the provider and select **Done**.

    ### Delete a subscription

    Select **Change** on Home, then **⋮**{ title="More options" } beside the subscription. Choose **Delete**, check the name and confirm with **Delete**. If you’re connected through this provider, Glitch disconnects.

    ??? question "What gets removed?"
        The subscription, its servers and its routing group disappear from this device.

    <!-- /film -->

=== "Android TV"

    <!-- film subscriptions-tv 0 2 4 -->

    ### Subscription details

    On Home, move right to your provider’s tile, here *Example VPN*. Hold OK or press Menu, then choose **Details**.

    ### Update

    Press **Update**. Check the server count, then press Back.

    ### Delete

    Hold OK on the tile (here *Example VPN*), choose **Delete** and check the provider name. Confirm with **Delete**. If you’re connected through this provider, Glitch disconnects.

    <!-- /film -->

    ### Add another subscription

    On Home select the **+** tile at the end of the row. If there are no servers, choose **Add configuration**. Then select **Receive from phone or computer**. Connect the TV and the phone with the new subscription to the same Wi-Fi network.

    Scan the TV code with the phone camera. Open the link, tap **Connect** in Glitch, select the new subscription and tap **Send**.

    On the TV check the provider, choose **Add**, then **Done**. Look for the new provider on Home.

    ??? question "Only have a link?"
        On Home select the **+** tile, then **Type a link**. Enter the full subscription link, choose **Save**, then **Add** and **Done**.

??? question "What if I add the same link twice?"
    Glitch updates the existing subscription. [What if no servers appear?](connect.md)

??? question "Too many devices?"
    Your provider may count a new installation separately. Ask them to remove old installations.

## Traffic, expiry and renewal

On Home, select the provider to see traffic usage, the reset date and the expiry date, if supplied. If **Renew** appears, select it to open the provider’s page.

On Android and Windows open **⋮** beside the provider. Use **Account** to renew or **Support** to ask about a limit if these links are available. On TV open **Details** to check the subscription.

??? question "Should I share HWID?"
    Some providers count devices by this random installation ID. Sharing is on by default. All your subscriptions receive the same ID while it’s on. A reinstall can take another slot. To check the choice, enable **Advanced settings** on a phone or computer, then open **Connection** › **Share HWID with providers**. On TV go straight to **Connection**. If sharing is off and your provider requires it, decide whether to share the ID. If you agree, turn sharing back on and update the subscription.

## Refresh settings

Open the provider menu › **Details** › **Interval**. Once the subscription has servers, **Auto** uses the provider’s interval or 12 hours if none is given. To refresh every provider now, choose **Update all** in the provider list. On TV move to **Auto** first. If one fails, open it separately and retry or [change the download path](downloads.md).

??? question "Avoid background downloads on mobile data?"
    On Android open **Settings** › **Connection** and enable **Background downloads on Wi-Fi only**. This defers automatic geo file downloads on metered networks. Subscription refreshes and manual downloads can still use mobile data.

??? question "A new subscription address appeared. What changes?"
    Compare **Current** and **New**. Verify an unfamiliar host with the provider, especially if the offer arrived over HTTP. **Move** switches future updates to the new address. **Keep current address** leaves the old one in use.
