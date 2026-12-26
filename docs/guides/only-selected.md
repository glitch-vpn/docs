---
hide:
  - toc
---

# Use the VPN only for the apps you choose

Apps you leave out connect directly by default. For just one website, [select the site](only-site.md).

=== "Android"

    <!-- film only-selected 0 3 6 7 pending -->

    ### Routing mode

    In **Settings** › **Routing**, choose **Selected only**.

    ### Pick apps

    Choose **Add rule** › **App**, tick *Chrome* and keep **Through VPN** selected.

    ### Save the list

    Choose **Add 1**.

    ### Check the list

    Check that *Chrome* appears under **Through VPN**.

    <!-- /film -->

    ??? question "Does the rule say “Not supported in Proxy mode”?"
        In **Settings** › **Connection** › **Connection mode**, choose **VPN**.

=== "Windows"

    <!-- film only-selected-windows 0 3 6 7 pending -->

    ### Routing mode

    In **Settings** › **Routing**, choose **Selected only**.

    ### Pick apps

    Choose **Add rule** › **App**, tick *Microsoft Edge* and keep **Through VPN** selected.

    ### Save the list

    Choose **Add 1**.

    ### Check the list

    Find `msedge.exe` under **Through VPN**.

    <!-- /film -->

=== "Android TV"

    <!-- film only-selected-tv 0 4 6 -->

    ### Routing mode

    Open **Settings**, move to **Routing**, press Right and under **Routing mode** choose **Selected only**.

    ### Choose apps

    Open **Split tunneling**. Tick each app with OK, for example *Chrome*. **Through VPN** is already selected on the left.

    ### Check the list

    Check the tick beside *Chrome*, then press Back.

    <!-- /film -->

??? question "Can’t find Selected only?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows.

??? question "How do I switch back?"
    Choose **All through VPN**. The rules stay saved. [Other groups](priority.md) can still affect the route.

??? question "Can a site rule also affect another Android app?"
    No. Android sends only the selected apps through the VPN. A [provider’s rules](priority.md) can add apps to the list.

??? question "Missing Windows program?"
    Select **Browse…** and choose its `.exe` file. Glitch matches the filename in any folder.

[Find another routing rule](routing.md)
