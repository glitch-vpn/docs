---
hide:
  - toc
---

# Use the VPN for one site

Send the work portal and its subdomains through the VPN while other sites open directly. Start with an empty **Through VPN** list.

=== "Android"

    <!-- film only-site 0 3 6 8 -->

    ### Routing mode

    Open **Settings** › **Routing** and choose **Selected only**. Unmatched traffic now goes directly.

    ### Portal domain

    Choose **Add rule** › **Site**. Enter `work.example.com` without `https://` or a path.

    ### Apply the rule

    Leave **Through VPN** selected. Choose **Add**. If connected, select **Reconnect**.

    ### Check the list

    Find the portal in **Through VPN**. A sign-in page on another domain needs its own rule.

    <!-- /film -->

=== "Windows"

    <!-- film only-site-windows 0 3 6 8 -->

    ### Routing mode

    Open **Settings** › **Routing** and choose **Selected only**. Unmatched traffic now goes directly.

    ### Portal domain

    Choose **Add rule** › **Site**. Enter `work.example.com` without `https://` or a path.

    ### Apply the rule

    Leave **Through VPN** selected. Choose **Add**. If connected, select **Reconnect**.

    ### Check the list

    Find the portal in **Through VPN**. A sign-in page on another domain needs its own rule.

    <!-- /film -->

??? question "How do I switch back?"
    Choose **All through VPN** and reconnect. Glitch keeps a separate list for each mode.

??? question "Why does the entire browser use the VPN on Android?"
    Remove the browser from the app list if you only want site rules. With apps selected, Android limits the tunnel to those apps and their other connections use the VPN by default.

[Find another routing rule](routing.md)
