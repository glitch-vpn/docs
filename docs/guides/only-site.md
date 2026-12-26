---
hide:
  - toc
---

# Use the VPN for one site

Send your work portal and its subdomains through the VPN. Other sites open directly by default.

=== "Android"

    <!-- film only-site 0 3 6 7 pending -->

    ### Routing mode

    In **Settings** › **Routing**, choose **Selected only**.

    ### Portal domain

    Choose **Add rule** › **Site**. Enter your portal’s domain, for example `work.example.com`, without `https://` or a path.

    ### Apply the rule

    Keep **Through VPN** selected and choose **Add**.

    ### Check the list

    Find the domain under **Through VPN** and open the portal. If sign-in takes you to another domain, add that domain too.

    <!-- /film -->

=== "Windows"

    <!-- film only-site-windows 0 3 6 7 pending -->

    ### Routing mode

    In **Settings** › **Routing**, choose **Selected only**.

    ### Portal domain

    Choose **Add rule** › **Site**. Enter your portal’s domain, for example `work.example.com`, without `https://` or a path.

    ### Apply the rule

    Keep **Through VPN** selected and choose **Add**.

    ### Check the list

    Find the domain under **Through VPN** and open the portal. If sign-in takes you to another domain, add that domain too.

    <!-- /film -->

??? question "Can’t find Selected only?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows.

??? question "How do I switch back?"
    Choose **All through VPN**. The rules stay saved. [Other groups](priority.md) can still affect the route.

??? question "Why does the entire browser use the VPN on Android?"
    Remove all apps from **Through VPN** to use site rules in every browser. With apps selected, Android limits the tunnel to those apps and their other connections use the VPN by default.

[Find another routing rule](routing.md)
