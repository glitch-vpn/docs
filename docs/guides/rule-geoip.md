---
hide:
  - toc
---

# Bypass the VPN for a country’s IP ranges

Glitch checks the IP address against the country’s networks in `Geoip.dat`. By default, a `geoip` rule won’t match sites you open by name. For those, [choose a country](route-country.md) or [add the domain](bypass.md).

=== "Android"

    <!-- film rule-geoip -->

    ### Open your rules

    In **Settings**, turn on **Advanced settings**. Open **Routing**, tap **My rules** and scroll down to **Rules**.

    ### Enter the country code

    Tap **Add rule**. Select `geoip` and enter the two-letter country code, such as `de` for Germany.

    ### Bypass the VPN for these addresses

    Under **Action**, select **Direct** and tap **Add**.

    ### Check the rule

    Look for `direct` next to `de` in the table. Connections to the German IP addresses in the file will bypass the VPN.

    <!-- /film -->

=== "Windows"

    <!-- film rule-geoip-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Enter the country code

    Click **Add rule**. Select `geoip` and enter the two-letter country code, such as `de` for Germany.

    ### Bypass the VPN for these addresses

    Under **Action**, select **Direct** and click **Add**.

    ### Check the rule

    Look for `direct` next to `de` in the table. Connections to the German IP addresses in the file will bypass the VPN.

    <!-- /film -->

??? question "Country not found in the geoip file"
    Check the country code. Under **My rules**, open **Geo files** and select the refresh arrow next to **Geoip.dat**. If the country is still missing, [add the IP address or range separately](route-address.md).

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
