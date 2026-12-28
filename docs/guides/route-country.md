---
hide:
  - toc
---

# Bypass the VPN for sites in one country

Glitch checks a list of domains for some countries, such as Russia. For others it checks the domain ending, such as `.tr` for Turkey. Connections by IP address also bypass the VPN if the address belongs to the country you chose.

On Android TV, you can only [exclude whole apps](bypass-app.md#tv).

=== "Android"

    <!-- film route-country -->

    ### Start a new rule

    Open **Settings** › **Routing**. Make sure **All through VPN** is selected, then tap **Add rule**.

    ### Choose a country

    Tap **Country** and select a country such as *Russia*. Leave **Bypass VPN** selected.

    ### Save the exception

    Tap **Add**.

    ### Check the list

    The country should appear under **Bypass VPN**.

    <!-- /film -->

=== "Windows"

    <!-- film route-country-windows -->

    ### Start a new rule

    Open **Settings** › **Routing**. Make sure **All through VPN** is selected, then click **Add rule**.

    ### Choose a country

    Click **Country** and select a country such as *Russia*. Leave **Bypass VPN** selected.

    ### Save the exception

    Click **Add**.

    ### Check the list

    The country should appear under **Bypass VPN**.

    <!-- /film -->

??? question "Where’s the Add rule button?"
    If you don’t see it at the top, turn off **Advanced settings**. You’ll find the switch in **Settings** on your phone or **Settings** › **General** on Windows. Then go back to **Routing**.

??? question "Why does a site still use the VPN?"
    The domain may be missing from the country list. [Add the domain as a separate exception](bypass.md). If you see **IP only** below the country’s name, the rule applies by default only when you connect by IP address.

??? question "What if the country isn’t listed?"
    For a website, [add its domain](bypass.md). For connections by IP address, [create a `geoip` rule](rule-geoip.md) with the country code.

??? question "How do I remove the country?"
    Select **×** next to the country.

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
