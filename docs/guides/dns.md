---
hide:
  - toc
---

# DNS server

=== "Android"

    <!-- film dns 0 2 3 4 -->

    ### Routing

    Open **Settings**. Turn off **Advanced settings** if needed, then open **Routing** and find **DNS server**.

    ??? question "What does DNS do?"
        DNS looks up the address for a site name. With **Automatic**, Glitch asks `1.1.1.1` through the VPN.

    ### Choose a resolver

    Pick a server, for example **AdGuard**.

    ### Apply the change

    Select **Reconnect** if the VPN is running. Otherwise the change applies next time you connect.

    ### Check the selection

    Check the selected name under **DNS server**.

    <!-- /film -->

=== "Windows"

    <!-- film dns-windows 0 2 3 4 -->

    ### Routing

    Open **Settings** › **General**. Make sure **Advanced settings** is off, then click **Routing**.

    ### Pick a server

    Under **DNS server** choose **AdGuard** or another server.

    ### Apply

    Select **Reconnect** if the VPN is running. Otherwise the change applies next time you connect.

    ### Check the setting

    The mark stands beside the server you picked.

    <!-- /film -->

=== "Android TV"

    <!-- film dns-tv 0 2 4 -->

    ### Routing

    Open **Settings**, choose **Routing** and press Right.

    ### DNS server

    Open **DNS server**. Choose **AdGuard** or another server with OK.

    ### Check the setting

    Check the name in the row. Reconnect if the VPN is running.

    <!-- /film -->

## Other DNS settings

**AdGuard** blocks ads. **Quad9** blocks known malicious sites. Choose **Provider** to use a DNS server supplied by your provider.

For a different server, select **Custom** and enter an address such as `9.9.9.9`, `9.9.9.9:53`,
`https://dns.example.com/dns-query`, `tls://dns.example.com` or `quic://dns.example.com`. Only Mihomo supports `tls://`.

## Advanced settings on phones and Windows

With **Advanced settings** on, open **Routing**, choose a rule group and open **DNS**.
Use **DNS through VPN** for sites that use the tunnel and **DNS bypassing VPN** for sites that bypass it.
To assign a specific address to a name, use **Custom DNS records**.

### Separate the two paths

Enter the VPN resolver in **DNS through VPN** and the resolver reachable directly in **DNS bypassing VPN**, one address per line. Leave each field to save it. In [the server preview](priority.md), check which group supplied each value. They can come from different groups.

### Override one name

In **My rules** › **DNS** › **Custom DNS records** choose **Add record**. Enter the host in the first field and its IP in the second, for example `printer.example.org` and `192.168.1.23`. Use your own values. Leave the field and reconnect. To undo, use **Edit** on the phone, remove the row and reconnect.

??? question "Why doesn’t an IP rule match a domain?"
    **Enable FakeIp** helps the [Routing Inspector](inspector.md) show names. With **AsIs**, Xray checks IP rules against addresses it already has. In **Domain Strategy**, **IpIfNonMatch** can resolve a name after a failed match and **IpOnDemand** can resolve it when an IP rule needs it. Both can expose DNS queries. Prefer a [domain rule](rule-domain.md) when you know the name. Restore **AsIs** and reconnect after testing.
