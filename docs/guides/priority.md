---
hide:
  - toc
---

# Which rules apply to a server?

In advanced settings, rules are organized into groups. You’ll find exceptions you added in standard settings under **My rules**. Your provider may have a group of its own.

If a site still goes through the VPN, check whether the group with your exception applies to the server you’re using. Another group higher on the list may also have a rule for that site.

=== "Android"

    <!-- film priority -->

    ### Limit a group to one provider

    Open **Settings**, turn on **Advanced settings** and open **Routing**.

    Select **My rules** or [a group you created](profiles.md) and make sure it’s on. Under **Applies to**, choose **Selected servers**. Check the provider you want, clear any other check marks and close the panel. To use the group everywhere, select **All servers**.

    ### Change which group comes first

    For sites and IP addresses, Glitch checks the active groups from top to bottom and stops at the first match. To give your group priority, press and hold its row, then drag it above the other group.

    ### Check a server’s rules

    Tap **See what applies to a server**. To check another server, tap the name at the top, then select a provider and server. This won’t switch your connection. You’ll see which groups apply and where each DNS setting comes from. **Everything else** shows where traffic goes if no rule matches.

    <!-- /film -->

=== "Windows"

    <!-- film priority-windows -->

    ### Limit a group to one provider

    In **Settings** › **General**, turn on **Advanced settings**. Open the **Routing** tab.

    Select **My rules** or [a group you created](profiles.md) and make sure it’s on. Under **Applies to**, choose **Selected servers**. Check the provider you want, clear any other check marks and close the panel. To use the group everywhere, select **All servers**.

    ### Change which group comes first

    For sites and IP addresses, Glitch checks the active groups from top to bottom and stops at the first match. Use the handle to the left of the group name to drag your group above the other one.

    ### Check a server’s rules

    Click **See what applies to a server**. To check another server, click **Change** at the top, then select a provider and server. This won’t switch your connection. You’ll see which groups apply and where each DNS setting comes from. **Everything else** shows where traffic goes if no rule matches.

    <!-- /film -->

??? question "How do I change what happens when no rule matches?"
    Close the preview. Under **Catch All** above the group list, choose **direct** to bypass the VPN or **proxy** to use the server. <!-- view priority groups.default,priority-windows groups.default -->

??? question "Why are some groups skipped under Auto?"
    When **Auto** picks from several providers, a group must apply to all of them. Glitch marks the groups it skips with **Not in force under the general Auto**. If you see **This provider's Auto**, selecting it changes your choice on the home screen and switches an active connection to that provider.

??? question "Do app rules follow the same order?"
    On Android, usually yes. The first rule that names the app wins. A provider can exclude apps in **All through VPN**. In **Selected only**, a provider can add apps to your list but can’t remove one you chose to send through the VPN.

    On Windows, no. For process rules, **Block** wins over **Direct**, then **Proxy**, regardless of group order. [Compare rule types](routing.md#matchers).
