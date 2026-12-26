---
hide:
  - toc
---

# Bypass the VPN for a country’s IP ranges

Use `geoip` for connections to a country’s IP addresses. By default, sites you open by name won’t match. For those, use a [country rule](route-country.md) or [add a domain](bypass.md).

=== "Android"

    <!-- film rule-geoip 0 2 5 7 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by geoip

    Choose **Add rule**, select `geoip` and enter the country code, for example `de` for Germany.

    ### Action · Direct

    Under **Action**, choose **Direct**, then select **Add**.

    ### Check the rule

    Look for `direct` beside `de`.

    <!-- /film -->

=== "Windows"

    <!-- film rule-geoip-windows 0 2 5 7 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by geoip

    Choose **Add rule**, select `geoip` and enter the country code, for example `de` for Germany.

    ### Action · Direct

    Under **Action**, choose **Direct**, then select **Add**.

    ### Check the rule

    Look for `direct` beside `de`.

    <!-- /film -->

??? question "Country not found in the geoip file?"
    Check the country code. In your group, open **Geo files** and press the refresh arrow beside **Geoip.dat**.

[Find another routing rule](routing.md)
