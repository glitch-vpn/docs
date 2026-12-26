---
hide:
  - toc
---

# Add a subscription and connect

=== "Android"

    <!-- film connect 0 2 5 8 11 13 -->

    ### Subscription link

    Copy the subscription link or, if there’s only one link, the entire message. In Glitch choose **Paste link or config**.

    ??? question "Where is the link?"
        Look for an address starting with `https://` in your provider’s message or dashboard. Keep it private. Anyone with the link may be able to use your subscription.

    ### Load servers

    Choose **Paste**, check the address and select **Add**. Once the servers appear, select **Done**.

    ??? question "What does Glitch download?"
        Your provider’s server list. The subscription card also shows any expiry date and traffic limit the provider supplies.

    ### Home and settings

    Choose **Next**. Leave **Button** selected and choose **Next**. Keep **Standard** and choose **Done**.

    [Compare Button and List](layouts.md)

    ??? question "Can I change these later?"
        Yes. You can change the Home layout and turn on advanced settings in **Settings**.

    ### VPN permission

    Tap **CONNECT**, then **Continue**. Check that the Android request names Glitch. Tap **OK** if you agree.

    ??? question "What am I allowing?"
        Android lets Glitch create a VPN connection. Traffic routed through the VPN goes through your provider’s server. Only approve if you trust both Glitch and the provider. Without permission the VPN stays off.

    ### Notifications

    Tap **Continue** and **Allow** to see the VPN status in notifications. You can also tap **Not now**. The VPN still works.

    ??? question "What can I do there?"
        You can disconnect without opening Glitch.

    ### Check the connection

    Look for **DISCONNECT** and a running timer. Open the site you need.

    ??? question "Site still unavailable?"
        Select [another server](change-server.md).

    <!-- /film -->

=== "Windows"

    <!-- film connect-windows 0 2 5 8 9 -->

    ### Subscription link

    Copy the subscription link or, if there’s only one link, the entire message. In Glitch choose **Paste link or config**.

    ??? question "Where is the link?"
        Look for an address starting with `https://` in your provider’s message or dashboard. Keep it private. Anyone with the link may be able to use your subscription.

    ### Load servers

    Choose **Paste**, check the address and select **Add**. Once the servers appear, select **Done**.

    ??? question "What does Glitch download?"
        Your provider’s server list. The subscription card also shows any expiry date and traffic limit the provider supplies.

    ### Home and settings

    Choose **Next**. Leave **Button** selected and choose **Next**. Keep **Standard** and choose **Done**.

    [Compare Button, List and Table](layouts.md)

    ??? question "Can I change these later?"
        Yes. You can change the Home layout and turn on advanced settings in **Settings**.

    ### Connect

    On Home, click **CONNECT**.

    ??? question "Which server will it use?"
        **Auto** picks a server. You can also [choose one yourself](change-server.md).

    ### Check the connection

    The button reads **DISCONNECT**. Open the site you need.

    ??? question "Where does Glitch go when I close the window?"
        Look in the system tray next to the clock.

    <!-- /film -->

=== "Android TV"

    Can’t install Glitch on your TV or console? [Share the VPN over Wi-Fi from Windows](hotspot.md).

    [Send your subscription from a phone or computer](tv.md) or [enter the link on TV](tv.md#remote).

    ## Connect on the TV { #tv-vpn }

    <!-- film connect-tv 0 1 3 -->

    ### Start the VPN

    With the power icon focused and **Not connected** below it, press OK once.

    ### Allow the connection

    Choose **Continue**. Check that the Android VPN request names Glitch. Select **OK** if you agree.

    ??? question "What am I allowing?"
        Glitch can create a VPN connection on the TV. Traffic routed through it goes to your provider’s server. Only approve if you trust both Glitch and your provider.

    ### Check the connection

    Wait for the ring to turn green and for **Connected** and a timer to appear below the icon. Pressing OK again disconnects the VPN. Open the TV app you want to use.

    <!-- /film -->

[Install Glitch](install.md)

??? question "Adding another subscription on Android or Windows?"
    [Add another provider](subscriptions.md). If a button on your provider’s site opens Glitch, check the address and select **Add**.

??? question "Have a QR code from your provider?"
    On the phone’s first screen tap **Scan QR code**, allow camera access and point the camera at the code.

??? question "Glitch can’t read the link?"
    - **Only one link is allowed** — paste just the subscription link.
    - **No link or config found** — copy the full link.
    - For an encrypted Happ or INCY link, use the provider’s plain subscription link.

??? question "No servers after Add?"
    | Message | On a phone or computer |
    |---|---|
    | **No internet** | Check the connection, then select **Try again** |
    | **Address unreachable** | Check the address and select **Try again** |
    | Server unavailable (503) or Too many requests (429) | Wait for the next attempt or select **Try again** |
    | Not found (404) or Rejected by the provider (403) | Copy the new link, select **Paste link**, check the address and select **Add** |
    | **Device limit reached** | Open **Account** or **Support** to [free a device slot](subscriptions.md#hwid) |
    | **Subscription expired** or **Traffic used up** | Select **Renew** to open the provider’s page |
    | **Unsupported server format** or **No servers** | Open **Support** or **Account** |
    | **Download blocked by Kill switch** | The link hasn’t been saved. [Allow one download on Windows](kill-switch.md#download) |

    If there’s no link or the provider’s page won’t open, use the other button offered or select **Try again**.

    If **Later** appears, select it to keep the subscription. On first launch, choose **Next** to finish setup. [No servers on Home or TV?](subscriptions.md#no-servers)

??? question "Another VPN is always on?"
    On an Android phone or tablet, tap **VPN settings** in the Glitch message and turn off **Always-on VPN** for the other app.

[Connected, but sites won’t open](not-working.md)

## Other ways to connect

??? question "How do I check an import before adding it?"
    Before choosing **Add**, check the address and, for a server, the protocol. Close any import you didn’t request. If you didn’t expect an unencrypted HTTP link or a local address, get an HTTPS link from your provider.

??? question "Which formats work?"
    Open **Supported formats** when adding a config. See [subscription formats](../providers/subscription.md) for the full list. For one link, use [My own servers](own-servers.md).

??? question "A guide shows more settings than I see. Why?"
    **Advanced settings** in **Settings** (on Windows, **General**) shows rule groups, more DNS options and engine controls. Turning it off hides those controls and keeps their values. [Home style](layouts.md) is independent.

??? question "Can I connect from Android Quick Settings?"
    Choose a server and grant VPN permission in Glitch first. Edit Quick Settings, add the Glitch tile, then tap it to connect or disconnect. You can also hold the launcher icon and select the connection shortcut. If neither appears, [restore the Glitch icon](disguise.md).
