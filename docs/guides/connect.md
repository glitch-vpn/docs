---
hide:
  - toc
---

# Connect with a subscription link

=== "Android"

    <!-- film connect -->

    ### Find your subscription link

    Copy the link your VPN provider sent you. If it’s the only link in the message, you can copy the whole message. Open Glitch and tap **Paste link or config**.

    ??? question "Where do I get a link?"
        Check your messages from your provider or sign in to your account on their website. Look for a link that starts with `https://`. Keep it private — someone else could use it to access your subscription.

    ### Add the subscription

    Tap **Paste**. Check that the address matches your provider’s link, then tap **Add**. Once Glitch has loaded the server list, tap **Done**.

    ??? question "Where can I check my data usage?"
        The subscription card shows your usage, data limit and expiry date if your provider shares those details.

    ### Finish setup

    Tap **Next**. For a large connect button on the home screen, keep **Button** selected and tap **Next**. Leave the settings on **Standard** and tap **Done**.

    ??? question "Can I see my servers on the home screen instead?"
        Yes. [Choose the list layout](layouts.md) during setup or change it later in **Settings**.

    ### Turn on the VPN

    Tap **CONNECT**, then **Continue**. Android will ask for permission to set up a VPN. Check that Glitch is the app asking, then tap **OK** if you agree.

    ??? question "What does this permission do?"
        It lets Glitch set up a VPN connection. Anything you send over the VPN goes through your provider’s server. Only approve the request if you trust both Glitch and your provider.

    ### Decide whether to allow notifications

    To see your VPN status and disconnect from a notification, tap **Continue**, then **Allow**. If you’d prefer to skip notifications, tap **Not now**. You can still turn on the VPN manually.

    ??? question "Why didn’t Glitch ask about notifications?"
        Glitch skips this step if notifications are already allowed or you’re on Android 12 or earlier.

    ### Check your connection

    Once you’re connected, the button says **DISCONNECT** and a timer starts below it. Open the website you want to visit.

    ??? question "What if the site still won’t load?"
        [Switch to another server](change-server.md).

    <!-- /film -->

