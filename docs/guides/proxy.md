---
hide:
  - toc
---

# Proxy instead of a VPN

To connect another device, [share the VPN over Wi-Fi from Windows](hotspot.md). The proxy works only on the device running Glitch.

=== "Android"

    <!-- film proxy 0 3 5 7 -->

    ### Proxy mode

    Open **Settings** and **Connection**. Under **Connection mode** choose **Proxy**.

    ??? question "Which apps use it?"
        Only programs you configure use the proxy. Other apps connect directly.

    ### Start the proxy

    Go to **Home** and tap **CONNECT**.

    ### Copy the address

    Tap the address under the button (here `127.0.0.1:10808`), then **Copy as URL**.

    ??? question "Separate fields for login and password?"
        Copy each field from the same panel. Keep **Auth** on unless the program cannot send credentials.

    ### Set up the program

    Paste the URL in the program’s proxy settings. Test the connection in that program.

    <!-- /film -->

=== "Windows"

    <!-- film proxy-windows 0 3 5 -->

    ### System proxy

    Open **Settings**, then **Connection**. Under **Connection mode** select **System proxy**.

    ### Start the proxy

    Go to **Home** and click **CONNECT**.

    ### Check a browser

    Open a site. Most browsers use the Windows setting. Programs that ignore it connect directly. Windows cannot pass a login to this proxy.

    <!-- /film -->

    For one program, choose **Proxy** instead. Start it on Home, click the address and choose **Copy as URL**. Paste the URL into that program.

??? question "Which address and port?"
    Glitch listens only on this device. SOCKS5 and HTTP use the same port, `10808` by default. In **Proxy** or **System proxy** mode, check **Settings** › **Connection** › **Proxy**.

The proxy cannot run with the [kill switch](kill-switch.md) on.

## Change the port or password

Open **Settings** › **Connection**. With **Proxy** selected, open the **Proxy** row. If another app uses the port, enter a free one from 1024 to 65535. Leave the field. Under **Auth** change the login and password. Close the panel and let Glitch reconnect.

Copy the new URL on Home and replace the old one in the other app. Keep it private. For **System proxy** only the port is editable.

??? question "Why is the proxy blocked?"
    A proxy leaves other apps free to connect directly. Keep VPN mode if you need the block. Otherwise turn off **Kill switch** on Windows or **Block connections without VPN** in Android’s VPN settings before starting the proxy.
