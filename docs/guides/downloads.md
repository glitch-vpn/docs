---
hide:
  - toc
---

# Download subscriptions and geo files through a proxy or server

If your network blocks the provider’s address, send downloads through a proxy or server. If that fails, Glitch won’t switch to a direct connection.

=== "Android"

    Open **Settings** and turn on **Advanced settings**.

    ### Choose a path

    Open **Connection** › **Download updates**. Choose **Through a server**, open the server selector and pick a provider and a working server. You can use that provider’s **Auto**.

    Already have a proxy? Choose **Through my proxy** and enter its address with protocol and port, for example `socks5://proxy.example.org:1080`. Use your own address. HTTP and HTTPS also work.

    ### Retry the download

    Close the panel. [Update the subscription](subscriptions.md) or [refresh the geo file](profiles.md). Check its date. To undo, select **Direct** in the same menu.

=== "Windows"

    Open **Settings** › **General** and turn on **Advanced settings**.

    ### Choose a path

    Open **Connection** › **Download updates**. Choose **Through a server**, open the server selector and pick a provider and a working server. You can use that provider’s **Auto**.

    Already have a proxy? Choose **Through my proxy** and enter its address with protocol and port, for example `socks5://proxy.example.org:1080`. Use your own address. HTTP and HTTPS also work.

    ### Retry the download

    Close the panel. [Update the subscription](subscriptions.md) or [refresh the geo file](profiles.md). Check its date. To undo, select **Direct** in the same menu.

??? question "Which downloads use this setting?"
    A proxy or server you select here handles all subscriptions, routing profiles and geo files. The choice stays in effect when you turn off **Advanced settings**. A [one-time download past the Windows Kill switch](kill-switch.md#download) goes directly. [App updates](install.md) have a separate check.

??? question "What happens with Direct?"
    With **Direct** selected, Glitch can retry an incomplete or failed download through a server. For a subscription, its routing profile or its geo files, Glitch uses only that provider’s servers. For the built-in geo files, it can use any saved server, starting with your own.
