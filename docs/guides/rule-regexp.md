---
hide:
  - toc
---

# Block numbered tracking hosts

A site rotates between `track1.example.org` and `track27.example.org`. A regular expression covers new numbers too.

=== "Android"

    <!-- film rule-regexp 0 2 5 8 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by regexp

    Choose **Add rule**. Select `regexp` and enter `^track[0-9]+\.example\.org$`.

    ### Action · Block

    Under **Action**, choose **Block**. Choose **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check both ends of the pattern. `track8.example.org` matches. `track.example.org` and `mytrack8.example.org` do not.

    <!-- /film -->

=== "Windows"

    <!-- film rule-regexp-windows 0 2 5 8 -->

    ### Advanced settings

    Open **Settings**, turn on **Advanced settings** if needed and open **Routing**. Choose **My rules** if another group is open.

    ### Match by regexp

    Choose **Add rule**. Select `regexp` and enter `^track[0-9]+\.example\.org$`.

    ### Action · Block

    Under **Action**, choose **Block**. Choose **Add**. If connected, select **Reconnect**.

    ### Check the rule

    Check both ends of the pattern. `track8.example.org` matches. `track.example.org` and `mytrack8.example.org` do not.

    <!-- /film -->

??? question "What do the symbols mean?"
    `^` and `$` mark the start and end. `[0-9]+` requires one or more digits. Each `\.` matches a literal dot. Paste the expression without enclosing slashes.

[Find another routing rule](routing.md)
