---
hide:
  - toc
---

# Use the VPN for one site

If you only need the VPN for your work portal, add its domain. The portal and its subdomains will use the VPN. Other sites will open directly by default.

On Android TV, you can only [choose whole apps for the VPN](only-selected.md#tv).

=== "Android"

    <!-- film only-site -->

    ### Switch routing modes

    Open **Settings** › **Routing** and select **Selected only**.

    ### Enter the portal’s domain

    Tap **Add rule** › **Site**. For an address like `https://work.example.com/login`, enter just `work.example.com`.

    ### Add the site

    Leave **Through VPN** selected and tap **Add**.

    ### Open the portal

    You should see the domain under **Through VPN**. With the VPN on, open the portal in your browser.

    <!-- /film -->

=== "Windows"

    <!-- film only-site-windows -->

    ### Switch routing modes

    Open **Settings** › **Routing** and select **Selected only**.

    ### Enter the portal’s domain

    Click **Add rule** › **Site**. For an address like `https://work.example.com/login`, enter just `work.example.com`.

    ### Add the site

    Leave **Through VPN** selected and click **Add**.

    ### Open the portal

    You should see the domain under **Through VPN**. With the VPN on, open the portal in your browser.

    <!-- /film -->

??? question "Where’s the Selected only mode?"
    Turn off **Advanced settings** in **Settings** on your phone or **Settings** › **General** on Windows. Then go back to **Routing**.

??? question "The portal loads. Why can’t I sign in?"
    Check the address of the sign-in page. The rule already covers `login.work.example.com`. If you see `login.example.com`, add that domain separately.

??? question "Why do other sites in my Android browser use the VPN too?"
    If you added the browser to **Through VPN**, it uses the VPN for every site by default. To use the portal rule in all browsers, select **×** next to each app in that list. Keep the portal’s domain.

??? question "How do I use the VPN for everything again?"
    Go back to **Routing** and select **All through VPN**. On your phone and on Windows, Glitch hides the **Through VPN** list but keeps your rules. Select **Selected only** to see the list again. If a site or app still connects directly, [check which rules apply](priority.md).

[Other routing rules](routing.md)
