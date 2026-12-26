---
hide:
  - toc
---

# Choose a server for one site

Keep your usual server on Home and send a video site and its subdomains through a different server. For two or three servers in sequence, [build a chain](route-chain.md).

=== "Android"

    <!-- film route-to-server 0 3 5 9 10 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings**, then open **Routing** › **My rules**.

    ### Site name

    Select **Add rule**. Leave the type as `domain` and enter the site’s name, for example `video.example.com`.

    ### Destination

    Under **Action** select **Server**, then **Choose a server**. Choose your provider and a server, here *Example VPN* and *Netherlands*.

    ??? question "Can I use Auto?"
        If the provider has several servers, open the provider and choose **Auto** above the list. Glitch will choose among those servers.

    ### Save

    Select **Add**.

    ### Check the destination

    Check the server beside the domain, for example *Netherlands* beside `video.example.com`.

    <!-- /film -->

=== "Windows"

    <!-- film route-to-server-windows 0 3 5 9 10 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings**, then open **Routing** › **My rules**.

    ### Site name

    Select **Add rule**. Leave the type as `domain` and enter the site’s name, for example `video.example.com`.

    ### Destination

    Under **Action** select **Server**, then **Choose a server**. Choose your provider and a server, here *Example VPN* and *Netherlands*.

    ??? question "Can I use Auto?"
        If the provider has several servers, open the provider and choose **Auto** above the list. Glitch will choose among those servers.

    ### Save

    Select **Add**.

    ### Check the destination

    Check the server beside the domain, for example *Netherlands* beside `video.example.com`.

    <!-- /film -->

??? question "What if the server disappears?"
    The site won’t open. Edit the rule, choose another server and select **Save**.

[Find another routing rule](routing.md)
