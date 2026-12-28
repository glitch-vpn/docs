---
hide:
  - toc
---

# Proxy instead of a VPN

On Android, set up the proxy in the app you want to use. On Windows, you can also use it for all apps that follow the system proxy settings.

The proxy only works on the device running Glitch. To connect another device, [share your VPN over Wi-Fi from Windows](hotspot.md).

If the VPN is on, Glitch starts the proxy for you when you switch modes. Apps that don’t use the proxy will connect directly.

=== "Android"

    <!-- film proxy -->

    ### Switch to proxy mode

    Open **Settings** › **Connection**. Under **Connection mode**, tap **Proxy**.

    ??? question "Do I have to set up each app separately?"
        Yes. Enter the proxy details in each app you want to use with Glitch.

    ### Start the proxy

    Go to **Home**. If you see **CONNECT**, tap it. Wait for the proxy address to appear.

    ### Copy the address

    Tap the address under the button (here `127.0.0.1:10808`), then tap **Copy as URL**. With authentication on, the URL includes your login and password. Keep it private.

    ??? question "What if the app doesn’t accept a URL?"
        Enter `127.0.0.1` as the address. For the port, enter the number after the colon (`10808` in this example). If authentication is on, copy the login and password separately from the same panel in Glitch.

    ### Set up your app

    Paste the URL into the app’s proxy settings. If the app asks for a proxy type, choose HTTP for the URL you copied. Open a page or refresh the feed in the app.

    <!-- /film -->

=== "Windows"

    <!-- film proxy-windows -->

    ### Use the Windows proxy settings

    Open **Settings** › **Connection**. Under **Connection mode**, click **System proxy**.

    ### Start the proxy

    Click **Home**. If you see **CONNECT**, click it. Wait for the proxy address to appear.

    ### Open a site in your browser

    Open a site in your browser. If it uses the Windows proxy settings, you won’t need to enter the address, login or password.

    <!-- /film -->

    For a single app, select **Proxy** instead. Once it’s running, click the address on the home screen and choose **Copy as URL**. Paste the URL into the app’s proxy settings. Keep it private as it can include your password. <!-- view proxy-windows connection.local,proxy-windows proxy.running,proxy-windows proxy.copyUrl -->

??? question "What do I enter for the address and port?"
    Enter `127.0.0.1` for the address. The port is the number after the colon on the home screen. SOCKS5 and HTTP share the same port, `10808` by default. In either proxy mode you can check it in **Settings** › **Connection** › **Proxy**.

??? question "Why is the proxy blocked?"
    The [kill switch](kill-switch.md) blocks connections outside the VPN. Turning it off lets apps that don’t use the proxy connect directly.

    On Windows, turn off **Kill switch** in **Settings** › **Connection**.

    On Android, open **Settings** › **Connection** in Glitch and tap **Kill switch**. In Android’s VPN settings, tap the gear next to Glitch. Turn off **Block connections without VPN**, then **Always-on VPN**.

    Turn the block back on when you go back to using the VPN.

## Change the port or password { #port }

Open **Settings** › **Connection**. In **Proxy** mode, open the **Proxy** row. If the port is in use, enter an unused port from 1024 to 65535, then tap or click outside the field. You can change your login and password under **Auth**. In **System proxy** mode, you can only change the port. <!-- view proxy proxy.port,proxy-windows proxy.port -->

Close the panel. If the proxy was running, wait for the address to reappear on the home screen. Copy the new URL and update it in each app you set up manually. <!-- view proxy proxy.portResult,proxy-windows proxy.portResult -->
