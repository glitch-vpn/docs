---
hide:
  - toc
---

# Routing Inspector

Use the inspector to see whether a site went through the VPN or opened directly. Close unrelated apps and connect to the VPN. Each recording adds to the list, so you may also see sites from earlier recordings.

=== "Android"

    <!-- film inspector -->

    ### Record a visit to the site

    Open **Info** › **Routing Inspector**. If you no longer need the earlier rows, tap the bin at the top. Tap **Start recording** and open the site in your browser. Return to Glitch and tap **Stop**. Recording stops automatically after five minutes.

    ### Find the route your browser used

    Enter the domain in **Search hosts** and look for requests from the time you visited the site. The **proxy** tab shows requests sent through the VPN, **direct** shows requests that bypassed it and **reject** shows blocked requests.

    Open a row and look under **Rule** to see which rule matched. Xray doesn’t report the rule, but you can [check which rules apply to the server](priority.md).

    ### Choose what to share

    The file includes only the rows that match your search and filter. Tap the share icon at the top and turn on **Hide app names**. Check the preview for site addresses before you tap **Share**.

    <!-- /film -->

=== "Windows"

    <!-- film inspector-windows -->

    ### Record a visit to the site

    Open **Info** › **Routing Inspector**. If you no longer need the earlier rows, click **Clear** or the bin icon. Click **Start recording** and open the site in your browser. Return to Glitch and click **Stop**. Recording stops automatically after five minutes.

    ### Find the route your browser used

    Enter the domain in **Search hosts** and look for requests from the time you visited the site. The **proxy** tab shows requests sent through the VPN, **direct** shows requests that bypassed it and **reject** shows blocked requests.

    Open a row and look under **Rule** to see which rule matched. Xray doesn’t report the rule, but you can [check which rules apply to the server](priority.md).

    ### Choose what to share

    The file includes only the rows that match your search and filter. Click the share icon and turn on **Hide app names**. Check the preview for site addresses before you click **Share**.

    <!-- /film -->

=== "Android TV"

    <!-- film inspector-tv -->

    ### Check which routes a TV app uses

    Open **Info** › **Routing Inspector** and select **Start recording**. Open the app on your TV, return to the inspector and select **Stop**.

    Press Left to reach the tabs. Select **proxy** for requests sent through the VPN, **direct** for direct connections or **reject** for blocked requests. Use Left and Right to switch tabs. Press Down to find entries from the time the app was open. With Mihomo, the **Rule** column shows which rule matched.

    ### Transfer the recording to a phone or computer

    Only rows from the selected tab are sent. For the full list, select **All**. Then select **Send** and turn on **Hide app names**. Leave the code on the TV screen.

    On a phone or computer on the same network, open **Settings** in Glitch. Under **About**, select **Receive from TV**. Enter the address including the port, then the code from the TV. Select **Connect** and review the site addresses in the recording before sharing it.

    <!-- /film -->

??? question "Why do I see IP addresses instead of site names?"
    Open **Settings** on your phone or **Settings** › **General** on Windows and turn on **Advanced settings**. Under **Routing**, make sure **Enable FakeIp** is checked and record another visit. If the app connects by IP address, there may be no name to show.
