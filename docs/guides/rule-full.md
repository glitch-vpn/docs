---
hide:
  - toc
---

# Create a rule for one exact hostname

A `full` rule matches exactly the hostname you enter. To use the VPN for the catalogue while the rest of the library site opens directly, add this rule to the same group as the library’s domain rule.

=== "Android"

    <!-- film rule-full -->

    ### Open your rules

    In **Settings**, turn on **Advanced settings**. Open **Routing**, tap **My rules** and scroll down to **Rules**.

    ### Enter the exact hostname

    Tap **Add rule**. Select `full`. For `https://catalog.library.example.org/books`, enter `catalog.library.example.org`.

    ### Choose what to do with this hostname

    Under **Action**, leave **Proxy** selected to use the VPN for the catalogue. Choose **Direct** to bypass the VPN or **Block** to block access. Tap **Add**.

    ### Check the rule

    In the table, look for `proxy` next to `catalog.library.example.org` if you chose the VPN, `direct` to bypass it or `reject` to block access. The rule leaves both `library.example.org` and `img.catalog.library.example.org` unchanged.

    <!-- /film -->

=== "Windows"

    <!-- film rule-full-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Enter the exact hostname

    Click **Add rule**. Select `full`. For `https://catalog.library.example.org/books`, enter `catalog.library.example.org`.

    ### Choose what to do with this hostname

    Under **Action**, leave **Proxy** selected to use the VPN for the catalogue. Choose **Direct** to bypass the VPN or **Block** to block access. Click **Add**.

    ### Check the rule

    In the table, look for `proxy` next to `catalog.library.example.org` if you chose the VPN, `direct` to bypass it or `reject` to block access. The rule leaves both `library.example.org` and `img.catalog.library.example.org` unchanged.

    <!-- /film -->

??? question "How do I exclude subdomains too?"
    Use a [`domain` rule](rule-domain.md) with **Direct**.

??? question "Can I match just one page?"
    No. Glitch checks only the hostname. Pages such as `/books` and `/music` on that host share the same route.

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
