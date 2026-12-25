---
hide:
  - toc
---

# Bypass the VPN for a country’s IP ranges

To reach German services directly, match addresses listed under `de` in `Geoip.dat`. The country of the address can differ from the site’s language or domain ending.

=== "Android"

    <!-- film rule-geoip 0 2 5 8 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by geoip

    Choose **Add rule**. Select `geoip` and enter `de`.

    ### Action · Direct

    Under **Action**, choose **Direct**. Select **Add**, then **Reconnect** if prompted.

    While the [geo files](profiles.md) download, Glitch connects without this rule. It reconnects automatically when the files are ready.

    ### Check the rule

    Check for `de` and the direct action. A `.de` site hosted on an address outside the list won’t match this rule.

    <!-- /film -->

=== "Windows"

    <!-- film rule-geoip-windows 0 2 5 8 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by geoip

    Choose **Add rule**. Select `geoip` and enter `de`.

    ### Action · Direct

    Under **Action**, choose **Direct**. Select **Add**, then **Reconnect** if prompted.

    While the [geo files](profiles.md) download, Glitch connects without this rule. It reconnects automatically when the files are ready.

    ### Check the rule

    Check for `de` and the direct action. A `.de` site hosted on an address outside the list won’t match this rule.

    <!-- /film -->

??? question "Missing a list?"
    In your group, open **Geo files** and select the refresh icon beside the file you need. If the tag is still missing after the update, check which tags that file contains.

??? question "Need both domains and addresses?"
    Use the [country preset](route-country.md) if your country is listed.

[Find another routing rule](routing.md)
