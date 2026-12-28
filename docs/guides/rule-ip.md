---
hide:
  - toc
---

# Use the VPN for an address range

You can use the VPN for your work network and let other connections go directly by default.

If you’ve excluded a network but need one of its addresses on the VPN, [add a rule for that address](#one).

=== "Android"

    <!-- film rule-ip -->

    ### Set the default route

    In **Settings**, turn on **Advanced settings**. Open **Routing**. Set **Catch All** to **direct**. Connections that don’t match a rule will bypass the VPN. Tap **My rules** and scroll down to **Rules**.

    ### Enter the address range

    Tap **Add rule**. Select `ip/cidr` and enter the range your administrator gave you, for example `198.51.100.0/24`.

    ### Use the VPN for this range

    Under **Action**, leave **Proxy** selected and tap **Add**.

    ### Check the rule

    Look for `proxy` next to the range in the table. In this example, connections to addresses from `198.51.100.0` through `198.51.100.255` use the VPN.

    <!-- /film -->

=== "Windows"

    <!-- film rule-ip-windows -->

    ### Set the default route

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing**. Set **Catch All** to **direct**. Connections that don’t match a rule will bypass the VPN. Open **My rules**.

    ### Enter the address range

    Click **Add rule**. Select `ip/cidr` and enter the range your administrator gave you, for example `198.51.100.0/24`.

    ### Use the VPN for this range

    Under **Action**, leave **Proxy** selected and click **Add**.

    ### Check the rule

    Look for `proxy` next to the range in the table. In this example, connections to addresses from `198.51.100.0` through `198.51.100.255` use the VPN.

    <!-- /film -->

??? question "How do I make the VPN the default again?"
    In **Routing**, set **Catch All** above the list of groups to **proxy**.

??? question "Why does my work site still bypass the VPN?"
    By default, the range applies when you connect by IP address. If you open the site by name, [add a `domain` rule](rule-domain.md) for that name and choose **Proxy**.

## Keep one address in an excluded network on the VPN { #one }

In **Routing**, keep **Catch All** set to **proxy**. Select the group where you excluded the network. On your phone, scroll down to **Rules**. Select **Add rule**. Choose `ip/cidr` and enter just the IP address, for example `192.0.2.20`. Keep **Proxy** selected and press **Add**.

In the same group, the rule for `192.0.2.20` takes priority over the rule for the entire `192.0.2.0/24` network.

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
