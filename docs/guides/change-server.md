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

    ### Pick a server

    Tap a server, such as *Germany*. If the VPN is on, wait for **Switching** to finish.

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

    Click the server you want, such as *Germany*. If the VPN is on, wait for **Switching** to finish.

    ### Check the server

    Check the name below the button. To let Glitch choose again, open the server list and select **Auto**.

    <!-- /film -->

=== "Android TV"

    <!-- film change-server-tv 0 1 2 -->

    ### Open a provider

    From the connection button press Right. Move along the tiles to your provider, here *Example VPN*.

    ### Choose a server

    Press Down to enter the list. Move to a server, such as *Germany*, and press OK.

    ### Check the selection

    Look for the selected server on Home. To let Glitch choose again, open the server list and select **Auto**.

    <!-- /film -->

??? question "How do I keep a server handy?"
    On your phone or computer select the star next to it. The server appears in **Favourites**. On TV, move to the star in the server row and press OK.

??? question "What does TLS unverified mean?"
    Glitch does not verify the server’s identity. Ask your provider why verification is off.

[No servers? Add a subscription](connect.md)

## Find the right list

On a wide tablet, select a provider on Home and pick from its servers alongside. If the window narrows, open the server under the button or use the list on Home. On Android and Windows, search by name, protocol or country. Clear the search to see **Auto** again.

The first **Auto** chooses from all providers. To stay with one provider, select **Auto** in that provider’s list. By default, Glitch picks a server with a low ping and switches if it stops responding.

## Check ping again { #ping }

Hold a server on Android or right-click it on Windows. Choose **Check ping**. To check all servers, press the ping button above the list. On TV, press OK on the ping button in a server row or on **Ping all** above the list. Press the same button again to stop the check.

Ping is the response time in milliseconds. Lower is faster. With the default ping address, a manual check can also detect connections that drop partway through loading a page. This extra check doesn’t run for WireGuard or AmneziaWG.

**n/a** means there’s no result yet or the check failed. If it’s still there after the check, choose another server.

??? question "All checks fail on a working connection?"
    On a phone or Windows enable **Advanced settings**. Open **Connection** › **Ping address** › **Custom**. Enter a reachable HTTPS test URL and choose **Save**. Repeat the test. This address also checks connection health. Choose **Default** and **Save** to restore it.

??? question "Auto keeps switching. Can I change how it chooses?"
    With **Advanced settings** on, look under **Engine** in **Connection** on Android or **General** on Windows. For **Mihomo balancer**, choose **Fallback** to prefer the first available server. For **Xray balancer**, **Round robin** takes turns across servers for new connections. Glitch reconnects automatically when the choice affects the current group. To reset, choose **URL test** for Mihomo or **Default** for Xray. For a fixed exit, pick one server manually.

[Check the actual exit](connection-info.md)
