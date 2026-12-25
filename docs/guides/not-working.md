---
hide:
  - toc
---

# It doesn't connect, or sites don't open

Before sending a report, [check the connection](#checks). If you need help from your provider, collect diagnostics on the affected device.

=== "Android"

    <!-- film not-working 0 2 3 -->

    ### Find diagnostics

    Open **Settings**, scroll down and tap **Collect diagnostics**.

    ### Test the servers

    Choose the affected subscription if asked. Review the test addresses and tap **Run**.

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

    On a phone or computer on the same Wi-Fi, open **Settings** and find **Receive from TV** under **About**. Enter the address and code on the TV, then select **Connect**. Review the report before sharing it.

    <!-- /film -->

## Connection checks { #checks }

??? question "No sites open?"
    If you use a [kill switch](kill-switch.md), it blocks access without the VPN. Otherwise disconnect and try a site. If it still fails, check your network. Turn off other VPN apps and restart the device if needed.

??? question "VPN won’t connect?"
    Check the expiry date and traffic limit in the subscription. Renew if needed. [Update the subscription](subscriptions.md) and try [another server](change-server.md). If only one server fails, try [another DNS server](dns.md).

??? question "Just one site or app?"
    Try a direct connection for [one site](bypass.md) or [the whole app](bypass-app.md).

## Test one site

In **Collect diagnostics**, choose the affected provider or **My own servers**. Under **Check addresses** choose **Add address** and enter a public HTTPS address on the failing site without personal links or tokens. Select **Run**. Compare that address with the other checks on the same server. Remove the test address afterwards.

??? question "Why are some results missing?"
    The test covers up to 50 servers. If you choose **Stop**, the report covers only the part completed. A server that cannot connect cannot run the site checks. Compare the number tested with the total before drawing a conclusion.

??? question "Windows asks for administrator permission or the service is unavailable?"
    With the portable ZIP, connect again and approve the request from Glitch. For an installed copy, try connecting to start the service. If it’s missing or still won’t start, run the [installer](install.md) again as administrator. If the VPN adapter is occupied, disconnect the other copy first. If the installed service still holds the adapter, use the installed copy or have an administrator stop GlitchVpnCore in Windows Services before using the ZIP.

??? question "Saved servers or settings unavailable?"
    Unlock the device and choose **Try again**. On Windows check that you opened the right copy under the same user. If changes won’t save, check free space and write access. Keep the existing data. Clearing app data can remove the only copy of your servers. Glitch has no online restore.

[Send logs to support](logs.md) · [Check a request](inspector.md) · [Engine compatibility](compatibility.md)
