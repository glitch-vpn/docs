---
hide:
  - toc
---

# Check the VPN exit and traffic

Connect first. Wait for **Connected** and the address check. The server name alone doesn’t tell you which IP a site sees.

=== "Android"

    Open **Info**. On the connection card compare **Country**, **Protocol**, **IPv4** and **IPv6**. On a wide tablet the card is on the left. Check **Downloaded** and **Uploaded** for this session.

=== "Windows"

    Click **Info**. Read the flag and server name in the top strip. Check the protocol, session time and traffic there. In a narrow window look for **IPv4** and **IPv6** on the second line.

=== "Android TV"

    Select **Info** in the top bar. Read the card on the right without moving focus. Check **Country**, **Protocol**, **IPv4**, **IPv6** and the two traffic counters.

??? question "Why is one address missing?"
    **Off for this session** means that address family is disabled. **Could not be checked** means the lookup failed. Select [another server](change-server.md) and check again. With several exits, individual requests can use different servers.

??? question "Is this my monthly usage?"
    These counters cover the current connection. [Check your subscription’s traffic limit](subscriptions.md#traffic) above the provider’s server list.
