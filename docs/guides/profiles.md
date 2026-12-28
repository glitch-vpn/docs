---
hide:
  - toc
---

# Copy or transfer routing rules

To move rules to another device, export a profile and import the file into Glitch on the other device. To reuse rules on the same device, copy them to a new group.

=== "Android"

    <!-- film profiles -->

    ### Export a profile

    Open **Settings**, turn on **Advanced settings** and open **Routing**.

    Export one group at a time. For rules you added in standard settings, open **My rules**. Tap **⋮** next to its name, then tap **Export**. Use the Android share menu to send or save the file.

    ### Import a profile

    Tap **New group** and give it a name. For a JSON profile, tap **Import from file** and open the file. **New group** shows everything the file sets. Review it before you continue. If you have a profile link, tap **Import from link** and paste it. Tap **Create**.

    ### Copy rules to a new group

    Tap **New group** and enter a **Name** for the copy. Select **Copy rules from another group**, pick the original group and tap **Create**. The copy applies to all servers. You can [limit it to one provider](priority.md) under **Applies to**.

    <!-- /film -->

=== "Windows"

    <!-- film profiles-windows -->

    ### Export a profile

    In **Settings** › **General**, turn on **Advanced settings**. Open the **Routing** tab.

    Export one group at a time. For rules you added in standard settings, open **My rules**. Click **⋮** next to its name and choose **Export**. Pick a folder and save the file.

    ### Import a profile

    Click **New group** and give it a name. For a JSON profile, click **Import from file** and open the file. **New group** shows everything the file sets. Review it before you continue. If you have a profile link, click **Import from link** and paste it. Click **Create**.

    ### Copy rules to a new group

    Click **New group** and enter a **Name** for the copy. Select **Copy rules from another group**, pick the original group and click **Create**. The copy applies to all servers. You can [limit it to one provider](priority.md) under **Applies to**.

    <!-- /film -->

??? question "Will all my rules transfer to the other device?"
    Rules that send traffic to a server, **Auto** or a chain stay out of the file. If you have four such rules, Glitch asks **Export without 4 rules?** before saving. [Create those rules again](route-to-server.md) on the other device.

    Importing the file restores the other rules and settings, including [**Custom DNS records**](dns.md#advanced), DNS servers and geo file addresses on your home network. The file also records whether the group is on and which providers it applies to.

??? question "What does Glitch copy on the same device?"
    Glitch copies all rules, including those with the **Server** action. Set up DNS and geo file addresses separately. Later changes to the original group won’t affect the copy.

??? question "I opened a link and see “Import routing profile”. What should I check?"
    Review the rules marked as bypassing the VPN, the DNS servers and the sources of the geo files. If you don’t trust the source, close the window. To accept the profile, fill in the group name if it’s blank and select **Add**. The group will apply to all servers.

## Geo files

Rules for site categories and countries use lists of domains and IP addresses. Glitch downloads those lists separately from the profile.

Open **Settings** on your phone or **Settings** › **General** on Windows. Turn on **Advanced settings** and go to **Routing** › **My rules** › **Geo files**. For an imported profile, select the group you created during import instead of **My rules**. <!-- view profiles profile.geo,profiles-windows profile.geo -->

### Can I connect while the home screen says **Downloading…**?

Yes, but rules that need the file only take effect once the download finishes. Until then, a site may open directly in **Selected only** mode.

### What if the home screen says **Not downloaded yet**?

Press the refresh arrow beside **Geo files**. If there’s no arrow, open **Geo files** in the group and press the arrow beside **Geosite.dat** for domains or **Geoip.dat** for IP addresses. The group shows the date and size when the file is ready. <!-- view profiles profile.refresh,profiles-windows profile.refresh -->

### Use your own file

Open **My rules** › **Geo files**. Enter the file address or clear the field to restore the built-in list. Tap or click outside the field, then select the refresh arrow. While **My rules** is on, groups without their own address also use this file. If the file won’t download directly, [use a server or proxy](downloads.md). <!-- view profiles profile.files,profiles-windows profile.files -->

[Check the group’s priority and scope](priority.md)
