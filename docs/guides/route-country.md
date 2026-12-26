---
hide:
  - toc
---

# Let local sites bypass the VPN by country

Glitch checks the site’s domain against a country list or a domain ending such as `.tr`. Matching sites bypass the VPN. If a site still uses the VPN, [add its domain](bypass.md).

=== "Android"

    <!-- film route-country 0 3 5 6 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule** in **All through VPN** mode.

    ### Choose a country

    Choose **Country**, then a country such as *Russia*. Keep **Bypass VPN** selected.

    ### Apply the rule

    Select **Add**.

    ### Check the list

    Find the country under **Bypass VPN**.

    <!-- /film -->

=== "Windows"

    <!-- film route-country-windows 0 3 5 6 pending -->

    ### Routing

    Open **Settings** › **Routing** and choose **Add rule** in **All through VPN** mode.

    ### Choose a country

    Choose **Country**, then a country such as *Russia*. Keep **Bypass VPN** selected.

    ### Apply the rule

    Select **Add**.

    ### Check the list

    Find the country under **Bypass VPN**.

    <!-- /film -->

??? question "No Add rule button at the top?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows.

??? question "What does IP only mean?"
    Only connections to the country’s IP addresses bypass the VPN. By default, sites opened by name won’t match. [Add the site’s domain](bypass.md).

??? question "How do I remove it?"
    Select **×** next to the entry.

[Find another routing rule](routing.md)
