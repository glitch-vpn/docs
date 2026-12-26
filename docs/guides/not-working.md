---
hide:
  - toc
---

# It doesn't connect, or sites don't open

## Connection checks { #checks }

Find the message you see on Home in the table below.

| On Home | What to do |
|---|---|
| **Internet blocked by kill switch** | If the VPN won’t connect, turn off **Kill switch** in **Settings** › **Connection**. All apps can then go online without the VPN. To keep the block on and add a subscription, [allow one download](kill-switch.md#download). |
| **No internet** | Restore Wi-Fi or mobile data. If the VPN is off, press the connection button again. |
| **Waiting for network** | The VPN is still running. Restore the network and wait for **Connected**. Pressing the button stops the VPN. |
| **Reconnecting** | Glitch is restoring the connection. If this continues, [choose another server](change-server.md). |
| **VPN stopped by the system** | Connect again. If this happens in the background, check the [startup and battery settings](keep-connected.md). |
| **VPN failed to start** | Press **RETRY** if available. If the VPN still won’t start, [choose another server](change-server.md). |
| **VPN permission denied** | Start the VPN again and approve the Android request for Glitch. |
| **Another VPN is active** | Disconnect the other VPN, then connect in Glitch. |
| **Always-on VPN: another app** | Open **VPN settings** and turn off **Always-on VPN** for the other app. |
| **Server not supported** | Choose **Change server** or select another server in the list. With only one server, use **Update** or **Add configuration**, whichever appears. |
| *Not supported in Xray* or *Not supported in Mihomo* | Set [the engine](compatibility.md) to Auto and connect again. |
| **VPN service not running** | Press the connection button to start the service. If it won’t start, run the [Windows installer](install.md) again as administrator. |
| *Glitch is already running* | Use the installed copy. Click **Open** if available. To use the portable copy, disconnect the installed one first. |
| **Administrator rights required** | Connect again and approve the Windows administrator prompt for Glitch. |
| **Invalid rule** | Select **Open** to review the rule or open [routing settings](routing.md). |
| Port 10808 in use (the number can vary) | Select **Change port**, enter a [free port](proxy.md) and connect again. Update the port in the app that uses the proxy. |
| **Windows refused the system proxy** | **Proxy mode** starts a local proxy. [Set it up in each app](proxy.md) you want to use it with. |
| **Always-on VPN blocks the proxy** or **Kill switch blocks the proxy** | Choose **VPN mode** to start the VPN and keep the block on. |

**Couldn't apply the change** means the previous settings may still be in use. Press the button in the message if one appears. Correct the setting and wait for Glitch to reconnect.

??? question "No sites open?"
    If you use a kill switch, turn it off before testing without the VPN. On Windows, use **Settings** › **Connection** › **Kill switch**. On Android, open the system VPN settings for Glitch and turn off **Block connections without VPN**.

    Disconnect and open a site. If it opens, [change servers](change-server.md) or [update your subscription](subscriptions.md). If it still won’t open, check Wi-Fi or mobile data and disconnect any other VPN.

??? question "VPN won’t connect?"
    Check your [traffic limit and expiry date](subscriptions.md#traffic). After renewing, [update the subscription](subscriptions.md).

??? question "Just one site or app?"
    Set up a direct connection for [one site](bypass.md) or [the whole app](bypass-app.md).

Pages stop loading halfway despite a low ping? [Check ping again](change-server.md#ping).

??? question "Saved servers or settings unavailable?"
    Unlock the device and choose **Try again**. On Windows check that you opened the right copy under the same user. If changes won’t save, check free space and write access. Don’t clear app data. It may contain your only copy of the servers.

??? question "How do I test one site?"
    In [diagnostics](#report), choose the affected provider or **My own servers**. Open **Check addresses**, choose **Add address** and enter a public HTTPS address on the failing site without personal links or tokens. Select **Run**. Compare that address with the other checks on the same server. Remove the test address afterwards.

## Send a report to your provider { #report }

Run diagnostics on the affected device. If **Collect diagnostics** is greyed out, [check why there are no servers](subscriptions.md#no-servers).

On Windows with **Kill switch** on, wait for **Connected**. If the VPN won’t connect, turn off **Kill switch** in **Settings** › **Connection** to run the checks without the VPN.

=== "Android"

    <!-- film not-working 0 2 3 -->

    ### Find diagnostics

    Open **Settings**, scroll down and tap **Collect diagnostics**.

    ### Test the servers

    Choose the affected subscription if asked, then tap **Run**.

    ??? question "What does this test?"
        Glitch tests the subscription’s servers and creates a report on your device. It excludes keys and passwords.

    ### Send the report

    Review the result. Tap **Share** and choose how to send the file to your provider.

    ??? question "Where can I find support?"
        If available, **Open provider support** opens the provider’s chat or page.

    <!-- /film -->

=== "Windows"

    <!-- film not-working-windows 0 3 4 -->

    ### Find diagnostics

    Open **Settings**, then **About** and click **Collect diagnostics**.

    ### Run the checks

    Choose the subscription if asked and click **Run**.

    ### Send the report

    Review the results, click **Save** and send the file to your provider.

    <!-- /film -->

=== "Android TV"

    <!-- film not-working-tv 0 3 5 -->

    ### Find diagnostics

    Go to **Settings**, then **About** and **Collect diagnostics**.

    ### Run the checks

    Select the subscription if asked. Choose **Run**. On the result screen press **Send**.

    ### Receive the report

    On a phone or computer on the same Wi-Fi, open **Settings** and find **Receive from TV** under **About**. Enter the address and code shown on the TV, then select **Connect**. Review the report before sharing it.

    <!-- /film -->

??? question "Why are some results missing?"
    The test covers up to 50 servers. If you choose **Stop**, the report covers only the part completed. A server that cannot connect cannot run the site checks. Compare the number tested with the total before drawing a conclusion.

[Send logs to support](logs.md) · [Check a request](inspector.md) · [Engine compatibility](compatibility.md)
