---
hide:
  - toc
---

# Routing Inspector

Connect to the VPN. Close unrelated apps first. A recording can include other sites you visit.

=== "Android"

    ### Capture one request

    Open **Info** › **Routing Inspector** and choose **Start recording**. Open the site in the affected app, return to Glitch and choose **Stop**. Recording stops by itself after five minutes.

    ### Read the result

    Enter the domain in **Search hosts**. Open the row with the right time and port. **Rule** shows what matched and **Outbound** shows where the request went. Mihomo reports the matched rule. With Xray, check the outbound and compare it with the server’s rule preview.

    ### Share only what you need

    Choose **Share**, enable **Hide app names** and check the hosts in the preview before choosing **Share** again. **Clear** removes the recording from the list.

=== "Windows"

    ### Capture one request

    Open **Info** › **Routing Inspector** and choose **Start recording**. Open the site in the affected app, return to Glitch and choose **Stop**. Recording stops by itself after five minutes.

    ### Read the result

    Enter the domain in **Search hosts**. Open the row with the right time and port. **Rule** shows what matched and **Outbound** shows where the request went. Mihomo reports the matched rule. With Xray, check the outbound and compare it with the server’s rule preview.

    ### Share only what you need

    Choose **Share**, enable **Hide app names** and check the hosts in the preview before choosing **Share** again. **Clear** removes the recording from the list.

=== "Android TV"

    ### Record and read

    In **Info** choose **Routing Inspector** › **Start recording**. Open the TV app once, return to the inspector and choose **Stop**. Move down to the host and port. Check **Outbound** and, if reported, **Rule**.

    ### Receive the recording

    Choose **Send**, then **Hide app names**. On a phone or computer on the same network open **Settings** › **About** › **Receive from TV**. Enter the address with its port and the code, choose **Connect**, then review the hosts before sharing.

??? question "Only IP addresses?"
    On Android phones and Windows check [Enable FakeIp](dns.md) in advanced routing. Reconnect and make a new request. A connection made directly to an IP can have no host name.

[Check which rules apply](priority.md)
