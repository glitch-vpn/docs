---
hide:
  - toc
---

# Use a chain of servers for one site

Choose two different servers from your list. The portal sees the IP address of the last server in the chain.

=== "Android"

    <!-- film route-chain 0 2 4 7 10 14 15 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Portal domain

    Choose **Add rule**, keep `domain` and enter your portal’s domain, for example `portal.example.org`.

    ### Start a chain

    Under **Action**, select **Server** › **Choose a server**, then **Chain**.

    ### First server

    On line 1 select **Choose a server**. Open *Example VPN* and choose *Germany*.

    ### Exit server

    On line 2 select **Choose a server**. Open *Example VPN* and choose *Netherlands*. Check the order and select **Done**.

    ### Apply the rule

    Select **Add**.

    ### Check the rule

    Check the order beside `portal.example.org`. *Germany* should come before *Netherlands*.

    <!-- /film -->

=== "Windows"

    <!-- film route-chain-windows 0 2 4 7 10 14 15 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Portal domain

    Choose **Add rule**, keep `domain` and enter your portal’s domain, for example `portal.example.org`.

    ### Start a chain

    Under **Action**, select **Server** › **Choose a server**, then **Chain**.

    ### First server

    On line 1 select **Change**. Open *Example VPN* and choose *Germany*.

    ### Exit server

    On line 2 select **Change**. Open *Example VPN* and choose *Netherlands*. Check the order and select **Done**.

    ### Apply the rule

    Select **Add**.

    ### Check the rule

    Check the order beside `portal.example.org`. *Germany* should come before *Netherlands*.

    <!-- /film -->

??? question "Can I add a third server?"
    Before **Done**, choose **Add server** and fill line 3. It becomes the exit. Pick distinct servers for every hop. **Auto** is available for a [single target](route-to-server.md) only.

??? question "What if one server is missing or unsupported?"
    The site won’t open. Edit the rule, replace the server and choose **Save**.

[Check the route in Routing Inspector](inspector.md).

[Find another routing rule](routing.md)
