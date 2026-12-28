---
hide:
  - toc
---

# Check your VPN’s IP address and data usage

Connect to the VPN and wait for **Connected**. Glitch checks which IP address you’re using to reach the internet through the VPN. If Glitch sends requests through several servers, different sites may see different addresses.

=== "Android"

    <!-- film connection-info -->

    ### Check connection details

    Tap **Info**. On a wide tablet, the connection card is on the left. With one server selected, the card shows **Country** and **Protocol**. Look below for **IPv4** and **IPv6**. **Downloaded** and **Uploaded** show how much data you’ve used since you connected. <!-- view connection-info info.tablet -->

    <!-- /film -->

=== "Windows"

    <!-- film connection-info-windows -->

    ### Check connection details

    Click **Info**. Look for **IPv4** and **IPv6** at the top, below the server name. In a wide window, the addresses appear on the same line as the name. Next to the connection time, you’ll see how much data you’ve downloaded and uploaded. <!-- view connection-info-windows info.wide -->

    <!-- /film -->

=== "Android TV"

    <!-- film connection-info-tv -->

    ### Check connection details

    Select **Info** in the top menu. The card on the right shows **Country** and **Protocol** when you’ve selected one server. Look below for **IPv4**, **IPv6** and the two data counters.

    <!-- /film -->

??? question "Why is one address missing?"
    Look for the message in place of the address.

    - **Not reported yet** — Wait for Glitch to finish checking.
    - **Off for this session** — IPv4 or IPv6 is disabled for this connection.
    - **Not available** — This connection has no IPv6 address.
    - **Could not be checked** — If sites load and you don’t need this address, you can keep using the same server. If you need the address, [switch servers](change-server.md) and check again.

??? question "Is this my monthly usage?"
    No. These counters cover the current connection. You’ll see [your subscription’s data limit](subscriptions.md#traffic) above the server list if your provider includes it.
