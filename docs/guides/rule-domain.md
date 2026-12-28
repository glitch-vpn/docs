---
hide:
  - toc
---

# Bypass the VPN for a domain and its subdomains

With the VPN on, your library’s website may not recognize that you’re on the campus network. One `domain` rule lets the site and all its subdomains, including the catalogue and sign-in page, bypass the VPN.

=== "Android"

    <!-- film rule-domain -->

    ### Open your rules

    In **Settings**, turn on **Advanced settings**. Open **Routing**, tap **My rules** and scroll down to **Rules**.

    ### Enter the library’s domain

    Tap **Add rule**. Leave the type set to `domain` and enter the library’s domain, for example `library.example.org`.

    ### Bypass the VPN

    Under **Action**, select **Direct** and tap **Add**.

    ### Check the rule

    In the table, `direct` next to `library.example.org` means the site bypasses the VPN. The rule also covers `login.library.example.org`. It leaves `mylibrary.example.org` unchanged.

    <!-- /film -->

=== "Windows"

    <!-- film rule-domain-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Enter the library’s domain

    Click **Add rule**. Leave the type set to `domain` and enter the library’s domain, for example `library.example.org`.

    ### Bypass the VPN

    Under **Action**, select **Direct** and click **Add**.

    ### Check the rule

    In the table, `direct` next to `library.example.org` means the site bypasses the VPN. The rule also covers `login.library.example.org`. It leaves `mylibrary.example.org` unchanged.

    <!-- /film -->

??? question "How do I keep just the catalogue on the VPN?"
    In the same group, add a [`full` rule](rule-full.md) for `catalog.library.example.org` and choose **Proxy**. The exact match takes priority for the catalogue.

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
