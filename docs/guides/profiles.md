---
hide:
  - toc
---

# Copy, import or export routing profiles

=== "Android"

    Open **Settings**, turn on **Advanced settings** and open **Routing**.

    ### Copy rules

    Choose **New group** and enter a **Name**. Choose **Copy rules from another group**, select the group and choose **Create**. The copy is active for all servers. Change this under **Applies to**.

    ### Import a profile

    In **New group**, enter a name. Choose **Import from file** and open the JSON profile, or choose **Import from link** and paste the link. Choose **Create** to enable the group for all servers.

    ### Export

    Select the group, open **⋮** beside its name and choose **Export**. Choose where to send or save the file in Android.

=== "Windows"

    In **Settings** › **General**, turn on **Advanced settings**. Open the **Routing** tab.

    ### Copy rules

    Choose **New group** and enter a **Name**. Choose **Copy rules from another group**, select the group and choose **Create**. The copy is active for all servers. Change this under **Applies to**.

    ### Import a profile

    In **New group**, enter a name. Choose **Import from file** and open the JSON profile, or choose **Import from link** and paste the link. Choose **Create** to enable the group for all servers.

    ### Export

    Select the group, click **⋮** beside its name and choose **Export**. Choose the folder and save the file.

The file leaves out rules with the **Server** action. To keep them in another group on this device, copy the rules. **Custom DNS records** are exported but won’t be imported.

??? question "What isn’t copied?"
    DNS settings and geo file addresses. Later changes to the original group won’t affect the copy.

??? question "Did the link open Import routing profile?"
    Fill in the group name if it’s blank. Check the marked rules that bypass the VPN, DNS servers and geo file sources. If you trust the source, choose **Add** to enable the group for all servers. Otherwise close the window.

## Geo files

### Home shows **Downloading…**

You can connect. Rules that need the file will take effect automatically when it arrives. In **Selected only**, a site may open directly until then.

### Home shows **Not downloaded yet**

Press the refresh arrow beside **Geo files**. If there’s no arrow, open **Geo files** in the group and press the arrow beside **Geosite.dat** for domains or **Geoip.dat** for IP addresses. The group shows the date and size when the file is ready.

### Use your own file

Open **My rules** › **Geo files**. Groups without their own address also use this file while **My rules** is on. Enter the file address or clear it to restore the built-in list. Tap or click outside the field, then press the refresh arrow. If the address is unreachable directly, [use a server or proxy](downloads.md).

[Check the group’s priority and scope](priority.md)
