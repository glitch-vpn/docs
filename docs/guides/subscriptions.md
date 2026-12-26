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

    ### Add another subscription on Android TV { #add-another-subscription }

    [Send the subscription from your phone or computer](tv.md) or [enter a link with the remote](tv.md#remote).

??? question "What if I add the same link twice?"
    Glitch updates the existing subscription.

??? question "My provider changed the servers. Why am I still on the old one?"
    Updating the list can leave the current connection running with its previous servers. [Choose a server](change-server.md) from the updated list. To start **Auto** with the new list, disconnect and connect again.

## No servers in the subscription { #no-servers }

On a phone or computer, open the provider’s list on Home to see the reason. If there are no servers at all, Home shows the last subscription you added. If a retry time appears, Glitch will check again automatically. Select **Update** to check now.

If the provider rejected the link, copy the new one and select **Paste link**. If asked, check the address and select **Add**. Glitch replaces the link and updates the subscription.

On TV, choose **Try again** to fetch the list or **Later** to keep the subscription. On the setup screen or Home, select the subscription and press OK on **Update**. If the summary appears, choose **Done**.

To replace a link on TV, wait for the download to finish. Press Left from **Update**, choose **Delete** and confirm with **Delete**. [Add the new link](tv.md).

??? question "Some servers are missing after an update?"
    The update message shows how many entries Glitch couldn’t read. If a server you need is missing, send its name and the reason shown to your provider.

??? question "Download blocked by Kill switch?"
    [Allow one subscription download](kill-switch.md#download) or connect the VPN before updating.

## Traffic, expiry and renewal { #traffic }

Open the server list and select your provider. On TV, move to the provider’s tile. Traffic usage and expiry appear above the servers if the provider supplies them. On phones and computers, the reset date appears only after you reach the limit.

On a phone or computer, open **⋮** beside the provider and choose **Account** to renew or **Support** for help, if available. If **Renew** appears in place of the servers, select it to open the provider’s page.

## Device limit and HWID { #hwid }

If you see **Device limit reached**, open **Account** and remove an old device, or use **Support** to contact your provider. On TV, use the provider’s site on your phone. Then update the subscription. Reinstalling Glitch or changing the HWID can use another slot.

Glitch generates a random ID for this installation. By default it sends the same ID to all your subscription providers.

- On a phone or computer, enable **Advanced settings** in **Settings** (on Windows, under **General**). Open **Connection**. If your provider asks for the ID, select the copy icon beside the value under **Share HWID with providers**.
- On TV, open **Settings** › **Connection**. Read the ID beside **Change HWID**.

To generate a new ID for all subscriptions, select the circular arrow (**Change HWID**) or the **Change HWID** row on TV. Confirm with **Change**.

To stop sending it, turn off **Share HWID with providers** and confirm. If your provider requires an ID, turn sharing on and update the subscription to get servers. Changes take effect on the next subscription update.

## Refresh settings

Open the provider menu › **Details** › **Interval**. Once the subscription has servers, **Auto** uses the provider’s interval or 12 hours if none is given. To refresh every provider at once, choose **Update all** in the provider list. On TV move to **Auto** first. If one fails, open it separately and retry or [change the download path](downloads.md).

??? question "Avoid background downloads on mobile data?"
    On Android open **Settings** › **Connection** and enable **Background downloads on Wi-Fi only**. This defers automatic geo file downloads on metered networks. Subscription refreshes and manual downloads can still use mobile data.

??? question "A new subscription address appeared. What changes?"
    Compare **Current** and **New**. Verify an unfamiliar host with the provider, especially if the offer arrived over HTTP. **Move** switches future updates to the new address. **Keep current address** leaves the old one in use.
