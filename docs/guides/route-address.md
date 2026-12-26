---
hide:
  - toc
---

# Bypass the VPN for an IP address or range

If an office service won’t open over the VPN, connect directly to its IP address. By default, this rule skips sites you open by name. For those, [add the domain](bypass.md).

=== "Android"

    <!-- film route-address 0 3 6 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule** in **All through VPN** mode.

    ### Enter the address

    Choose **IP address** and enter the service’s address, for example `192.0.2.20`. Keep **Bypass VPN** selected and choose **Add**.

    ### Check the list

    Check the address in **Bypass VPN**. Open the service at that address.

    <!-- /film -->

=== "Windows"

    <!-- film route-address-windows 0 3 6 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule** in **All through VPN** mode.

    ### Enter the address

    Choose **IP address** and enter the service’s address, for example `192.0.2.20`. Keep **Bypass VPN** selected and choose **Add**.

    ### Check the list

    Check the address in **Bypass VPN**. Open the service at that address.

    <!-- /film -->

??? question "No Add rule button at the top?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows.

??? question "How do I include a whole network?"
    Enter the network in the same field. For example, `192.0.2.0/24` covers `192.0.2.0` to `192.0.2.255`. To send one address in that range through the VPN, add an [ip/cidr rule](rule-ip.md) for it with **Proxy** and keep **Catch All** as **proxy**.

??? question "How do I remove it?"
    Select **×** next to the entry.

[Find another routing rule](routing.md)
