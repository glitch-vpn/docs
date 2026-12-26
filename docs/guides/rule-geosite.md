---
hide:
  - toc
---

# Block a list of domains

Block a category of domains from `Geosite.dat`. This example uses the same list as [Ads and trackers](block-ads.md).

=== "Android"

    <!-- film rule-geosite 0 2 5 7 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by geosite

    Choose **Add rule**. Select `geosite` and enter `category-ads-all`.

    ### Action · Block

    Under **Action**, choose **Block**, then select **Add**.

    ### Check the rule

    Look for `reject` beside `category-ads-all`.

    <!-- /film -->

=== "Windows"

    <!-- film rule-geosite-windows 0 2 5 7 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by geosite

    Choose **Add rule**. Select `geosite` and enter `category-ads-all`.

    ### Action · Block

    Under **Action**, choose **Block**, then select **Add**.

    ### Check the rule

    Look for `reject` beside `category-ads-all`.

    <!-- /film -->

??? question "Category not found in the geosite file?"
    Check the spelling, then open **Geo files** in your group and press the refresh arrow beside **Geosite.dat**. If the category is still missing, use one in the file or [block the site separately](block-site.md).

[Find another routing rule](routing.md)
