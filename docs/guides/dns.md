---
hide:
  - toc
---

# DNS server

DNS looks up a site’s IP address by name. With **Automatic**, the default DNS server for sites that use the VPN is `1.1.1.1`.

=== "Android"

    <!-- film dns 0 2 3 pending -->

    ### Routing

    Open **Settings** › **Routing** and find **DNS server**.

    ### Choose a server

    Pick a server, for example **AdGuard**.

    ### Check the selection

    Check the selected name under **DNS server**.

    <!-- /film -->

=== "Windows"

    <!-- film dns-windows 0 2 3 pending -->

    ### Routing

    Open **Settings** › **Routing** and find **DNS server**.

    ### Pick a server

    Choose **AdGuard** or another server.

    ### Check the setting

    Check the mark beside the server you chose.

    <!-- /film -->

=== "Android TV"

    <!-- film dns-tv 0 2 4 -->

    ### Routing

    Open **Settings**, choose **Routing** and press Right.

    ### DNS server

    Open **DNS server**. Choose **AdGuard** or another server with OK.

    ### Check the setting

    Check the name in the row.

    <!-- /film -->

??? question "Can’t find the DNS server list?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows.

## Other DNS settings

**AdGuard** blocks ads. **Quad9** blocks known malicious sites.

Choose **Provider** to use your provider’s DNS server. The option is greyed out if no provider supplies one. **Instead of the provider** beside **Automatic** means Glitch is using the default DNS server.

For another server, choose **Custom** and enter its address, for example `9.9.9.9`, `9.9.9.9:53` or `https://dns.example.com/dns-query`. Tap or click outside the field to save. On TV, choose **Save**.

??? question "Can I use TLS or QUIC?"
    Only Mihomo supports addresses like `tls://dns.example.com`. Xray can use `quic://dns.example.com` only for direct lookups.

## Advanced settings on phones and Windows

Turn on **Advanced settings** and open **Routing** › **My rules** › **DNS**. **DNS through VPN** shows the address you chose in standard settings, and changes here appear there too.

### Use different servers for VPN and direct traffic

Enter the addresses in **DNS through VPN** and **DNS bypassing VPN**. Separate multiple addresses with commas. Tap or click outside each field to save.

For each field, Glitch uses the first supported value from an active group. [Check which group supplies it](priority.md) for your server.

### Override one name

Under **Custom DNS records**, choose **Add record**. Enter the name in the first field and its IP address in the second, for example `printer.example.org` and `192.168.1.23`. Tap or click outside the field to save.

??? question "How do I remove a record?"
    On your phone, tap **Edit**, then **×**. On Windows, click the bin beside the record.

??? question "Why doesn’t an IP rule match a domain?"
    By default, an IP rule matches connections made by address. For a site opened by name, use a [domain rule](rule-domain.md). On Xray, **IpIfNonMatch** under **Domain Strategy** can look up the address if no rule matches the name. This can expose DNS queries.
