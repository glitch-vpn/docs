---
hide:
  - toc
---

# Use a chain of servers for one site

Reach a work portal through a nearby server and then a specific exit. The portal sees the last server’s address. Each hop can add delay.

=== "Android"

    <!-- film route-chain 0 2 4 7 10 14 16 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Portal domain

    Choose **Add rule**. Leave `domain` selected and enter `portal.example.org`.

    ### Start a chain

    Under **Action**, select **Server** › **Choose a server**, then **Chain**.

    ### First server

    On line 1 select **Choose a server**. Open *Example VPN* and choose *Germany*. This is the first hop.

    ### Exit server

    On line 2 select **Choose a server**. Open *Example VPN* and choose *Netherlands*. Check the order and select **Done**.

    ### Apply the rule

    Select **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check the chain beside `portal.example.org`: line 1 is the first hop, line 2 the exit. Other sites keep their usual routes.

    <!-- /film -->

=== "Windows"

    <!-- film route-chain-windows 0 2 4 7 10 14 16 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Portal domain

    Choose **Add rule**. Leave `domain` selected and enter `portal.example.org`.

    ### Start a chain

    Under **Action**, select **Server** › **Choose a server**, then **Chain**.

    ### First server

    On line 1 select **Change**. Open *Example VPN* and choose *Germany*. This is the first hop.

    ### Exit server

    On line 2 select **Change**. Open *Example VPN* and choose *Netherlands*. Check the order and select **Done**.

    ### Apply the rule

    Select **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check the chain beside `portal.example.org`: line 1 is the first hop, line 2 the exit. Other sites keep their usual routes.

    <!-- /film -->

??? question "Can I add a third server?"
    Before **Done**, choose **Add server** and fill line 3. It becomes the exit. Pick distinct servers for every hop. **Auto** is available for a [single target](route-to-server.md) only.

??? question "What if one server is missing or unsupported?"
    Glitch blocks matches instead of skipping the hop. Replace the missing or incompatible server, save and reconnect.

[Check the outbound in Routing Inspector](inspector.md). To confirm the last hop, open an IP check page covered by this rule and compare its result with the expected exit. The main connection’s IP need not match a site’s chain.

[Find another routing rule](routing.md)
