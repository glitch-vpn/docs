---
hide:
  - toc
---

# Update, add or delete a subscription

Glitch updates subscriptions automatically. If you’ve renewed but still see the old expiry date or data allowance, update your subscription manually.

[No servers](#no-servers) · [Data usage and renewal](#traffic) · [Device limit and HWID](#hwid)

=== "Android"

    <!-- film subscriptions -->

    ### Update a subscription

    Tap the server name below the connect button. In the example it says **Auto**. Tap your provider, such as *Example VPN*, then tap the circular **Update** arrow. Look above the server list for the time of the last successful update.

    ??? question "How can I update all my subscriptions at once?"
        Go back to the list of providers and tap the circular arrow next to **Choose a provider**.

    ### Add another subscription

    Copy the new link. On the home screen, tap **+**{ title="Add configuration" }, then **Paste**. Check that the address matches your provider’s link and tap **Add**. When the subscription details appear, check the server count and tap **Done**.

    ### Delete a subscription

    Tap the server name below the connect button (**Auto** in the example). Tap **⋮**{ title="More options" } next to the subscription and choose **Delete**. Check the provider’s name. If you’re using one of its servers, the VPN will disconnect. Tap **Delete** again to confirm.

    ??? question "What gets removed?"
        Glitch removes the subscription, its servers and its routing group from this device.

    <!-- /film -->

=== "Windows"

    <!-- film subscriptions-windows -->

    ### Update a subscription

    On the home screen, click **Change** next to the server name. Click your provider, such as *Example VPN*, then the circular **Update** arrow. Check the time of the last successful update above the server list. Click **×**{ title="Close" } to close the panel.

    ??? question "How can I update all my subscriptions at once?"
        Go back to the list of providers and click the circular arrow next to **Choose a provider**.

    ### Add another subscription

    Copy the new link. On the home screen, click **+**{ title="Add configuration" }, then **Paste**. Check that the address matches your provider’s link and click **Add**. When the subscription details appear, check the server count and click **Done**.

    ### Delete a subscription

    On the home screen, click **Change**. Click **⋮**{ title="More options" } next to the subscription and choose **Delete**. Check the provider’s name. If you’re using one of its servers, the VPN will disconnect. Click **Delete** again to confirm.

    ??? question "What gets removed?"
        Glitch removes the subscription, its servers and its routing group from this device.

    <!-- /film -->

=== "Android TV"

    <!-- film subscriptions-tv -->

    ### Open the subscription details

    On the home screen, press Right to reach your provider’s tile. In the example, it’s *Example VPN*. Hold OK or press Menu on your remote, then select **Details**.

    ### Update the server list

    Select **Update**. Once the download finishes, check the server count and press Back on your remote.

    ### Delete a subscription

    Highlight the provider’s tile, such as *Example VPN*, and hold OK. Select **Delete** and check the provider’s name. This removes the subscription, its servers and its routing group from the TV. If you’re using one of its servers, the VPN will disconnect. Select **Delete** again to confirm.

    <!-- /film -->

    ### Add another subscription on Android TV { #add-another-subscription }

    [Send the subscription from your phone or computer](tv.md) or [enter a link with the remote](tv.md#remote).

??? question "What if I add the same link twice?"
    Glitch updates the existing subscription. If two subscriptions end up with the same link, Glitch combines them when the VPN is off and it can keep your routing settings.

??? question "My provider changed the subscription link. Do I need to add it again?"
    You don’t need to add it again if your provider sends the new link to Glitch and both links start with `https://`. Glitch tries the new link on each update. If [HWID sharing](#hwid) is on, the first request already includes your ID, even if the move fails.

    Glitch switches when the new address returns servers. Until then it can still update the list from the old or backup address. An empty response won’t erase your saved servers while the move is pending.

??? question "My provider changed the servers. Why am I still on the old one?"
    Glitch can keep your existing connection running after the server list changes. [Choose a server](change-server.md) from the updated list. If you’re using **Auto**, disconnect and reconnect so Glitch picks from the new list.

??? question "The provider rejected the update. Where can I read the reply?"
    Look next to the warning above your saved servers. If the provider sent an explanation, you may see just the beginning. On a tablet or on Windows, select the warning with an arrow to expand it. On Windows you can also hover over the reply. On TV, hold OK on the provider’s tile and select **Details**.

    Glitch keeps your saved servers. Once the provider resolves the problem, select **Update**.

## Subscription is too large { #size }

Ask your provider for a list of at most 20,000 servers that fits in 8 MiB. Glitch keeps your saved servers and waits at least a day before trying again automatically. Once the list is smaller, select **Update** or, while adding the subscription, **Try again**.

If only the routing profile is too large, Glitch keeps the previous rules and can still update the servers. A profile can have up to 50,000 rules. A profile downloaded separately must also fit in 8 MiB.

## What to do if the subscription has no servers { #no-servers }

### On a phone or computer

Open your provider’s server list. Look for a message where the servers would normally appear. If none of your subscriptions have servers and you haven’t added your own, the home screen shows the last subscription you added.

If you see a time for the next attempt, Glitch will check again automatically. Select **Update** to check now. If you see **Device limit reached**, [make room for this device](#hwid).

If you see **Paste link**, ask your provider for a fresh link. Copy it and select **Paste link**. Glitch may replace the address and request the list straight away. If a confirmation opens, check the address against the new link and select **Add**.

### On Android TV

If the list didn’t load while you were adding the subscription, select **Try again**. If **Later** appears, Glitch has already saved your subscription. Select it to continue without waiting for the servers.

On the setup screen or home screen, find your subscription, highlight **Update** and press OK. If the subscription details appear, check the server count and select **Done**.

??? question "How do I replace the link on my TV?"
    Get a new link from your provider first. If Glitch is loading servers, wait for **Delete** to appear. Highlight **Update** and press Left on your remote. Select **Delete**, check the subscription name and select **Delete** again. [Add the new link](tv.md).

??? question "Why are some servers missing after an update?"
    If Glitch couldn’t read part of the list, the update message tells you how many entries it skipped. Send your provider the name of the missing server and the message you saw.

??? question "What if Kill switch blocks the download on Windows?"
    With **Direct** selected and the VPN disconnected, click **Update**. Glitch tries the subscription’s own servers first. If none returns the list, Glitch asks whether to [download once without the VPN](kill-switch.md#download). **Update all** asks once for all subscriptions. **Add** asks before downloading a new subscription.

## Check data usage and renew your subscription { #traffic }

Open your provider’s server list. On a TV, highlight the provider’s tile. Look above the list for your data usage and expiry date, if your provider supplies them. If your provider gives a reset date, you’ll see it above the list on phones and computers once you’ve used up your allowance.

If you see **Renew** in place of the servers, select it to open your provider’s website. On a phone or computer, you can also open **⋮** next to the subscription. Look for **Account** to renew or **Support** to contact your provider. The options depend on the links your provider supplies.

## Device limit and HWID { #hwid }

If you see **Device limit reached**, select **Account** and remove a device you no longer use. If you see **Support** instead, ask your provider to remove it. On a TV, or if neither option appears, open your provider’s website on your phone. Then update the subscription on the device that showed the message.

Glitch creates a random ID (HWID) the first time it needs one and saves it with the app’s data. Reinstalling Glitch or changing the ID can count as adding another device.

By default, Glitch sends the same ID to all your subscription providers. Backup addresses and redirect targets also receive it. Glitch sends it on the first request to a proposed subscription address, even on another site.

### Find your HWID

- On a phone or computer, open **Settings** and turn on **Advanced settings**. On Windows, the switch is under **General**. Open **Connection** and look below **Share HWID with providers**. Use the copy icon next to the ID to copy it.
- On TV, open **Settings** › **Connection**. Read the ID beside **Change HWID**.

??? question "How do I change my HWID?"
    On a phone or computer, select the circular arrow labelled **Change HWID** next to the ID. On a TV, select the **Change HWID** row. Confirm with **Change**. The new ID applies to all subscriptions.

??? question "Can I stop sharing my HWID?"
    Yes. Turn off **Share HWID with providers** and confirm. Glitch will leave the ID out the next time it updates your subscriptions. If your provider requires an ID, turn sharing back on and update the subscription to get your servers.

## Choose how often Glitch updates subscriptions

Open **⋮** next to your subscription or hold OK on your provider’s tile on TV. Select **Details** and look for **Interval**. Choose how often you want Glitch to check for a new server list.

With **Auto** selected, Glitch uses your provider’s interval. If the provider hasn’t set one, Glitch checks every 12 hours. [Subscriptions with no servers](#no-servers) follow a separate schedule.

### How do I update all my subscriptions at once?

- If you have a large connect button, open the provider list and select the circular arrow next to **Choose a provider**. <!-- view subscriptions sub.all -->
- In **List** view, tap the provider name above the list on your phone. On Windows, look for your providers on the left. Choose **Auto**, then select the circular arrow on the right. <!-- view subscriptions all.list,subscriptions-windows all.list -->
- In **Table** view, click the circular arrow next to the search box. <!-- view subscriptions-windows all.table -->
- On a tablet in a wide window, tap the **Auto** tile, then **Update all**. <!-- view subscriptions all.tablet -->
- On a TV, highlight the **Auto** tile. Press Down, then Right to reach the circular arrow next to the **Auto** row. Press OK. If there’s no **Auto** tile, [update the subscription individually](#no-servers). <!-- view subscriptions-tv all.tv -->

If one update fails, open that subscription and select **Update** or [change how Glitch downloads updates](downloads.md).

??? question "Which downloads can wait for Wi-Fi?"
    On Android, open **Settings** › **Connection** and turn on **Background downloads on Wi-Fi only**. Glitch will postpone automatic geo file downloads on networks Android marks as metered. Subscription updates and downloads you start yourself can still use mobile data.
