---
hide:
  - toc
---

# Use a chain of servers for one site

Pick two different servers from your list. Requests to the site and its subdomains go through both servers in order. The site sees the IP address of the second server.

=== "Android"

    <!-- film route-chain -->

    ### Open your rules

    In **Settings**, turn on **Advanced settings**. Open **Routing**, tap **My rules** and scroll down to **Rules**.

    ### Enter the site’s domain

    Tap **Add rule**. Leave the type set to `domain` and enter the site’s domain, such as `portal.example.org`.

    ### Start a chain

    Under **Action**, select **Server**. Tap **Choose a server**, then **Chain**.

    ### Choose the first server

    Tap **Choose a server** in row 1. Choose your provider and the first server, for example *Example VPN* › *Germany*.

    ### Choose the second server

    Tap **Choose a server** in row 2. Pick a different server, for example *Example VPN* › *Netherlands*. Check the order and tap **Done**.

    ### Save the rule

    Tap **Add**.

    ### Check the chain

    Look for both servers next to `portal.example.org` in the table. In this example, *Germany* comes first and *Netherlands* comes second.

    <!-- /film -->

=== "Windows"

    <!-- film route-chain-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Enter the site’s domain

    Click **Add rule**. Leave the type set to `domain` and enter the site’s domain, such as `portal.example.org`.

    ### Start a chain

    Under **Action**, select **Server**. Click **Choose a server**, then **Chain**.

    ### Choose the first server

    Click **Change** in row 1. Choose your provider and the first server, for example *Example VPN* › *Germany*.

    ### Choose the second server

    Click **Change** in row 2. Pick a different server, for example *Example VPN* › *Netherlands*. Check the order and click **Done**.

    ### Save the rule

    Click **Add**.

    ### Check the chain

    Look for both servers next to `portal.example.org` in the table. In this example, *Germany* comes first and *Netherlands* comes second.

    <!-- /film -->

??? question "Why does Back ask “Discard changes?”"
    You changed the servers or their order and haven’t saved the chain. At the warning “**The chain won't be saved.**” select **Cancel** to keep editing. To save the chain, select **Done**, then **Add** or **Save**. **Discard** takes you back without the changes. Closing the whole panel skips the question.

??? question "How do I add a third server?"
    Select **Add server**, choose a different server in row 3, then select **Done**. The site will see the third server’s IP address.

??? question "Why can’t I pick the same server twice?"
    Each row needs a different server. To let Glitch choose a server, [use **Auto** for the site](route-to-server.md) without a chain.

??? question "What if a server in the chain is missing or unsupported?"
    Glitch blocks connections to the site if it can’t use the whole chain. On Android, tap the rule. On Windows, click the pencil next to it. Open the chain, replace the server and select **Done**, then **Save**.

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
