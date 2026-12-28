---
hide:
  - toc
---

# Engine, TLS fingerprint, IPv6 and UDP

If you can’t connect with **Auto** selected on the home screen, [pick a single server](change-server.md). **Auto** uses one engine for the whole list and skips servers that engine can’t use.

Change one setting at a time. If it affects your connection, Glitch reconnects automatically. Wait for **Connected**, then reopen the site or app you had trouble with.

=== "Android"

    <!-- film compatibility -->

    ### Choose an engine { #test-one-server }

    Open **Settings**, enable **Advanced settings**, then open **Connection** › **Engine**.

    Tap the engine your provider recommends. An engine marked **Not in this build** is unavailable. If you’re unsure which to use, tap **Auto** and Glitch will pick one for you.

    ### Choose a TLS fingerprint { #restore-the-server-fingerprint }

    Open **Connection** › **TLS fingerprint** and select the option your provider recommends. To undo your change, select **From the server**.

    ### Test IPv6 and UDP separately { #test-ipv6-or-udp }

    Under **Connection**, turn on **Disable IPv6** and reload the site. If it opens, you can leave IPv6 off. If nothing changes, put the switch back and test **Disable UDP** the same way. Calls and QUIC connections may fail while UDP is off.

    <!-- /film -->

=== "Windows"

    <!-- film compatibility-windows -->

    ### Choose an engine on the General tab { #test-one-server_1 }

    Open **Settings** › **General** and enable **Advanced settings**.

    Under **Engine**, click the engine your provider recommends. Unavailable options are greyed out. If you’re unsure, click **AUTO** to let Glitch pick one.

    ### Choose a TLS fingerprint { #restore-the-server-fingerprint_1 }

    Open **Connection** › **TLS fingerprint** and select the option your provider recommends. To undo your change, select **From the server**.

    ### Test IPv6 and UDP separately { #test-ipv6-or-udp_1 }

    Under **Connection**, turn on **Disable IPv6** and reload the site. If it opens, you can leave IPv6 off. If nothing changes, put the switch back and test **Disable UDP** the same way. Calls and QUIC connections may fail while UDP is off.

    <!-- /film -->

=== "Android TV"

    <!-- film compatibility-tv -->

    ### Choose a TLS fingerprint

    Open **Settings**, highlight **Connection** and press Right on your remote. Open **TLS fingerprint** and select the option your provider recommends. To undo the change, select **From the server**. You can’t change the engine or disable IPv6 or UDP on TV.

    <!-- /film -->

??? question "Why isn’t Glitch using my TLS fingerprint?"
    On a phone or Windows PC, you can choose a fingerprint for an individual subscription. That choice overrides the one in **Settings**.

    To use the general setting, open the [server list](change-server.md). Select **⋮**{ title="More options" } next to the subscription, then **Details**. Set **TLS fingerprint** to **From the settings**. <!-- view compatibility tls.menu,compatibility tls.details,compatibility tls.override,compatibility-windows tls.menu,compatibility-windows tls.details,compatibility-windows tls.override -->

??? question "Will switching back to standard settings undo my changes?"
    No. Put the settings back the way they were before you turn off **Advanced settings**.
