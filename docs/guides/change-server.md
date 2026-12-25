---
hide:
  - toc
---

# Change the server

Already see servers on Home? Select one in the list or table, or [switch back to Button](layouts.md).

=== "Android"

    <!-- film change-server 0 2 3 -->

    ### Server list

    Tap the server under the connection button, then your provider. The example uses **Auto** and *Example VPN*.

    ??? question "What does Auto do?"
        By default Glitch chooses a server with a low ping and switches if it stops responding. The first **Auto** includes all providers. Inside a provider it only uses that subscription.

    ### Pick a server

    Tap a server, such as *Germany*. If the VPN is on, Glitch switches immediately.

    ??? question "What are the numbers on the right?"
        Ping measures response time in milliseconds. Lower is faster. Tap **Check ping** to check again.

    ### Check your choice

    Look for the server name under the button. If the VPN is off, tap **CONNECT**.

    ??? question "How do I switch back?"
        Open the server list again and choose **Auto**.

    <!-- /film -->

=== "Windows"

    <!-- film change-server-windows 0 2 3 -->

    ### Server list

    On Home click **Change** beside the server, then your provider, here *Example VPN*.

    ### Choose a server

    Click the server you want, such as *Germany*. If the VPN is on, Glitch switches immediately.

    ### Check the server

    Check the name below the button. To let Glitch choose again, select **Auto**.

    <!-- /film -->

=== "Android TV"

    <!-- film change-server-tv 0 1 2 -->

    ### Open a provider

    From the connection button press Right. Move along the tiles to your provider, here *Example VPN*.

    ### Choose a server

    Press Down to enter the list. Move to a server, such as *Germany*, and press OK.

    ### Check the selection

    Look for the selected server on Home. To let Glitch choose again, select **Auto**.

    <!-- /film -->

??? question "How do I keep a server handy?"
    On your phone or computer select the star next to it. The server appears in **Favourites**.

??? question "What does TLS unverified mean?"
    Glitch does not verify the server’s identity. Ask your provider why verification is off.

[No servers? Add a subscription](connect.md)

## Find the right list

On a wide tablet, select a provider on Home and pick from its servers alongside. If the window narrows, open the server under the button or use the list on Home. On Android and Windows, search by name, protocol or country. Clear the search to see **Auto** again.

The first **Auto** uses servers across providers. Choose **Auto** inside one provider to stay within it. On TV use the tiles. To save a favourite, move to the star on the server row and press OK. Find it in **Favourites**.

## Check ping again

Open the server menu and choose **Check ping**, or use the ping control above the list for a batch. On TV move to the ping button in the row or **Ping all** above the list. Press the running control again to stop the batch.

??? question "All checks fail on a working connection?"
    On a phone or Windows enable **Advanced settings**. Open **Connection** › **Ping address** › **Custom**. Enter a reachable HTTPS test URL and choose **Save**. Repeat the test. This address also checks connection health. Choose **Default** and **Save** to restore it.

??? question "Auto keeps switching. Can I change how it chooses?"
    With **Advanced settings** on, look under **Engine** in **Connection** on Android or **General** on Windows. For **Mihomo balancer**, try **Fallback** to prefer the first available server. For **Xray balancer**, **Round robin** takes turns across servers for new connections. Reconnect after choosing. To reset, choose **URL test** for Mihomo or **Default** for Xray. For a fixed exit, pick one server manually.

[Check the actual exit](connection-info.md)
