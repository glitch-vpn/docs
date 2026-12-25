---
hide:
  - toc
---

# Engine, TLS fingerprint, IPv6 and UDP

If a group fails, [select one server](change-server.md) to test. The servers in a pool must work with the same engine.

=== "Android"

    Open **Settings**, enable **Advanced settings**, then open **Connection** › **Engine**.

    ### Test one server

    Select the engine your provider recommends. **Not in this build** means the chosen engine is unavailable. Choose **Auto** to let Glitch select a compatible engine. Reconnect to the same server after each change.

    ### Restore the server fingerprint

    In **Connection** › **TLS fingerprint**, choose the value your provider specifies. To undo the override, choose **From the server** and reconnect.

    ### Test IPv6 or UDP

    In **Connection**, try **Disable IPv6** in VPN mode if only IPv6 traffic fails. To test a UDP problem separately, restore IPv6 and try **Disable UDP**. This can break QUIC and calls. Reconnect, repeat the same test, then restore the original switch and reconnect again.

=== "Windows"

    Open **Settings** › **General** and enable **Advanced settings**. Find **Engine** on that tab.

    ### Test one server

    Select the engine your provider recommends. An unavailable engine is greyed out. Choose **AUTO** to let Glitch select a compatible engine. Reconnect to the same server after each change.

    ### Restore the server fingerprint

    In **Connection** › **TLS fingerprint**, choose the value your provider specifies. To undo the override, choose **From the server** and reconnect.

    ### Test IPv6 or UDP

    In **Connection**, try **Disable IPv6** in VPN mode if only IPv6 traffic fails. To test a UDP problem separately, restore IPv6 and try **Disable UDP**. This can break QUIC and calls. Reconnect, repeat the same test, then restore the original switch and reconnect again.

=== "Android TV"

    Open **Settings** › **Connection** and press Right. Choose **TLS fingerprint** and select the value your provider gave you. Reconnect. To undo, select **From the server** and reconnect again. The TV has no engine, IPv6 or UDP selector.

??? question "Does Standard restore defaults?"
    No. Restore the values before you turn off **Advanced settings**.
