---
hide:
  - toc
---

# The VPN won’t connect or websites won’t load

If Glitch shows an error, [look up the message](#messages).

## What’s going wrong? { #checks }

??? question "The VPN is connected, but no websites load"
    First, [switch servers](change-server.md) and reload the page. If it still won’t load, check whether you can get online without the VPN.

    If you block connections outside the VPN, you’ll need to lift that restriction for the test. Other apps will also be able to go online directly.

    - On Windows, open **Settings** › **Connection** and turn off **Kill switch**.
    - On Android, open the system VPN settings for Glitch and turn off **Block connections without VPN**.

    Disconnect in Glitch and reload the page. If you turned off the [kill switch](kill-switch.md), turn it back on as soon as you’ve tested the page.

    If the page loaded without the VPN, reconnect and [update your subscription](subscriptions.md). If it didn’t, check your Wi-Fi or mobile data and disconnect any other VPN.

??? question "My call or download stopped when I connected on Windows"
    With **Kill switch** off, Glitch can interrupt [connections that were already open](kill-switch.md#open). Wait for **Connected**, then restart the program. This also closes any old connection that could still bypass the VPN.

??? question "Only one site or app has trouble connecting"
    If the site works without the VPN, [add an exception for that site](bypass.md). You can also [exclude an entire app](bypass-app.md).

??? question "Pages stop loading halfway even though ping is low"
    [Run a manual ping test](change-server.md#ping). If you see **n/a** instead of a number when the test finishes, choose a different server.

    With the default ping address, Glitch can also detect a connection that drops partway through a download. This extra check doesn’t run for WireGuard or AmneziaWG. If pages still stop loading even with a good ping, [try another server](change-server.md).

??? question "I can’t connect to any server"
    Check [your data allowance and subscription expiry date](subscriptions.md#traffic). If you’ve already renewed, [update the subscription in Glitch](subscriptions.md).

## Saved servers could not be loaded { #saved }

If you see **System keychain not responding**, unlock your device and select **Try again**. On Home, select **Try again** below **The local database could not be opened.** On Windows, make sure you’re signed in to the same Windows account and using the same copy of Glitch you used to add the servers.

If you see **Saved data unavailable on this device** with **Try again** and **Start over**, the data file may be damaged.

If Glitch mentions your Windows password, sign back in to Windows. If your Windows password was reset, changing it back may restore access.

Select **Try again** if available. Before you select **Start over**, make sure you have a copy of your links or configs. **Start over** asks for confirmation. Choose **Cancel** to keep your data. **Delete data** deletes all Glitch data on this device, including subscriptions, servers, rules and settings.

??? question "What if Glitch can’t save changes?"
    Check how much storage is left on your device. If you use the portable version on Windows, make sure you can save files in the folder that contains Glitch. Don’t clear the app’s data — it may contain your only copy of the server list.

## Messages on the home screen { #messages }

| Message | What to do |
|---|---|
| **No internet** | Connect to Wi-Fi or turn on mobile data. If the VPN is off, start it again. |
| **Waiting for network** | Glitch will try to reconnect when the network is back. Wait for **Connected**. Pressing the button would turn the VPN off. |
| **Reconnecting** | If Android started the VPN while Glitch was closed, open Glitch so [Auto can check more servers](change-server.md#auto). If the connection doesn’t come back, [switch servers](change-server.md). |
| **VPN is off, connecting** | On Windows with **Kill switch** off, apps can connect directly. Wait for **Connected** before using them. [How to block traffic outside the VPN](kill-switch.md) |
| **VPN stopped by the system** | Connect again. If the VPN stops when you switch to another app, [check your startup and battery settings](keep-connected.md). |
| **VPN failed to start** | If you see **RETRY**, press it. On Android, this can happen if the system can’t [check the list of selected apps](only-selected.md#apps). For other startup problems, [try another server](change-server.md). |
| **VPN permission denied** | Start the VPN again. When Android asks if Glitch can set up a VPN connection, approve the request. |
| **Another VPN is active** | Disconnect the other VPN, then connect in Glitch. |
| **Always-on VPN: another app** | Tap **VPN settings**. Open the settings for the other VPN app and turn off **Always-on VPN**. |
| **Server not supported** | Select **Change server** or pick a different server from the list. If you only have one server, select **Update**. If you see **Add configuration** instead, add another server or subscription. |
| *Not supported in Xray* or *Not supported in Mihomo* | Open [the engine settings](compatibility.md). Choose **Auto** on your phone or **AUTO** on Windows, then connect again. On TV you can’t change the engine, so [choose another server](change-server.md#tv). |
| **Invalid rule** | Select **Open** to check the rule. If there’s no button, go to [routing settings](routing.md). |
| **Internet blocked by kill switch** | Connect to the VPN. If you just need to add a subscription, [allow a single download](kill-switch.md#download). To go online without the VPN, open **Settings** › **Connection** and turn off **Kill switch**. This lifts the block for all apps. |
| **VPN service not running** | Press the connect button. Glitch will try to start the service. If the message comes back, run the [Windows installer](install.md) again as administrator. |
| *Glitch is already running* | If you see **Open**, click it to switch to the installed copy of Glitch. To use the portable copy, disconnect the VPN in the installed copy first. |
| **Administrator rights required** | Connect again and approve the request when Windows asks for administrator rights for Glitch. |
| Port 10808 in use | The port number may be different on your device. Select **Change port**, enter an [unused port](proxy.md#port) and connect again. Use the same port in the app that connects through the proxy. |
| **Windows refused the system proxy** | Select **Proxy mode** to start a local proxy. [Set up the proxy separately in each app](proxy.md) that needs it. |
| **Always-on VPN blocks the proxy** or **Kill switch blocks the proxy** | Select **VPN mode** to connect over the VPN and keep the block in place. |

??? question "What does “Couldn't apply the change” mean?"
    Your VPN is still running, but the new setting hasn’t taken effect. If the message has a button, select it to open the rule or the relevant section of **Settings**. Check the last change you made. Glitch reconnects automatically once you’ve corrected it.

## Send a report to your provider { #report }

Run diagnostics on the device where you’re having trouble. If **Collect diagnostics** is greyed out, check that [Glitch has at least one server to test](subscriptions.md#no-servers).

On Windows, if **Kill switch** is on, wait until you see **Connected**. If you can’t connect, you’ll need to turn off **Kill switch** under **Settings** › **Connection** to run the tests. While it’s off, any app can go online without the VPN. Turn **Kill switch** back on as soon as the tests finish.

=== "Android"

    <!-- film not-working -->

    ### Open diagnostics

    Open **Settings**, scroll down and tap **Collect diagnostics**.

    ### Test your servers

    Make sure the right subscription is selected, then tap **Run**.

    ### Share the report

    Check how many servers responded. Tap **Share** and choose the app you want to use to send the file to your provider.

    ??? question "How do I reach support?"
        If your provider included a support link, tap **Open provider support** below the results to go to their chat or website.

    <!-- /film -->

=== "Windows"

    <!-- film not-working-windows -->

    ### Open diagnostics

    Go to **Settings** › **About** and click **Collect diagnostics**.

    ### Test your servers

    Check that you’ve selected the right subscription, then click **Run**.

    ### Save the report

    Check how many servers responded. Click **Save**, choose where to save the file and send it to your provider.

    <!-- /film -->

=== "Android TV"

    <!-- film not-working-tv -->

    ### Open diagnostics

    Go to **Settings** › **About** and select **Collect diagnostics**.

    ### Test your servers

    Choose the subscription you want to test and select **Run**. When the results appear, select **Send**. Leave the address and code on your TV screen.

    ### Receive the report on another device

    Connect your phone or computer to the same network as your TV. Open **Settings** in Glitch. On a phone, scroll to the bottom. Under **About**, select **Receive from TV**. Enter the address, including the port, and the code shown on your TV, then select **Connect**. Review the report before sending it to your provider.

    <!-- /film -->

??? question "What will my provider see in the report?"
    The report lists server names and addresses, ping times, test results and a log of the run. It also includes any exit IP addresses Glitch could detect and the domains of all sites tested, including sites you added yourself.

    For each website, Glitch keeps only the protocol, domain and port in the report. It leaves out keys, passwords and your subscription link.

??? question "How do I test a particular website?"
    On your phone or computer, copy the address of a page you can visit without signing in. Include `https://` or `http://` at the start. Avoid personal links, such as a link to reset your password.

    On the first diagnostics screen, choose your provider or **My own servers**. Expand **Check addresses**, select **Add address** and paste the link into the new field.

    Select **Run**. The **Checks** column shows how many checks each server passed. For your site’s result, select **Save** and open the JSON file in a text editor.

    Skip the list of addresses at the top of the file. Find your server by name under `servers`, then look for your site’s domain in that server’s `checks` list.

    - `"passed": true` means the check passed. A code from 200 to 299 counts as a pass. For an address you added, a redirect to a valid public HTTP or HTTPS address can also pass. Glitch records the code without following the redirect.
    - `"passed": false` means the check failed. Look for the response code in `status` or, if there’s no code, the reason in `failure`. A redirect at a default address always fails the check.

    Glitch saves the addresses you add. After the test, go back to **Check addresses** and remove the one you added. On a phone, tap **Edit**, then **×** next to the address.

??? question "Why are some results missing?"
    If the list has more than 50 servers, Glitch tests only 50. Glitch includes your chosen server if you picked one from that list. It gives priority to servers available in **Auto**, starting with the lowest ping.

    If you select **Stop**, the report includes only the results collected so far. If Glitch couldn’t connect to a server, it couldn’t test any sites through it.

[Send logs to support](logs.md) · [Routing Inspector](inspector.md) · [Engine, TLS fingerprint, IPv6 and UDP](compatibility.md)
