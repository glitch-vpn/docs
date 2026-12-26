---
hide:
  - toc
---

# Block numbered tracking hosts

A site rotates between `track1.example.org` and `track27.example.org`. A regular expression covers new numbers too.

=== "Android"

    <!-- film rule-regexp 0 2 5 7 pending -->

    ### Advanced settings

    In **Settings**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by regexp

    Choose **Add rule**. Select `regexp` and enter `^track[0-9]+\.example\.org$`.

    ### Action · Block

    Under **Action**, choose **Block**, then select **Add**.

    ### Check the rule

    Look for `reject` beside the pattern. It matches `track8.example.org` but skips `track.example.org` and `mytrack8.example.org`.

    <!-- /film -->

=== "Windows"

    <!-- film rule-regexp-windows 0 2 5 7 pending -->

    ### Advanced settings

    In **Settings** › **General**, turn on **Advanced settings** if needed, then open **Routing** › **My rules**.

    ### Match by regexp

    Choose **Add rule**. Select `regexp` and enter `^track[0-9]+\.example\.org$`.

    ### Action · Block

    Under **Action**, choose **Block**, then select **Add**.

    ### Check the rule

    Look for `reject` beside the pattern. It matches `track8.example.org` but skips `track.example.org` and `mytrack8.example.org`.

    <!-- /film -->

??? question "What do the symbols mean?"
    `^` and `$` mark the start and end. `[0-9]+` requires one or more digits. Each `\.` matches a literal dot. Paste the expression without enclosing slashes.

[Find another routing rule](routing.md)
