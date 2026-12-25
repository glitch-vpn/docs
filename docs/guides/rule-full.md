---
hide:
  - toc
---

# Route one exact hostname

Start with a [direct rule for the library domain](rule-domain.md). Make one exception so the catalogue still uses the VPN. In the same group, `full` takes precedence over `domain`.

=== "Android"

    <!-- film rule-full 0 2 5 7 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by full

    Choose **Add rule**. Select `full` and enter `catalog.library.example.org`.

    ### Action · Proxy

    Under **Action**, keep **Proxy**. Choose **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check the complete name and the VPN action. Neither `library.example.org` nor `img.catalog.library.example.org` matches this exact name.

    <!-- /film -->

=== "Windows"

    <!-- film rule-full-windows 0 2 5 7 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by full

    Choose **Add rule**. Select `full` and enter `catalog.library.example.org`.

    ### Action · Proxy

    Under **Action**, keep **Proxy**. Choose **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check the complete name and the VPN action. Neither `library.example.org` nor `img.catalog.library.example.org` matches this exact name.

    <!-- /film -->

??? question "Can I match just one page?"
    The rule matches the host. Paths such as `/books` and `/music` on that host share the same route.

[Find another routing rule](routing.md)
