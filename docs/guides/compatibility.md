---
hide:
  - toc
---

# Engine, TLS fingerprint, IPv6 and UDP

If **Auto** won’t connect, [select one server](change-server.md) to test. **Auto** uses one engine and leaves out servers it can’t run. When a setting affects the current connection, Glitch reconnects automatically. Wait for **Connected** before testing again.

=== "Android"

    Open **Settings**, enable **Advanced settings**, then open **Connection** › **Engine**.

    ### Choose an engine { #test-one-server }

    Select the engine your provider recommends. **Not in this build** means the chosen engine is unavailable. Choose **Auto** to let Glitch select a compatible engine.

    ### Restore the server fingerprint { #restore-the-server-fingerprint }

    In **Connection** › **TLS fingerprint**, choose the value your provider specifies. To undo the override, choose **From the server**.

    ### Test IPv6 or UDP { #test-ipv6-or-udp }

    In VPN mode, if only IPv6 traffic fails, open **Connection** and turn on **Disable IPv6**. Repeat the test, then restore the original setting. Test **Disable UDP** separately in the same way. Disabling UDP can interrupt calls and QUIC connections.

=== "Windows"

    Open **Settings** › **General** and enable **Advanced settings**.

    ### Set the engine on the General tab { #test-one-server_1 }

    Under **Engine**, select the engine your provider recommends. Unavailable engines are greyed out. Choose **AUTO** to let Glitch select a compatible engine.

    ### TLS fingerprint in Connection settings { #restore-the-server-fingerprint_1 }

    In **Connection** › **TLS fingerprint**, choose the value your provider specifies. To undo the override, choose **From the server**.

    ### Check IPv6 and UDP separately { #test-ipv6-or-udp_1 }

    In VPN mode, if only IPv6 traffic fails, open **Connection** and turn on **Disable IPv6**. Repeat the test, then restore the original setting. Test **Disable UDP** separately in the same way. Disabling UDP can interrupt calls and QUIC connections.

=== "Android TV"

    Open **Settings** › **Connection** and press Right. Choose **TLS fingerprint** and select the value your provider gave you. To undo, select **From the server**. The TV has no engine, IPv6 or UDP selector.

A TLS fingerprint set by the subscription takes priority over your choice.

??? question "Does Standard restore defaults?"
    No. Restore the values before you turn off **Advanced settings**.
