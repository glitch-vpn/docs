---
hide:
  - toc
---

# Choose a DNS server

When you enter a site name, DNS looks up its IP address. With **Automatic** selected, Glitch uses `1.1.1.1` by default for sites that go through the VPN. The example below uses **AdGuard**.

=== "Android"

    <!-- film dns -->

    ### Find the DNS server list

    Open **Settings** › **Routing** and find **DNS server**.

    ### Choose a server

    Tap **AdGuard** or another server on the list.

    ### Check which server is selected

    Under **DNS server**, look for a mark next to the server you chose.

    <!-- /film -->

=== "Windows"

    <!-- film dns-windows -->

    ### Find the DNS server list

    Open **Settings** › **Routing** and find **DNS server**.

    ### Choose a server

    Click **AdGuard** or another server on the list.

    ### Check which server is selected

    Look for a mark next to the server you chose.

    <!-- /film -->

=== "Android TV"

    <!-- film dns-tv -->

    ### Open routing settings { #tv }

    Open **Settings**, highlight **Routing** and press Right on your remote.

    ### Choose a server

    Open **DNS server**. Highlight **AdGuard** or another server and press OK.

    ### Check which server is selected

    The list closes and the DNS server row shows your choice.

    <!-- /film -->

??? question "Why do I see rule groups instead of a DNS server list?"
    Open **Settings** on your phone or **Settings** › **General** on Windows. Turn off **Advanced settings** and go back to **Routing**.

## Which option should I use?

Choose **AdGuard** to block ads or **Quad9** to block known malicious sites.

Select **Provider** to use the DNS server from your subscription. This option is greyed out if none of your providers supplied one. If **Instead of the provider** appears next to **Automatic**, Glitch is using the default DNS server for this connection. Check the **Provider** row for a possible explanation.

For another server, choose **Custom** and enter its address, for example `9.9.9.9`, `9.9.9.9:53` or `https://dns.example.com/dns-query`. Tap or click outside the field to save. On TV, choose **Save**.

??? question "Can I use TLS or QUIC?"
    Only Mihomo supports addresses like `tls://dns.example.com`. Xray can use `quic://dns.example.com` only for direct lookups.

## Advanced settings on phones and Windows { #advanced }

Open **Settings** on your phone or **Settings** › **General** on Windows. Turn on **Advanced settings** and go to **Routing** › **My rules** › **DNS**. If you picked a server such as AdGuard, you’ll see its address in **DNS through VPN**. With **Automatic** or **Provider**, the field starts out empty. <!-- view dns dns.group,dns-windows dns.group -->

??? question "Why is there a DNS warning under Enable FakeIp?"
    An app can use the VPN while its DNS requests bypass it. Your internet provider may then see which sites the app visits.

    Glitch shows “**DNS leak: your internet provider will see the sites of the chosen apps**” when **Enable FakeIp** is off, **Catch All** is **direct** and an active, supported `app` or `process` rule sends traffic through the VPN or to a server.

    In **Routing**, check **Enable FakeIp** above the groups. The warning disappears.

### Use different servers for VPN and direct traffic

Use **DNS through VPN** for sites that go through the VPN and **DNS bypassing VPN** for sites you visit directly. Separate multiple addresses in a field with commas. Tap or click outside the field to save. Changing the first field also updates your choice in standard settings. <!-- view dns dns.fields,dns-windows dns.fields -->

Glitch checks the active groups from top to bottom for each field and uses the first supported setting it finds. [See which group supplies DNS for your server](priority.md).

??? question "Why does a call fail with my own DNS server?"
    Your VPN server may not be able to reach your DNS server. For UDP traffic, Mihomo can send DNS requests through the same VPN server as the call. If your DNS server is only reachable from home, try **Automatic** under **DNS server** in standard settings.

??? question "Why are some DNS servers missing from my provider’s group?"
    Glitch takes up to 16 entries from each DNS list. It skips addresses longer than 512 characters.

### Assign an IP address to a name

Under **Custom DNS records**, select **Add record**. Enter the name in the first field, for example `printer.example.org`, and its IP address in the second, for example `192.168.1.23`. Tap or click outside the field to save. <!-- view dns dns.add,dns dns.hosts,dns-windows dns.add,dns-windows dns.hosts -->

??? question "How do I remove a record?"
    On your phone, tap **Edit**, then **×**. On Windows, click the bin beside the record.

??? question "Why doesn’t my IP rule work when I visit a site by name?"
    By default, an IP rule only matches connections made to the address itself. If you visit a site by name, add a [domain rule](rule-domain.md). With Xray, you can set **Domain Strategy** to **IpIfNonMatch**. If no rule matches the name, Xray can look up its IP address to check for a match. Glitch warns that this can expose DNS queries.
