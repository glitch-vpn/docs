---
hide:
  - toc
---

# Block a category of sites

A `geosite` rule can block a whole category of domains from `Geosite.dat`. This example uses `category-ads-all`, the same list as the [Ads and trackers switch](block-ads.md).

=== "Android"

    <!-- film rule-geosite -->

    ### Open your rules

    In **Settings**, turn on **Advanced settings**. Open **Routing**, tap **My rules** and scroll down to **Rules**.

    ### Enter the category

    Tap **Add rule**. Select `geosite` and enter the category name, for example `category-ads-all`.

    ### Block the domains on the list

    Under **Action**, select **Block** and tap **Add**.

    ### Check the rule

    In the table, `reject` next to `category-ads-all` means Glitch blocks connections to domains in that category.

    <!-- /film -->

=== "Windows"

    <!-- film rule-geosite-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Enter the category

    Click **Add rule**. Select `geosite` and enter the category name, for example `category-ads-all`.

    ### Block the domains on the list

    Under **Action**, select **Block** and click **Add**.

    ### Check the rule

    In the table, `reject` next to `category-ads-all` means Glitch blocks connections to domains in that category.

    <!-- /film -->

??? question "Where can I find category names?"
    For the built-in **Geosite.dat**, use a filename from the [v2fly list](https://github.com/v2fly/domain-list-community/tree/master/data). For example, enter `category-games` for gaming sites. If you use a custom **Geosite.dat**, the names may differ.

??? question "Category not found in the geosite file"
    Check the spelling of the category name. Under **My rules**, open **Geo files** and select the refresh arrow next to **Geosite.dat**. If the file still doesn’t contain that category, [block the site separately](block-site.md).

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
