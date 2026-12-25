---
hide:
  - toc
---

# Copy, import or export routing profiles

=== "Android"

    Open **Settings**, turn on **Advanced settings** and open **Routing**.

    ### Copy rules

    Choose **New group**, give it a unique **Name**, choose **Copy rules from another group**, select the source and choose **Create**. Check **Applies to**. New groups start at the end of the list and cover all servers.

    ### Import a profile

    In **New group**, select **Import from file** and open the JSON profile, or select **Import from link** and paste a routing link. Name the group and choose **Create**. Check the rules, DNS and geo file addresses before reconnecting.

    If a link opens **Import routing profile** directly, review the marked rules that bypass the VPN, resolver hosts and any omitted entries before choosing **Add**. The group starts enabled. Close the preview if you don’t trust the source.

    ### Export

    Select the group, open **⋮** beside its name and choose **Export**. Choose where to send or save the file in Android.

=== "Windows"

    In **Settings** › **General**, turn on **Advanced settings**. Open the **Routing** tab.

    ### Copy rules

    Choose **New group**, give it a unique **Name**, choose **Copy rules from another group**, select the source and choose **Create**. Check **Applies to**. New groups start at the end of the list and cover all servers.

    ### Import a profile

    In **New group**, select **Import from file** and open the JSON profile, or select **Import from link** and paste a routing link. Name the group and choose **Create**. Check the rules, DNS and geo file addresses before reconnecting.

    If a link opens **Import routing profile** directly, review the marked rules that bypass the VPN, resolver hosts and any omitted entries before choosing **Add**. The group starts enabled. Close the preview if you don’t trust the source.

    ### Export

    Select the group, click **⋮** beside its name and choose **Export**. Choose the folder and save the file.

## Geo files

Glitch includes v2fly’s domain and IP lists and checks for updates to the lists in use about once a week. If your provider specifies a different file, the rules that use it wait for that file.

You can connect while Home shows **Downloading…** next to **Geo files**. Glitch skips the rules that need those files and reconnects automatically when the files are ready. Select **Reconnect** if prompted.

### Refresh a missing file

Open the affected group’s **Geo files**. Check the address under **Geosite.dat** for domains or **Geoip.dat** for IP ranges. Use the update arrow beside that file. The date and size appear when the file is ready.

Only **My rules** lets you change a source. Enter the new address and leave the field, or clear it to restore the built-in source. Retry the download. If the address won’t open directly, [use a server or proxy](downloads.md).

[Check the group’s priority and scope](priority.md)
