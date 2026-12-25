---
hide:
  - toc
---

# Bypass the VPN for a domain and its subdomains

A university library checks your campus IP. One `domain` rule covers the catalogue and login under the same domain.

=== "Android"

    <!-- film rule-domain 0 2 4 7 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by domain

    Choose **Add rule**. Keep `domain` and enter `library.example.org`.

    ### Action · Direct

    Under **Action**, choose **Direct**. Choose **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check that `library.example.org` goes directly. This includes `login.library.example.org` but leaves `mylibrary.example.org` alone.

    <!-- /film -->

=== "Windows"

    <!-- film rule-domain-windows 0 2 4 7 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by domain

    Choose **Add rule**. Keep `domain` and enter `library.example.org`.

    ### Action · Direct

    Under **Action**, choose **Direct**. Choose **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check that `library.example.org` goes directly. This includes `login.library.example.org` but leaves `mylibrary.example.org` alone.

    <!-- /film -->

??? question "One exception inside this domain?"
    Add a [full rule](rule-full.md) in the same group for that exact name.

[Find another routing rule](routing.md)
