---
hide:
  - toc
---

# Download subscriptions and geo files through a proxy or server

If your network blocks your provider’s address, Glitch can download updates through a server you’ve already added or a proxy you have access to. If the download fails, Glitch won’t retry it directly.

=== "Android"

    <!-- film downloads -->

    ### Turn on advanced settings

    Open **Settings** and turn on **Advanced settings**.

    ### Choose a server or proxy

    Go to **Connection** › **Download updates**. To use a server you’ve added to Glitch, tap **Through a server**. Tap **Choose a server** or the name of the current server. Open your provider’s list and pick a server, or tap **Auto** to let Glitch pick one from that list.

    If you have a proxy address, tap **Through my proxy** instead. Include the protocol and port, as in `socks5://proxy.example.org:1080`. Addresses starting with `http://` or `https://` also work.

    ### Retry the download

    Close the panel and check that your choice appears next to **Download updates**. [Update your subscription](subscriptions.md) or [download a geo file](profiles.md#geo-files). Look for the last update time above the subscription’s server list or the date and size next to the file.

    <!-- /film -->

=== "Windows"

    <!-- film downloads-windows -->

    ### Turn on advanced settings

    Open **Settings** › **General** and turn on **Advanced settings**.

    ### Choose a server or proxy

    Go to **Connection** › **Download updates**. To use a server you’ve added to Glitch, click **Through a server**. Click **Change** next to the server field. Open your provider’s list and pick a server, or click **Auto** to let Glitch pick one from that list.

    If you have a proxy address, click **Through my proxy** instead. Include the protocol and port, as in `socks5://proxy.example.org:1080`. Addresses starting with `http://` or `https://` also work.

    ### Retry the download

    Close the panel and check that your choice appears next to **Download updates**. [Update your subscription](subscriptions.md) or [download a geo file](profiles.md#geo-files). Look for the last update time above the subscription’s server list or the date and size next to the file.

    <!-- /film -->

??? question "Which downloads use this setting?"
    Glitch uses your choice for all subscriptions, routing profiles and geo files, even if you turn off **Advanced settings**. Glitch checks for [app updates](install.md) separately.

??? question "What if Kill switch is on and the VPN is disconnected on Windows?"
    With **Through a server** selected, Glitch updates subscriptions and geo files without asking, both manually and on schedule. With **Direct** selected, **Update** tries the subscription’s own servers first. If none returns the list, Glitch asks whether to [download it once without the VPN](kill-switch.md#download).

??? question "How do I switch back to direct downloads?"
    Open **Connection** › **Download updates** and choose **Direct**. If a download fails or stops halfway, Glitch can retry it through a server.

    For a subscription, its routing profile or its geo files, Glitch only uses servers from that provider. For built-in geo files, Glitch can use any saved server. It tries your own servers first.

??? question "What if the server I chose disappears?"
    If your provider removes that server, Glitch switches to **Auto** for the same provider. If you delete the subscription or remove the selected server from **My own servers**, Glitch switches back to direct downloads.
