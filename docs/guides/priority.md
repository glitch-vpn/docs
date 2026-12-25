---
hide:
  - toc
---

# Which rules apply to a server?

=== "Android"

    Open **Settings**, turn on **Advanced settings** and open **Routing**.

    ### Limit a group to one provider

    Select a group you created and turn it on. In **Applies to** choose **Selected servers**. Tick just the provider you want. An empty selection matches nothing. Select **All servers** to remove the restriction.

    ### Resolve a conflict

    Suppose one group bypasses the VPN for a domain and another blocks it. For a site or IP address, the first applicable group with a matching rule wins. Hold the handle and drag the group you want above the other one.

    ### Check the result

    Open **See what applies to a server** and select the server. Check the groups, the source of each DNS setting and **Everything else**. Return to **Routing** and set **Catch All** to **proxy** for the VPN or **direct** to bypass it for unmatched traffic. Reconnect and [check the request](inspector.md).

=== "Windows"

    In **Settings** › **General**, turn on **Advanced settings**. Open the **Routing** tab.

    ### Limit a group to one provider

    Select a group you created and turn it on. In **Applies to** choose **Selected servers**. Tick just the provider you want. An empty selection matches nothing. Select **All servers** to remove the restriction.

    ### Resolve a conflict

    Suppose one group bypasses the VPN for a domain and another blocks it. For a site or IP address, the first applicable group with a matching rule wins. Drag the handle to move the group you want above the other one.

    ### Check the result

    Open **See what applies to a server** and select the server. Check the groups, the source of each DNS setting and **Everything else**. Return to **Routing** and set **Catch All** to **proxy** for the VPN or **direct** to bypass it for unmatched traffic. Reconnect and [check the request](inspector.md).

??? question "What changes under Auto?"
    A group must cover every provider in the active pool. Compare **Auto** across providers with **Auto** inside one provider in the preview. A provider’s own group only covers its servers.

??? question "Do app rules follow the same order?"
    Android takes the first rule that names the app. For a Windows process, **Block** wins over **Direct**, then **Proxy**, regardless of group order. [Compare rule types](rules.md).
