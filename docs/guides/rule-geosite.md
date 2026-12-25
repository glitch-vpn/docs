---
hide:
  - toc
---

# Block a list of domains

Use a category from `Geosite.dat` to block many related names at once. The example uses the list behind [Ads and trackers](block-ads.md).

=== "Android"

    <!-- film rule-geosite 0 2 5 8 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by geosite

    Choose **Add rule**. Select `geosite` and enter `category-ads-all`.

    ### Action · Block

    Under **Action**, choose **Block**. Select **Add**, then **Reconnect** if prompted.

    While the [geo files](profiles.md) download, Glitch connects without this rule. It reconnects automatically when the files are ready.

    ### Check the rule

    Check the category spelling and make sure there is no missing-file warning. A site outside this list needs a [separate rule](block-site.md).

    <!-- /film -->

=== "Windows"

    <!-- film rule-geosite-windows 0 2 5 8 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by geosite

    Choose **Add rule**. Select `geosite` and enter `category-ads-all`.

    ### Action · Block

    Under **Action**, choose **Block**. Select **Add**, then **Reconnect** if prompted.

    While the [geo files](profiles.md) download, Glitch connects without this rule. It reconnects automatically when the files are ready.

    ### Check the rule

    Check the category spelling and make sure there is no missing-file warning. A site outside this list needs a [separate rule](block-site.md).

    <!-- /film -->

??? question "Missing a list?"
    In your group, open **Geo files** and select the refresh icon beside the file you need. If the tag is still missing after the update, check which tags that file contains.

[Find another routing rule](routing.md)
