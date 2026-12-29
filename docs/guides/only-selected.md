---
hide:
  - toc
---

# Use the VPN only for the apps you choose

You can use the VPN in one browser and let other apps connect directly by default. If you only need the VPN for one site, [add its domain](only-site.md).

=== "Android"

    <!-- film only-selected -->

    ### Switch routing modes

    Open **Settings** › **Routing** and select **Selected only**.

    ### Choose an app

    Tap **Add rule** › **App**. Check the box next to an app such as *Chrome*. Leave **Through VPN** selected.

    ### Save your selection

    Tap **Add 1**. If you picked more than one app, the number on the button shows how many you selected.

    ### Check the list

    You should see *Chrome* under **Through VPN**.

    <!-- /film -->

    ??? question "Why does Glitch say “Not supported in Proxy mode”?"
        Android needs a VPN connection to apply app rules. Open **Settings** › **Connection** › **Connection mode** and choose **VPN**.

=== "Windows"

    <!-- film only-selected-windows -->

    ### Switch routing modes

    Open **Settings** › **Routing** and select **Selected only**.

    ### Choose an app

    Click **Add rule** › **App**. Check the box next to an app such as *Microsoft Edge*. Leave **Through VPN** selected.

    ### Save your selection

    Click **Add 1**. If you picked more than one app, the number on the button shows how many you selected.

    ### Check the list

    Look for the filename under **Through VPN**. For Microsoft Edge, it’s `msedge.exe`.

    <!-- /film -->

=== "Android TV"

    <!-- film only-selected-tv -->

    ### Switch routing modes { #tv }

    Open **Settings**, highlight **Routing** and press Right on your remote. Open **Routing mode** and choose **Selected only**.

    ### Choose an app

    Open **Split tunneling**. Highlight an app such as *Chrome* and press OK. With **Through VPN** selected on the left, Chrome uses the VPN for every site you visit.

    ### Check your selection

    Look for a check mark next to *Chrome*, then press Back on your remote to apply the change.

    <!-- /film -->

??? question "Why isn’t my Android app on the list?"
    Clear **Hide system apps** below the search box on your phone or to the left of the list on your TV.

??? question "Where’s the Selected only mode?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows. Then go back to **Routing**.

??? question "Why does the same site use the VPN in one Android browser but not another?"
    Once you choose an installed app for the VPN, apps outside the list connect directly. Add the other browser to **Through VPN** too. [Your provider](priority.md) can also choose apps for the VPN.

??? question "Can my internet provider see which sites the selected apps visit?"
    It can if FakeIp is off and the apps’ DNS requests bypass the VPN. On a phone or Windows, turn on **Advanced settings** and [check Enable FakeIp under Routing](dns.md#advanced).

??? question "What if my Windows program isn’t listed?"
    Start the program and click **Running**, or click **Browse…** and choose its `.exe` file. The rule applies to every program with that filename, in any folder.

??? question "How do I use the VPN for everything again?"
    Select **All through VPN** under **Routing**. On TV, you’ll find it under **Routing** › **Routing mode**. On your phone and on Windows, Glitch hides the **Through VPN** list but keeps your rules. Select **Selected only** to see the list again. If a site or app still connects directly, [check which rules apply](priority.md).

## VPN failed to start on Android { #apps }

Try connecting again. In **Selected only** mode, Android checks which apps on your list and your provider’s list are installed. Glitch skips missing apps. If Android can’t check even one app, Glitch won’t start the VPN.

[Other routing rules](routing.md)
