---
hide:
  - toc
---

# Bypass the VPN for an IP address or range

Use this when an office service accepts connections from your office network and you have its IP address. Replace the example with the address your administrator gave you.

=== "Android"

    <!-- film route-address 0 3 6 7 -->

    ### Routing

    Open **Settings** › **Routing**. With **All through VPN** selected, choose **Add rule**.

    ### Enter the address

    Select **IP address** and enter `192.0.2.20`. Leave **Bypass VPN** selected. Choose **Add**.

    ### Apply the rule

    If connected, select **Reconnect**. Otherwise the rule takes effect next time you connect.

    ### Check the list

    Check the address in **Bypass VPN**. Try the service at that address.

    <!-- /film -->

=== "Windows"

    <!-- film route-address-windows 0 3 6 7 -->

    ### Routing

    Open **Settings** › **Routing**. With **All through VPN** selected, choose **Add rule**.

    ### Enter the address

    Select **IP address** and enter `192.0.2.20`. Leave **Bypass VPN** selected. Choose **Add**.

    ### Apply the rule

    If connected, select **Reconnect**. Otherwise the rule takes effect next time you connect.

    ### Check the list

    Check the address in **Bypass VPN**. Try the service at that address.

    <!-- /film -->

??? question "How do I include a whole network?"
    Enter the network in CIDR notation in the same field. `192.0.2.0/24` covers `192.0.2.0` to `192.0.2.255`. It also affects other services on that network. To make an exception for one address, use [ip/cidr](rule-ip.md).

??? question "How do I remove it?"
    Select **×** next to the entry and reconnect.

[Find another routing rule](routing.md)
