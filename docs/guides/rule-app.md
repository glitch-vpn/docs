---
hide:
  - toc
---

# Exclude an Android app in a rule group

Keep one browser outside the VPN for the servers covered by this group. For a simple exception use [the app list](bypass-app.md).

=== "Android"

    <!-- film rule-app 0 2 6 9 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open. Use VPN mode with **Catch All** set to **proxy**.

    ### Choose an installed app

    Choose **Add rule** › `app`. Tap **Choose apps** and select *Chrome*. The picker returns to the rule.

    ### Exclude this browser

    Set **Action** to **Direct**, tap **Add** and, if connected, **Reconnect**.

    ### Check the rule

    Check for *Chrome* or its package `com.android.chrome`. Android keeps this app outside the tunnel, so site rules inside the tunnel cannot reroute it.

    <!-- /film -->

??? question "Why can’t I choose Block or Server?"
    Android chooses which apps enter the tunnel. With **direct** as the default, use **Proxy** for the apps you want inside it. These rules require VPN mode. On Windows use [process](rule-process.md).

??? question "Why did the excluded app go offline on Android?"
    Android’s **Block connections without VPN** also blocks excluded apps. Check the [kill switch settings](kill-switch.md).

[Find another routing rule](routing.md)
