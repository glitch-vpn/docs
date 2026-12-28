---
hide:
  - toc
---

# Block ads and trackers

Glitch blocks connections to known ad and tracking domains. You may still see ads that load from the same domain as the page itself.

=== "Android"

    <!-- film block-ads -->

    ### Find the blocking options

    Open **Settings** › **Routing**. Look for **Block** below the list of rules.

    ### Turn on ad blocking

    Turn on **Ads and trackers**.

    ### Reload the page

    Make sure the switch is on. In a browser that uses the VPN, reload a page where you saw ads.

    <!-- /film -->

=== "Windows"

    <!-- film block-ads-windows -->

    ### Find the blocking options

    Open **Settings** › **Routing**. Look for **Block** below the list of rules.

    ### Turn on ad blocking

    Turn on **Ads and trackers**.

    ### Reload the page

    Make sure the switch is on. In a browser that uses the VPN, reload a page where you saw ads.

    <!-- /film -->

=== "Android TV"

    <!-- film block-ads-tv -->

    ### Open routing settings { #tv }

    Open **Settings**, highlight **Routing** and press Right on your remote.

    ### Turn on ad blocking

    Move down to **Ads and trackers**. If the switch is off, press OK.

    ### Reopen the app

    Make sure the switch is on, then go back to the app where you saw the ads.

    <!-- /film -->

??? question "Where’s the Ads and trackers switch?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows. Then go back to **Routing**.

??? question "What does “Geo file missing” mean?"
    Your custom **Geosite.dat** has no list of ad domains. Switching back to the built-in file also affects groups without their own file address.

    To use the built-in list, turn on **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows.

    Open **Routing** › **My rules** › **Geo files**. Clear the address under **Geosite.dat**, then move to the other field to save the change. Select the refresh arrow next to **Geosite.dat**. When the [file finishes downloading](profiles.md#geo-files), you’ll see its date and size. <!-- view block-ads geo.refresh,block-ads-windows geo.refresh -->

??? question "What if part of a page stops working?"
    Turn off **Ads and trackers** and reload the page.

[Other routing rules](routing.md)
