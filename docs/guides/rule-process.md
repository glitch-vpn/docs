---
hide:
  - toc
---

# Block a Windows program while connected

Stop a game launcher from downloading over your VPN. Start it before opening the process list.

=== "Windows"

    <!-- film rule-process-windows 0 2 7 10 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Find the program

    Click **Add rule** and select `process`. Click **Choose processes** › **Running**. Select the game launcher, here `GameLauncher.exe`.

    ### Block its connections

    Under **Action**, click **Block**, then **Add**. If connected, click **Reconnect**.

    ### Check the rule

    Look for `GameLauncher.exe`. Glitch matches that filename in any folder. An updater running under a different name needs its own rule.

    <!-- /film -->

??? question "Can’t find the process?"
    Reopen **Running** to refresh the list, choose **Installed** or use **Browse…** to pick the executable. You can also type the exact filename and select the offered name.

??? question "Which process rule wins?"
    For the same executable, **Block** wins over **Direct**, then **Proxy**, across all active groups. A process cannot be assigned a particular server. If Glitch cannot identify the process, other rules decide the route.

[Find another routing rule](routing.md)