=== "Windows"

    <!-- film connect-windows -->

    ### Find your subscription link

    Copy the link your VPN provider sent you. If it’s the only link in the message, you can copy the whole message. Open Glitch and click **Paste link or config**.

    ??? question "Where do I get a link?"
        Check your messages from your provider or sign in to your account on their website. Look for a link that starts with `https://`. Keep it private — someone else could use it to access your subscription.

    ### Add the subscription

    Click **Paste**. Check that the address matches your provider’s link, then click **Add**. Once Glitch has loaded the server list, click **Done**.

    ??? question "Where can I check my data usage?"
        The subscription card shows your usage, data limit and expiry date if your provider shares those details.

    ### Finish setup

    Click **Next**. For a large connect button on the home screen, keep **Button** selected and click **Next**. Leave the settings on **Standard** and click **Done**.

    ??? question "Can I see my servers on the home screen instead?"
        Yes. [Choose a list or table](layouts.md) during setup or change it later in **Settings**.

    ### Turn on the VPN

    Click **CONNECT** on the home screen.

    ??? question "Do I need to pick a server first?"
        With **Auto** selected, Glitch picks one for you. If you need a particular country, [choose a server there](change-server.md).

    ### Check your connection

    Once the button says **DISCONNECT**, open the website you want to visit.

    ??? question "What happens to a call or download already in progress?"
        With **Kill switch** off, the call or download may stop while the app reconnects. [Some connections can continue outside the VPN](kill-switch.md#open).

    ??? question "How do I get back to Glitch after closing the window?"
        By default, Glitch stays in the system tray. Click the Glitch icon next to the clock. If it’s hidden, click the up arrow to see the other icons.

    <!-- /film -->

=== "Android TV"

    First, [send your subscription from a phone or computer](tv.md) or [type the link using your remote](tv.md#remote).

    If you can’t install Glitch on your TV or streaming box, you can [share a VPN connection from Windows over Wi-Fi](hotspot.md).

    ## Connect on your TV { #tv-vpn }

    <!-- film connect-tv -->

    ### Start the VPN

    Highlight the power icon on the home screen. When you see **Not connected** underneath, press OK once on your remote.

    ### Allow the connection

    Select **Continue**. When Android asks for permission to set up a VPN, check that the request is from Glitch. Select **OK** if you agree.

    ??? question "What does this permission do?"
        It lets Glitch set up a VPN connection. Anything you send over the VPN goes through your provider’s server. Only approve the request if you trust both Glitch and your provider.

    ### Check your connection

    The ring turns green and you’ll see **Connected** and a timer below the icon. Open the app you want to use. Pressing OK on the power icon again turns the VPN off.

    <!-- /film -->

## Other ways to add a subscription

??? question "My provider sent me a QR code. How do I use it?"
    The first time you open Glitch on your phone, tap **Scan QR code**. If you’ve already set up Glitch, tap the QR icon at the top of the home screen.

    Allow camera access if prompted, then point your camera at the code. Check the subscription address and tap **Add**.

??? question "How do I add a second subscription?"
    Copy the new link. On your phone or computer, go to the Glitch home screen and select **+**{ title="Add configuration" }, then **Paste** and **Add**. [Manage your subscriptions](subscriptions.md)

    If you used the button on your provider’s website to open Glitch, the link is already there. Check the address and select **Add**.

??? question "A link opened Glitch. What should I check?"
    If you didn’t mean to add anything, close the window. Otherwise, check that the address matches the one your provider gave you before you select **Add**. For a single server, check the protocol too.

    If you see an unexpected warning about a local address or an unencrypted HTTP link, ask your provider for an HTTPS subscription link.

??? question "Can I use a link for just one server?"
    Yes. [Add it to My own servers](own-servers.md). For a list of links and files Glitch can read, open **Supported formats** when adding a configuration. Providers can also check the [subscription format reference](../providers/subscription.md).

## Trouble connecting?

??? question "Why is Glitch checking servers when I press Connect?"
    [Auto](change-server.md#auto) can check which servers respond before connecting. Wait for the connection or choose a single server to skip this check.

??? question "Why won’t Glitch accept my link?"
    - **Only one link is allowed** — copy just the subscription link from the message.
    - **No link or config found** — check that you copied the entire link.
    - *Happ links are not supported* or *INCY links are not supported* — ask your provider for a regular subscription link.

??? question "I added my subscription. Why aren’t there any servers?"
    On your phone or computer, look for the message below the link.

    | Message | What to do |
    |---|---|
    | **No internet** | Check that you’re online, then select **Try again**. |
    | **Address unreachable** | Check the address against your provider’s link and select **Try again**. |
    | **Subscription is too large** | Ask your provider for a [smaller list](subscriptions.md#size), then select **Try again**. |
    | Server unavailable (503) or Too many requests (429) | Select **Try again**. If the error persists, select **Later**. Glitch will request the list again automatically. |
    | Not found (404), Rejected by the provider (403) or **No subscription at this link** | Get a fresh link from your provider. Copy it, select **Paste link**, check the address and select **Add**. |
    | **Device limit reached** | Select **Account** to [remove an old device](subscriptions.md#hwid). If you see **Support** instead, ask your provider to remove it for you. |
    | **Subscription expired**, **Traffic used up** or **Payment required** | Select **Renew** to visit your provider’s website. |
    | **Unsupported server format** or **No servers** | Select **Support** to ask which link to use with Glitch. If you see **Account** instead, look for the link on your account page. |
    | **Add subscription bypassing Kill switch?** | On Windows, select **Add** to [download once without the VPN](kill-switch.md#download) or **Cancel** to connect first. |
    | **Download blocked by Kill switch** | Glitch hasn’t saved the link yet. Connect to the VPN and try again. |

    If Glitch can’t open your provider’s page, the button changes. Select it again to open another page. If it says **Try again**, Glitch will request the server list instead.

    If **Later** appears, Glitch has already saved your subscription. Select it to continue without waiting for the servers. If you’re setting up Glitch for the first time, select **Next** to finish setup.

    [What to do if the server list is empty on the home screen or TV](subscriptions.md#no-servers)

??? question "Why does Android keep using another VPN?"
    If Glitch says **Always-on VPN: another app**, tap **VPN settings**. Open the other app’s VPN settings and turn off **Always-on VPN** for that app.

[The VPN won’t connect or websites won’t load](not-working.md)

## After your first connection

??? question "Can I connect without opening Glitch?"
    On Android, edit the Quick Settings panel and add the Glitch tile. Tap it once to connect and again to disconnect.

    You can also touch and hold the Glitch icon, then tap **Connect**. If the tile and shortcut disappeared when you changed the app icon, [restore the Glitch icon](disguise.md).

    On Windows, right-click the Glitch icon next to the clock and choose **Connect**.

??? question "Why do I see fewer options than the guide shows?"
    Open **Settings** and turn on **Advanced settings**. On Windows, the switch is under **General**. This gives you access to rule groups, more DNS options and a choice of engines. If you turn the switch off, Glitch remembers your choices.

    You can change the [home screen layout](layouts.md) separately.

[Install or update Glitch](install.md)
