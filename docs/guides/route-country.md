---
hide:
  - toc
---

# Let local sites bypass the VPN by country

Use this when several local services need your usual connection. Choose the country of the services. Your VPN server stays the same.

=== "Android"

    <!-- film route-country 0 3 5 7 -->

    ### Routing

    Open **Settings** › **Routing**. With **All through VPN** selected, choose **Add rule**.

    ### Choose a country

    Choose **Country**, then a country from the list, for example *Russia*. Leave **Bypass VPN** selected.

    ### Apply the rule

    Select **Add**, then **Reconnect** if prompted.

    While the [geo files](profiles.md) download, Glitch connects without this rule. It reconnects automatically when the files are ready.

    ### Check the list

    Find the country in **Bypass VPN**. The rule uses both the country’s address ranges and its list of domains when available.

    <!-- /film -->

=== "Windows"

    <!-- film route-country-windows 0 3 5 7 -->

    ### Routing

    Open **Settings** › **Routing**. With **All through VPN** selected, choose **Add rule**.

    ### Choose a country

    Choose **Country**, then a country from the list, for example *Russia*. Leave **Bypass VPN** selected.

    ### Apply the rule

    Select **Add**, then **Reconnect** if prompted.

    While the [geo files](profiles.md) download, Glitch connects without this rule. It reconnects automatically when the files are ready.

    ### Check the list

    Find the country in **Bypass VPN**. The rule uses both the country’s address ranges and its list of domains when available.

    <!-- /film -->

??? question "What does IP only mean?"
    **IP only** means the site list has no matching category. A local site hosted abroad may still use the VPN. [Add its domain](bypass.md) to cover it explicitly. For a country outside the picker, try an [address list](rule-geoip.md).

??? question "How do I remove it?"
    Select **×** next to the entry and reconnect.

[Find another routing rule](routing.md)
