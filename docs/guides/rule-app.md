---
hide:
  - toc
---

# Bypass the VPN for an Android app

An Android `app` rule can exclude an entire browser from the VPN. Glitch’s site rules won’t apply in that browser. You can also [add an app exception](bypass-app.md) without turning on **Advanced settings**.

=== "Android"

    <!-- film rule-app -->

    ### Check the default route

    In **Settings**, turn on **Advanced settings**. Open **Routing**. To use the VPN for all apps except those you exclude, make sure **Catch All** is set to **proxy**. Tap **My rules** and scroll down to **Rules**.

    ### Choose an app

    Tap **Add rule** and select `app`. Tap **Choose apps** and pick a browser such as *Chrome*.

    ### Bypass the VPN for this browser

    Under **Action**, select **Direct** and tap **Add**.

    ### Check the rule

    In the table, `direct` next to *Chrome* means the browser bypasses the VPN. You may see the package name `com.android.chrome` in place of the browser’s name.

    <!-- /film -->

??? question "Why isn’t my Android app on the list?"
    Clear **Hide system apps** below the search box.

??? question "Why does my app say “Not supported in Proxy mode”?"
    Android needs a VPN connection to apply app rules. Open **Settings** › **Connection** › **Connection mode** and choose **VPN**.

??? question "Why can’t I choose Block or Server?"
    Android app rules can only include an app in the VPN or exclude it.

??? question "Why do I see a DNS warning?"
    The app’s DNS requests can bypass the VPN even when a rule sends the app through it. This can happen when **Catch All** is **direct** and **Enable FakeIp** is off. In **Routing**, check [**Enable FakeIp**](dns.md#advanced).

??? question "Why did my Android app lose internet access when I excluded it?"
    When **Block connections without VPN** is on, Android won’t let excluded apps go online. [Check your kill switch settings](kill-switch.md).

[Other routing rules](routing.md)
