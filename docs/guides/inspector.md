---
hide:
  - toc
---

# Routing Inspector

Close unrelated apps and connect to the VPN. New recordings add rows to the existing list, which may include other sites you visited.

=== "Android"

    ### Capture one request

    Open **Info** › **Routing Inspector**. To start with an empty list, tap the bin at the top. Choose **Start recording**, open the site in the app, then return to Glitch and choose **Stop**. Recording stops automatically after five minutes.

    ### Read the result

    Enter the domain in **Search hosts** and open the row for the time you visited the site. **Outbound** shows where the request went. On Mihomo, **Rule** shows what matched. On Xray, compare **Outbound** with the rules in [**See what applies to a server**](priority.md).

    ### Share only what you need

    Only the rows left after searching and filtering will be shared. Tap the share icon at the top, turn on **Hide app names**, check the site addresses and choose **Share**.

=== "Windows"

    ### Capture one request

    Open **Info** › **Routing Inspector**. To start with an empty list, click **Clear** or the bin icon. Choose **Start recording**, open the site in the app, then return to Glitch and choose **Stop**. Recording stops automatically after five minutes.

    ### Read the result

    Enter the domain in **Search hosts** and open the row for the time you visited the site. **Outbound** shows where the request went. On Mihomo, **Rule** shows what matched. On Xray, compare **Outbound** with the rules in [**See what applies to a server**](priority.md).

    ### Share only what you need

    Only the rows left after searching and filtering will be shared. Click the share icon, turn on **Hide app names**, check the site addresses and choose **Share**.

=== "Android TV"

    ### Record and read

    In **Info** choose **Routing Inspector** › **Start recording**. Open the TV app once, return to the inspector and choose **Stop**. Move down to the host and port. Check **Outbound** and, if reported, **Rule**.

    ### Receive the recording

    Choose **Send**, then **Hide app names**. On a phone or computer on the same network, open **Settings**. Under **About**, choose **Receive from TV**. Enter the full address including the port, then the code shown on the TV. Choose **Connect** and check the site addresses before sharing.

??? question "Only IP addresses?"
    On your phone or Windows, turn on **Advanced settings** in **Settings**. Under **Routing**, tick **Enable FakeIp** and record another request. A connection made by IP address may have no name.

[Check which rules apply](priority.md)
