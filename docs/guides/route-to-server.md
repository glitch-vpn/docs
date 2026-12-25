---
hide:
  - toc
---

# Choose a server for one site

Keep your usual server on Home and send a video site and its subdomains through a different server. For two or three servers in sequence, [build a chain](route-chain.md).

=== "Android"

    <!-- film route-to-server 0 3 5 9 11 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings**, then open **Routing**. Choose **My rules** if another group is open.

    ### Site name

    Select **Add rule**. Leave the type as `domain` and enter the site’s name, for example `video.example.com`.

    ### Destination

    Under **Action** select **Server**, then **Choose a server**. Choose your provider and a server, here *Example VPN* and *Netherlands*.

    ??? question "Can I use Auto?"
        Yes. Choose **Auto** inside the provider to use its server pool.

    ### Save

    Select **Add**. If the VPN is on, select **Reconnect**.

    ### Check the destination

    Check the server beside the site in your rule. Other traffic still follows its own rules.

    <!-- /film -->

=== "Windows"

    <!-- film route-to-server-windows 0 3 5 9 11 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings**, then open **Routing**. Choose **My rules** if another group is open.

    ### Site name

    Select **Add rule**. Leave the type as `domain` and enter the site’s name, for example `video.example.com`.

    ### Destination

    Under **Action** select **Server**, then **Choose a server**. Choose your provider and a server, here *Example VPN* and *Netherlands*.

    ??? question "Can I use Auto?"
        Yes. Choose **Auto** inside the provider to use its server pool.

    ### Save

    Select **Add**. If the VPN is on, select **Reconnect**.

    ### Check the destination

    Check the server beside the site in your rule. Other traffic still follows its own rules.

    <!-- /film -->

??? question "What if the server disappears?"
    Glitch blocks matching traffic when the target is missing. Edit the rule, choose another server, save and reconnect. You can also assign a server to an address range. Apps and processes have no **Server** action.

[Find another routing rule](routing.md)
