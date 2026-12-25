---
hide:
  - toc
---

# Use the VPN only for the apps you choose

Use the VPN for one browser or TV app. To use it for just one website, [select a site instead](only-site.md).

=== "Android"

    <!-- film only-selected 0 3 6 8 -->

    ### Routing mode

    Open **Settings** › **Routing** and choose **Selected only**. Unmatched traffic now goes directly.

    ### Pick apps

    Choose **Add rule** › **App**. Tick *Chrome* and keep **Through VPN** selected.

    ### Save the list

    Choose **Add 1**. The number follows your selection. If connected, select **Reconnect**.

    ### Check the list

    Check that *Chrome* appears under **Through VPN**.

    <!-- /film -->

=== "Windows"

    <!-- film only-selected-windows 0 3 6 8 -->

    ### Routing mode

    Open **Settings** › **Routing** and choose **Selected only**. Unmatched traffic now goes directly.

    ### Pick apps

    Choose **Add rule** › **App**. Tick *Microsoft Edge* and keep **Through VPN** selected.

    ### Save the list

    Choose **Add 1**. The number follows your selection. If connected, select **Reconnect**.

    ### Check the list

    Check that *Microsoft Edge* appears under **Through VPN**.

    <!-- /film -->

=== "Android TV"

    <!-- film only-selected-tv 0 4 6 -->

    ### Routing mode

    Open **Settings**, then **Routing**. Under **Routing mode** choose **Selected only**.

    ### Choose apps

    Open **Split tunneling**. Tick each app with OK, for example *Chrome*. **Through VPN** is already selected on the left.

    ### Check the count

    Press Back. Check the app count and reconnect if the VPN is running.

    <!-- /film -->

??? question "How do I switch back?"
    Choose **All through VPN** and reconnect. Glitch keeps a separate list for each mode.

??? question "Can a site rule also affect another Android app?"
    With apps selected in this mode, Android sends only those apps into the tunnel. A site rule cannot bring in traffic from an unselected app.

??? question "Missing Windows program?"
    Select **Browse…** and choose its `.exe` file.

[Find another routing rule](routing.md)
