---
hide:
  - toc
---

# Send logs to support

Close unrelated apps and record just long enough to reproduce the problem. This example uses the **Info** log level. If support asked for a different level, use that one instead. To test several servers, [collect diagnostics](not-working.md#report).

=== "Android"

    <!-- film logs -->

    ### Record the problem

    Open **Info** › **Logs**. If you no longer need the earlier entries, tap the bin icon (**Clear**). Set **Log level** to **Info**. Reproduce the problem once.

    ### Find the error message

    Go back to **Logs**, set the level to **Off** and tap the **Pause** icon. In **Search logs**, enter part of the site’s address, such as `shop`, or a word from the error message. Tap a line to read the full message.

    ??? question "Does Pause stop recording?"
        No. It holds the list still while you read. Select **Resume** to see new entries. To stop logging, set the level to **Off**. You may still see entries when Glitch starts automatically.

    ### Review the file

    Close the details. Tap **×**{ title="Clear" } in the search field to include the surrounding lines in the file. Tap the **Share** icon, turn on **Hide app names** and read the preview.

    ### Send to support

    If the preview looks safe to send, tap **Share** again, choose an app and check the recipient before you send the file.

    If you spot personal information, tap **Copy** instead. Paste the text into your message and remove anything private before sending. Glitch copies only the most recent entries that fit within 64 KB.

    <!-- /film -->

=== "Windows"

    <!-- film logs-windows -->

    ### Record the problem

    Open **Info** › **Logs**. If you no longer need the earlier entries, click **Clear**. Set **Log level** to **Info**. Reproduce the problem once.

    ### Find the error message

    Go back to **Logs**, set the level to **Off** and click the **Pause** icon. In **Search logs**, enter part of the site’s address, such as `shop`, or a word from the error message. Click a line to read the full message.

    ??? question "Does Pause stop recording?"
        No. It holds the list still while you read. Select **Resume** to see new entries. To stop logging, set the level to **Off**. You may still see entries when Glitch starts automatically.

    ### Review the file

    Click **×**{ title="Close" } to close the details. Click **×**{ title="Clear" } in the search field to include the surrounding lines in the file. Click the **Share** icon, turn on **Hide app names** and read the preview.

    ### Send to support

    If the preview looks safe to send, click **Share** again, choose an app and check the recipient before you send the file.

    If you spot personal information, click **Copy** instead. Paste the text into your message and remove anything private before sending. Glitch copies only the most recent entries that fit within 64 KB.

    <!-- /film -->

=== "Android TV"

    <!-- film logs-tv -->

    ### Record the problem

    Open **Info** › **Logs**. On the **Log level** row, press Right on your remote until **Info** is selected. Reproduce the problem once.

    ### Read the entries

    Go back to **Logs**. Press Left until **Off** is selected. Press Down and look for entries from the time the problem occurred.

    ### Get a code on your TV

    Highlight **Send** at the top and press OK. Turn on **Hide app names** before connecting your phone. Leave the address and code on screen.

    ### Receive the file on your phone

    Connect your phone to the same network as the TV. In Glitch, open **Settings** and scroll down to **About**. Tap **Receive from TV**. Enter the **Address** including the port and the **Code** shown on the TV, then tap **Connect**. Check the preview for personal information before you tap **Share** to send the file to support.

    ??? question "Can I use a computer?"
        Yes. On a Windows computer on the same network, open **Settings** › **About** › **Receive from TV**. Enter the address including the port and the code shown on the TV. Each transfer needs a new code.

    <!-- /film -->

??? question "What does Glitch hide before sharing?"
    Glitch masks known server addresses, including WireGuard and AmneziaWG peers, the host in a Shadowsocks plugin and the IP address in a TUIC link. To hide app names too, turn on **Hide app names**. Sites you visited can still appear in the preview.

    With an [Android disguise](disguise.md), filenames for logs, routes and diagnostic reports omit `glitch-`.

[Check the route for a request](inspector.md)
