---
hide:
  - toc
---

# Which rules apply to a server?

=== "Android"

    Open **Settings**, turn on **Advanced settings** and open **Routing**.

    ### Limit a group to one provider

    Select **My rules** or a [group you created](profiles.md) and turn it on. Under **Applies to**, choose **Selected servers**. Clear all the ticks except the one beside your provider. To undo the restriction, choose **All servers**.

    ### Resolve a conflict

    For a site or IP address, the first applicable group with a matching rule wins. Hold the handle and drag the group you want above the other one.

    ### Check the result

    Choose **See what applies to a server**. To check another server, tap the name at the top, then choose a provider and server. Check the groups, the source of each DNS setting and **Everything else**.

=== "Windows"

    In **Settings** › **General**, turn on **Advanced settings**. Open the **Routing** tab.

    ### Limit a group to one provider

    Select **My rules** or a [group you created](profiles.md) and turn it on. Under **Applies to**, choose **Selected servers**. Clear all the ticks except the one beside your provider. To undo the restriction, choose **All servers**.

    ### Resolve a conflict

    For a site or IP address, the first applicable group with a matching rule wins. Drag the handle to move the group you want above the other one.

    ### Check the result

    Choose **See what applies to a server**. To check another server, click **Change** at the top, then choose a provider and server. Check the groups, the source of each DNS setting and **Everything else**.

??? question "What changes under Auto?"
    When **Auto** chooses from several providers, a group must apply to all of them. Glitch marks groups it skips with **Not in force under the general Auto**. Choosing **This provider's Auto** changes your selection on Home and switches an active connection to that provider.

??? question "Do app rules follow the same order?"
    On Android, the first rule that names the app usually wins. A provider can exclude apps in **All through VPN** or add them to your list in **Selected only**.

    For a Windows process, **Block** wins over **Direct**, then **Proxy**, regardless of group order. [Compare rule types](rules.md).
