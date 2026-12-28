---
hide:
  - toc
---

# Block trackers with numbered hostnames

A tracker might use `track1.example.org` today and `track27.example.org` tomorrow. One `regexp` rule can block every numbered hostname that follows this pattern.

=== "Android"

    <!-- film rule-regexp -->

    ### Open your rules

    In **Settings**, turn on **Advanced settings**. Open **Routing**, tap **My rules** and scroll down to **Rules**.

    ### Enter the regular expression

    Tap **Add rule**. Select `regexp` and enter `^track[0-9]+\.example\.org$` without slashes around it.

    ### Block matching connections

    Under **Action**, select **Block** and tap **Add**.

    ### Check the rule

    Look for `reject` next to the pattern in the table. The rule blocks `track8.example.org` but leaves `track.example.org` and `mytrack8.example.org` alone.

    <!-- /film -->

=== "Windows"

    <!-- film rule-regexp-windows -->

    ### Open your rules

    In **Settings** › **General**, turn on **Advanced settings**. Open **Routing** and select **My rules**.

    ### Enter the regular expression

    Click **Add rule**. Select `regexp` and enter `^track[0-9]+\.example\.org$` without slashes around it.

    ### Block matching connections

    Under **Action**, select **Block** and click **Add**.

    ### Check the rule

    Look for `reject` next to the pattern in the table. The rule blocks `track8.example.org` but leaves `track.example.org` and `mytrack8.example.org` alone.

    <!-- /film -->

??? question "What do the symbols mean?"
    `^` and `$` mark the start and end of the hostname. The `[0-9]+` after `track` matches one or more digits. Each `\.` matches a literal dot.

[Check the route in Routing Inspector](inspector.md)

[Other routing rules](routing.md)
