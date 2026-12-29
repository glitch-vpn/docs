---
hide:
  - toc
---

# How to switch servers

If you already see a list or table on the home screen, pick a server there. The steps below show how to switch servers with the [large button layout](layouts.md) or a TV remote.

If you added the server using its own link, choose **My own servers** instead of a provider.

=== "Android"

    <!-- film change-server -->

    ### Open your provider’s server list

    Tap the server name below the connect button. In the example it says **Auto**. Tap your provider’s name, such as *Example VPN*.

    ### Pick a server

    Tap a server, such as *Germany*. If the VPN is on and you see **Switching**, wait for that message to disappear.

    ### Check your connection

    Look for the new server name below the button. If the VPN is off, tap **CONNECT**. Once you’re connected, the button says **DISCONNECT**.

    ??? question "How do I let Glitch pick a server again?"
        Open the server list again and choose **Auto**.

    <!-- /film -->

=== "Windows"

    <!-- film change-server-windows -->

    ### Open your provider’s server list

    On the home screen, click **Change** next to the server name. Click your provider’s name, such as *Example VPN*.

    ### Choose a server

    Click a server, such as *Germany*. If the VPN is on and you see **Switching**, wait for that message to disappear.

    ### Check your connection

    Look for the new server name below the button. If the VPN is off, click **CONNECT**. Once you’re connected, the button says **DISCONNECT**.

    ??? question "How do I let Glitch pick a server again?"
        Click **Change** and select **Auto**.

    <!-- /film -->

=== "Android TV"

    <!-- film change-server-tv -->

    ### Find your provider { #tv }

    Highlight the power icon and press Right on your remote. Use the arrow keys to move to your provider’s tile. In the example, that’s *Example VPN*.

    ### Choose a server

    Press Down to enter the list. Move to a server, such as *Germany*, and press OK.

    ### Check your connection

    Look for the new server name under the power icon. If you see **Not connected**, [turn on the VPN](connect.md#tv-vpn). Once you’re connected, you’ll see **Connected** in the server’s row.

    ??? question "How do I let Glitch pick a server again?"
        In your provider’s list, press Up until you reach the **Auto** row above the servers. Press OK.

    <!-- /film -->

??? question "How can I find a favourite server quickly?"
    On a phone or computer, select the star next to the server. On a TV, highlight the star in the server’s row and press OK. You’ll find the server under **Favourites**.

??? question "What does TLS unverified mean?"
    Glitch does not verify the server’s identity. Ask your provider why verification is off.

[No servers? Add a subscription](connect.md)

## Find a server in a long list

On a phone or Windows, search for part of the name, a protocol or a country code such as `DE` for Germany. To search within one subscription, open that provider’s list first.

On a tablet with a wide screen, tap your provider’s tile at the top of the home screen, then pick a server from the list below. In a narrow window, follow the phone instructions.

??? question "Why can’t I see Auto?"
    Clear the search box first. **Auto** needs at least two servers. If an update leaves just one server in your subscription, you may still see a second one that you’re connected to. That server doesn’t count towards **Auto**.

??? question "Can I limit Auto to one provider?"
    Yes. Select **Auto** inside that provider’s server list. If you select **Auto** in the list of providers, Glitch can switch between providers. By default, Glitch picks a server with a low ping and switches if it stops responding.

### Why does Auto take a few seconds to connect? { #auto }

**Auto** uses up to 50 servers on [one engine](compatibility.md). If some eligible servers are left out, Glitch pings the list first. It skips this check if at least ten servers answered in the last six hours, or every eligible server if there are fewer than ten.

Glitch waits up to six seconds for replies. If none arrive, it keeps the saved pings and still tries to connect. If you disconnect while the servers aren’t responding, Glitch checks again whenever it has to leave servers out, even with recent pings. This continues until a server answers. Pick a single server to skip the check.

??? question "Why does Auto say Reconnecting?"
    If the device is online but the connection hasn’t responded for ten seconds, Glitch checks other servers from your list that it isn’t using. It waits up to 30 seconds for a reply. It can switch to those that answer if the connection is still down and your routing groups and geo rules can stay in effect. If the problem continues, Glitch waits five minutes before checking again.

??? question "Why does the first page take longer to open?"
    After connecting or switching networks, **Auto** can wait for a server to answer before sending the first request. With the default settings, this can take up to three seconds on Mihomo or one second on Xray.

## Run a manual ping test { #ping }

- On a phone, touch and hold the server. On Windows, right-click it. Choose **Check ping**.
- On a TV, highlight the pulse icon in the server’s row and press OK.
- To test the whole list, select the pulse icon above it. On a TV, highlight the pulse icon above the list (**Ping all**) and press OK. Select the same button again to stop the test.

Ping tells you how long a server took to respond, in milliseconds. Lower numbers mean faster responses. With the default ping address, a manual test can also detect connections that drop partway through a download. This extra check doesn’t run for WireGuard or AmneziaWG.

**n/a** means there’s no result yet or the check failed. If it’s still there after the check, choose another server.

??? question "Why do I see a ping even when pages won’t finish loading?"
    The checks **Auto** runs before connecting and while reconnecting skip the extra download test. Run a manual test or try another server.

??? question "My internet works, but every ping test fails. Can I test a different address?"
    Yes. Open **Settings** and turn on **Advanced settings**. On Windows, the switch is under **General**. Go to **Connection** › **Ping address** › **Custom**. Enter the HTTPS address of a page you can reach, select **Save** and run the test again.

    Glitch also uses this address to check your connection. To go back to the original address, select **Default**, then **Save**.

??? question "Auto keeps switching. Can I change how it chooses?"
    To stay on one server, pick it manually. To change how Glitch picks a server, open **Settings** and turn on **Advanced settings**. On Windows, you’ll find the switch under **General**.

    Open **Connection** on Android or **General** on Windows. Look below **Engine** for the settings for your chosen engine. If Glitch picks the engine, you’ll see settings for both.

    - Under **Mihomo balancer**, choose **Fallback** to use the first available server. Choose **URL test** to go back to choosing by ping.
    - Under **Xray balancer**, **Round robin** uses each server in turn for new connections. Select **Default** to restore the original setting.

    If the change affects your current connection, Glitch reconnects automatically.

[Check your exit IP address](connection-info.md)
