---
hide:
  - toc
---

# Exclude an Android app in a rule group

Exclude one browser from the VPN. If you don’t need a [rule group](priority.md), use the [app list](bypass-app.md).

=== "Android"

    <!-- film rule-app 0 2 6 8 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**. Check that **Catch All** is set to **proxy**.

    ### Choose an installed app

    Choose **Add rule** › `app`, tap **Choose apps** and select *Chrome*.

    ### Exclude this browser

    Set **Action** to **Direct** and tap **Add**.

    ### Check the rule

    Look for `direct` beside *Chrome* or `com.android.chrome`. Site rules won’t affect this browser.

    <!-- /film -->

    ??? question "Does the rule say “Not supported in Proxy mode”?"
        In **Settings** › **Connection** › **Connection mode**, choose **VPN**.

??? question "Why can’t I choose Block or Server?"
    Android app rules can only include an app in the VPN or exclude it.

??? question "Why did the excluded app go offline on Android?"
    Android’s **Block connections without VPN** also blocks excluded apps. Check the [kill switch settings](kill-switch.md).

[Find another routing rule](routing.md)
