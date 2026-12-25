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
        Yes. Home will have a large connection button. Standard mode hides advanced settings. Both choices are in **Settings**.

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
        Try [another server](change-server.md).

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
        Yes. Home will have a large connection button. Standard mode hides advanced settings. Both choices are in **Settings**.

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

    === "From a phone"

        <!-- film tv 0 1 3 5 6 -->

        ### TV · open Glitch

        On first launch, the TV shows a QR code automatically. Leave it on screen. Use the phone that has your subscription in Glitch and join the same Wi-Fi network as the TV.

        ??? question "Only have a subscription link or file?"
            Select **Other ways** on the TV.

            - For a link, choose **Type a link**, enter the full subscription link and choose **Save**.
            - For a file, choose **Import from file** if available and open the file.

            Check the provider, choose **Add**, then **Done**. Continue with [Connect on the TV](#tv-vpn).

        ??? question "No QR code?"
            On Home select the **+** tile at the end of the row. If there are no servers, choose **Add configuration**. Then select **Receive from phone or computer**. If the code has expired, choose **New code**.

        ### Phone · scan the TV code

        Point the phone camera at the TV code. Open the link and tap **Connect** in Glitch.

        ??? question "Camera won’t scan the code?"
            On the phone, tap the server on Home. Open **⋮** next to your subscription and choose **Send to TV**. Enter the full address, including the port, and the code from the TV. Tap **Connect**, then **Send**. The subscription is already selected.

        ### Phone · send the subscription

        Select the subscription (here *Example VPN*), even if there is only one. Then tap **Send**.

        ### TV · add the subscription

        Check the provider on the TV. Select **Add** with the remote and wait for the servers to load.

        ### TV · open Home

        On **Subscription added**, choose **Done**. Home opens with the power icon focused and **Not connected** below it.

        <!-- /film -->

    === "From a computer"

        <!-- film tv-windows 0 1 4 7 8 9 -->

        ### TV · find the address and code

        Open Glitch on the TV and on the Windows computer that has your subscription. Both devices need to be on the same network. On first launch, the TV shows an address and a code below the QR code.

        ??? question "Only have a subscription link or file?"
            Select **Other ways** on the TV.

            - For a link, choose **Type a link**, enter the full subscription link and choose **Save**.
            - For a file, choose **Import from file** if available and open the file.

            Check the provider, choose **Add**, then **Done**. Continue with [Connect on the TV](#tv-vpn).

        ??? question "No QR code?"
            On Home select the **+** tile at the end of the row. If there are no servers, choose **Add configuration**. Then select **Receive from phone or computer**. If the code has expired, choose **New code**.

        ### Windows · choose a subscription

        On Home click **Change** beside the server. Click **⋮**{ title="More options" } next to your provider and choose **Send to TV**.

        ### Windows · enter the TV details

        In **Address**, type the full address from the TV, including the colon and port. In **Code**, enter the six characters. Click **Connect**.

        ??? question "Can’t click Connect?"
            Check the number after the colon in the address. You can omit the hyphen in the code.

        ### Windows · send the subscription

        Check the TV name and the subscription, then click **Send**.

        ??? question "Why is there no list?"
            You already chose the subscription when you opened the provider’s menu.

        ### TV · add the subscription

        Check the provider on the TV. Select **Add** with the remote and wait for the servers to load.

        ### TV · open Home

        On **Subscription added**, choose **Done**. Home opens with the power icon focused and **Not connected** below it.

        <!-- /film -->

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

[Download Glitch](https://github.com/glitch-vpn/glitch/releases)

??? question "Adding another subscription on Android or Windows?"
    Select **+**, then **Paste**. If your provider’s button opened Glitch with an address, check it and select **Add**.

??? question "Have a QR code from your provider?"
    On the phone’s first screen tap **Scan QR code** and point the camera at the code.

??? question "Glitch can’t read the link?"
    - **Only one link is allowed** — paste just the subscription link.
    - **No link or config found** — copy the full link.
    - For an encrypted Happ or INCY link, use the provider’s plain subscription link.

??? question "No servers after Add?"
    Select **Later** to close this screen and keep the subscription. Adding the same link again updates it.

    | Message | On a phone or computer |
    |---|---|
    | **No internet** | Check the connection, then select **Try again** |
    | **Address unreachable** | Check the address and select **Try again** |
    | Server unavailable (503) or Too many requests (429) | Wait for the next attempt or select **Try again** |
    | Not found (404) or Rejected by the provider (403) | Copy the new link, select **Paste link**, check the address and select **Add** |
    | **Device limit reached** | Open **Account** or **Support** to free a device slot |
    | **Subscription expired** or **Traffic used up** | Select **Renew** to open the provider’s page |
    | **Unsupported server format** or **No servers** | Open **Support** or **Account** |

    If Glitch can’t open **Account**, **Support** or **Renew**, it offers **Try again**. On TV, choose **Try again** or **Later**.

    While the list is empty, Glitch waits 1, 5, 15, 30 and 60 minutes between attempts, then checks hourly. It also checks when the network returns. The provider can request a longer wait.

    If the servers appear while you’re on this screen, select **Done**.

??? question "Another VPN is always on?"
    On an Android phone or tablet, tap **VPN settings** in the Glitch message and turn off **Always-on VPN** for the other app.

[Connected, but sites won’t open](not-working.md)

## Other ways to connect

??? question "How do I check an import before adding it?"
    On Android, allow camera access for **Scan QR code** and frame the provider’s code. For an import button on a website, choose Glitch when asked. Check the subscription host or the server address and protocol before **Add**. Close the screen if you didn’t request the import. An HTTP link is unencrypted. A local address can point inside your own network. If either is unexpected, ask for the provider’s HTTPS link.

??? question "Which formats work?"
    Open **Supported formats** when adding a config. See [subscription formats](../providers/subscription.md) for the full list. For one link, use [My own servers](own-servers.md).

??? question "A guide shows more settings than I see. Why?"
    **Advanced settings** in **Settings** (on Windows, **General**) shows rule groups, more DNS options and engine controls. Turning it off hides those controls and keeps their values. [Home style](layouts.md) is independent.

??? question "Can I connect from Android Quick Settings?"
    Choose a server and grant VPN permission in Glitch first. Edit Quick Settings, add the Glitch tile, then tap it to connect or disconnect. You can also hold the launcher icon and select the connection shortcut. If neither appears, [restore the Glitch icon](disguise.md).
