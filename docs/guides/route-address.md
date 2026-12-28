---
hide:
  - toc
---

# Bypass the VPN for an IP address or range

If you reach a work service by IP address, add that address as an exception. If you type a name like `work.example.com`, [add the domain](bypass.md). By default, an IP rule won’t match that name.

On Android TV, you can only [exclude whole apps](bypass-app.md#tv).

=== "Android"

    <!-- film route-address -->

    ### Start a new rule

    Open **Settings** › **Routing**. Make sure **All through VPN** is selected, then tap **Add rule**.

    ### Enter the IP address

    Tap **IP address** and enter the address of your service, for example `192.0.2.20`. Leave **Bypass VPN** selected and tap **Add**.

    ### Open the service

    The address should appear under **Bypass VPN**. Leave the VPN on and open the service at that address.

    <!-- /film -->

=== "Windows"

    <!-- film route-address-windows -->

    ### Start a new rule

    Open **Settings** › **Routing**. Make sure **All through VPN** is selected, then click **Add rule**.

    ### Enter the IP address

    Click **IP address** and enter the address of your service, for example `192.0.2.20`. Leave **Bypass VPN** selected and click **Add**.

    ### Open the service

    The address should appear under **Bypass VPN**. Leave the VPN on and open the service at that address.

    <!-- /film -->

??? question "Where’s the Add rule button?"
    If you don’t see it at the top, turn off **Advanced settings**. You’ll find the switch in **Settings** on your phone or **Settings** › **General** on Windows. Then go back to **Routing**.

??? question "How do I include a whole network?"
    Enter the network in the same field. For example, `192.0.2.0/24` covers `192.0.2.0` to `192.0.2.255`. <!-- view route-address wizard.network,route-address-windows wizard.network -->

??? question "How do I keep one address in that network on the VPN?"
    Turn on **Advanced settings**. In **Routing**, keep **Catch All** set to **proxy**. Under **My rules**, add an [`ip/cidr` rule for that address](rule-ip.md#one) with **Proxy** selected.

??? question "How do I remove the exception?"
    Select **×** next to the address or range.

[Other routing rules](routing.md)
