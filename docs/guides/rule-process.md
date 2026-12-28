---
hide:
  - toc
---

# Keep a Windows program offline while the VPN is on

To stop a game launcher from downloading updates while the VPN is on, block its process. A `process` rule applies to every program with that filename, in any folder.

=== "Windows"

    <!-- film rule-process-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Find the program

    Start the launcher. In Glitch, click **Add rule** and select `process`. Click **Choose processes** › **Running**. Find the launcher by name and check the path below it. In this example, it ends in `GameLauncher.exe`. Click the launcher’s row.

    ### Block the program’s connections

    Under **Action**, select **Block** and click **Add**.

    ### Check the rule

    In the table, `reject` next to `GameLauncher.exe` means Glitch blocks the launcher’s connections. If a separate updater downloads the files, add a rule for its `.exe` file too.

    <!-- /film -->

??? question "What if the process isn’t listed?"
    Click **Installed**, then **Running** to refresh the list. If the program is still missing, click **Browse…** and pick the file. You can also enter the exact filename in the search box and click the matching option, for example *Use GameLauncher.exe*.

??? question "What if more than one rule matches the program?"
    For the same filename, **Block** takes priority over **Direct**, which takes priority over **Proxy**. This applies across all active groups, regardless of their order. If Glitch can’t identify the process, other rules decide the route.

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
