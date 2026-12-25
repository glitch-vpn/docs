---
hide:
  - toc
---

# Download subscriptions and geo files through a proxy or server

In **Standard** mode, if a direct download fails, Glitch can fetch a subscription or its geo files through that provider’s servers. For updates to the built-in geo files, it can use any saved server, starting with your own.

The setting below applies to all subscriptions and geo files. [App updates](install.md) have a separate check.

=== "Android"

    Open **Settings** and turn on **Advanced settings**.

    ### Choose a path

    Open **Connection** › **Download updates**. Choose **Through a server**, open the server selector and pick a provider and a working server. You can use that provider’s **Auto**.

    Already have a proxy? Choose **Through my proxy** and enter its address with protocol and port, for example `socks5://proxy.example.org:1080`. Use your own address. HTTP and HTTPS also work.

    ### Retry the download

    The choice applies immediately. [Update the subscription](subscriptions.md) or [refresh the geo file](profiles.md). Check its date. To undo, select **Direct** in the same menu.

=== "Windows"

    Open **Settings** › **General** and turn on **Advanced settings**.

    ### Choose a path

    Open **Connection** › **Download updates**. Choose **Through a server**, open the server selector and pick a provider and a working server. You can use that provider’s **Auto**.

    Already have a proxy? Choose **Through my proxy** and enter its address with protocol and port, for example `socks5://proxy.example.org:1080`. Use your own address. HTTP and HTTPS also work.

    ### Retry the download

    The choice applies immediately. [Update the subscription](subscriptions.md) or [refresh the geo file](profiles.md). Check its date. To undo, select **Direct** in the same menu.
