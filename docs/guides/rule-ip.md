---
hide:
  - toc
---

# Use the VPN for an address range

If only your work network needs the VPN, enter its network prefix. Replace the documentation range with the CIDR your administrator supplied.

=== "Android"

    <!-- film rule-ip 0 3 6 8 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open. For **Catch All**, choose **direct** only if you want all unmatched traffic to go directly.

    ### Match by ip/cidr

    Choose **Add rule**. Select `ip/cidr` and enter `198.51.100.0/24`.

    ### Action · Proxy

    Under **Action**, keep **Proxy**. Choose **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check the `/24` ending. This covers `198.51.100.0` through `198.51.100.255`. The next network, `198.51.101.0/24`, is outside it.

    <!-- /film -->

=== "Windows"

    <!-- film rule-ip-windows 0 3 6 8 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open. For **Catch All**, choose **direct** only if you want all unmatched traffic to go directly.

    ### Match by ip/cidr

    Choose **Add rule**. Select `ip/cidr` and enter `198.51.100.0/24`.

    ### Action · Proxy

    Under **Action**, keep **Proxy**. Choose **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check the `/24` ending. This covers `198.51.100.0` through `198.51.100.255`. The next network, `198.51.101.0/24`, is outside it.

    <!-- /film -->

??? question "Just one address?"
    Enter `198.51.100.12` alone. A narrower range in the same group wins over a wider one.

[Find another routing rule](routing.md)
