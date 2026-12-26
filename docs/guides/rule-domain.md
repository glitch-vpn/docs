---
hide:
  - toc
---

# Bypass the VPN for a domain and its subdomains

A university library checks your campus IP. One `domain` rule covers the catalogue and login under the same domain.

=== "Android"

    <!-- film rule-domain 0 2 4 6 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by domain

    Choose **Add rule**, keep `domain` and enter the library’s domain, for example `library.example.org`.

    ### Action · Direct

    Under **Action**, choose **Direct**, then select **Add**.

    ### Check the rule

    Look for `direct` beside `library.example.org`. The rule covers `login.library.example.org` but leaves `mylibrary.example.org` alone.

    <!-- /film -->

=== "Windows"

    <!-- film rule-domain-windows 0 2 4 6 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by domain

    Choose **Add rule**, keep `domain` and enter the library’s domain, for example `library.example.org`.

    ### Action · Direct

    Under **Action**, choose **Direct**, then select **Add**.

    ### Check the rule

    Look for `direct` beside `library.example.org`. The rule covers `login.library.example.org` but leaves `mylibrary.example.org` alone.

    <!-- /film -->

??? question "One exception inside this domain?"
    Add a [full rule](rule-full.md) in the same group for that exact name.

[Find another routing rule](routing.md)
