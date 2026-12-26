---
hide:
  - toc
---

# Route one exact hostname

To send just the catalogue through the VPN, add a `full` rule in the same group as the [library’s domain rule](rule-domain.md). The exact name takes priority.

=== "Android"

    <!-- film rule-full 0 2 5 6 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by full

    Choose **Add rule**. Select `full` and enter `catalog.library.example.org`.

    ### Action · Proxy

    Under **Action**, keep **Proxy** selected, then select **Add**.

    ### Check the rule

    Check for `proxy` beside the complete name. Neither `library.example.org` nor `img.catalog.library.example.org` matches this exact name.

    <!-- /film -->

=== "Windows"

    <!-- film rule-full-windows 0 2 5 6 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by full

    Choose **Add rule**. Select `full` and enter `catalog.library.example.org`.

    ### Action · Proxy

    Under **Action**, keep **Proxy** selected, then select **Add**.

    ### Check the rule

    Check for `proxy` beside the complete name. Neither `library.example.org` nor `img.catalog.library.example.org` matches this exact name.

    <!-- /film -->

??? question "Can I match just one page?"
    The rule matches the host. Paths such as `/books` and `/music` on that host share the same route.

[Find another routing rule](routing.md)
