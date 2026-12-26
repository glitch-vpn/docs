---
hide:
  - toc
---

# Use the VPN for an address range

Use the VPN only for connections to IP addresses on your work network. By default, this rule won’t match a site opened by name. To include it, [send its domain through the VPN](only-site.md).

=== "Android"

    <!-- film rule-ip 0 3 6 7 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**. Set **Catch All** to **direct**. Traffic with no matching rule will bypass the VPN.

    ### Match by ip/cidr

    Choose **Add rule**, select `ip/cidr` and enter the range your administrator gave you, for example `198.51.100.0/24`.

    ### Action · Proxy

    Under **Action**, keep **Proxy** selected, then select **Add**.

    ### Check the rule

    Look for `proxy` beside the range. In this example, `/24` covers `198.51.100.0` to `198.51.100.255`.

    <!-- /film -->

=== "Windows"

    <!-- film rule-ip-windows 0 3 6 7 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**. Set **Catch All** to **direct**. Traffic with no matching rule will bypass the VPN.

    ### Match by ip/cidr

    Choose **Add rule**, select `ip/cidr` and enter the range your administrator gave you, for example `198.51.100.0/24`.

    ### Action · Proxy

    Under **Action**, keep **Proxy** selected, then select **Add**.

    ### Check the rule

    Look for `proxy` beside the range. In this example, `/24` covers `198.51.100.0` to `198.51.100.255`.

    <!-- /film -->

??? question "Just one address?"
    Enter `198.51.100.12` alone. A narrower range in the same group wins over a wider one.

[Find another routing rule](routing.md)
