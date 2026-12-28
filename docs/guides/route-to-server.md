---
hide:
  - toc
---

# Choose a server for one site

You can use a different server for a video site and its subdomains without changing the server on your home screen. To go through two or three servers in a row, [set up a chain](route-chain.md).

=== "Android"

    <!-- film route-to-server -->

    ### Open your rules

    In **Settings**, turn on **Advanced settings**. Open **Routing**, tap **My rules** and scroll down to **Rules**.

    ### Enter the site’s domain

    Tap **Add rule**. Leave the type set to `domain` and enter the site’s domain, such as `video.example.com`.

    ### Choose a server

    Under **Action**, select **Server**, then tap **Choose a server**. Open your provider’s list and pick a server. Here we chose *Example VPN* and *Netherlands*.

    ??? question "Can Glitch pick the server for me?"
        Yes, if your provider has more than one server. Open the provider’s list and select **Auto** at the top. If you don’t see it, clear the search field.

    ### Save the rule

    Tap **Add**.

    ### Check the server name

    Look for the server name next to the domain in the table. In this example, you’ll see *Netherlands* next to `video.example.com`.

    <!-- /film -->

=== "Windows"

    <!-- film route-to-server-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Enter the site’s domain

    Click **Add rule**. Leave the type set to `domain` and enter the site’s domain, such as `video.example.com`.

    ### Choose a server

    Under **Action**, select **Server**, then click **Choose a server**. Open your provider’s list and pick a server. Here we chose *Example VPN* and *Netherlands*.

    ??? question "Can Glitch pick the server for me?"
        Yes, if your provider has more than one server. Open the provider’s list and select **Auto** at the top. If you don’t see it, clear the search field.

    ### Save the rule

    Click **Add**.

    ### Check the server name

    Look for the server name next to the domain in the table. In this example, you’ll see *Netherlands* next to `video.example.com`.

    <!-- /film -->

??? question "What does “Server not found, traffic blocked” mean?"
    The server in the rule is no longer on your list. Glitch blocks connections to the site until you choose another server. On Android, tap the rule. On Windows, click the pencil next to it. Select the server name, choose a replacement and select **Save**.

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
