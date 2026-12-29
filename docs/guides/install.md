---
hide:
  - toc
---

# Install or update Glitch

To install Glitch for the first time, open [Glitch releases](https://github.com/glitch-vpn/glitch/releases) and expand *Assets* under the latest release. If you already have Glitch, you can check for updates in the app.

??? question "What does Pre-release mean?"
    It’s a test version. If you have rc.5 or earlier, you need one manual update. Download and install rc.6 from the releases page.

    To get notified about release candidates as well as stable releases, open [**Settings** › **Notifications**](notifications.md#updates) and turn on **Test versions** below **App updates**.

    The switch is on by default in a release candidate and off in a stable release. If you change it, Glitch remembers your choice.

=== "Android"

    <!-- film install -->

    ### Choose an APK

    If you’re unsure which file to choose, download `Glitch-<version>-universal.apk` (about 120 MB). It works on any supported Android phone. On your first in-app update, Glitch automatically downloads the smaller APK for your phone.

    ??? question "Which smaller file can I use?"
        For most phones, download the file ending in `-arm64-v8a.apk`. If Android reports that it’s incompatible, download `-armeabi-v7a.apk` for 32-bit ARM. For 64-bit Intel or AMD, use `-x86_64.apk`.

    ### Install Glitch

    Open the APK you downloaded. Android may ask whether your browser or file manager can install apps. Allow installs from the app you used to open the file, then go back. Confirm the installation and open Glitch.

    ### Check for a new version

    Open **Settings** and scroll down to **About**. Tap **Check now**. If Glitch has already found an update, you’ll see **What's new** instead. If an update is available, review the changes and tap **Update**.

    ??? question "What if I installed Glitch from Google Play?"
        Tap **Update** in Glitch. When Google Play opens, finish the update there.

    ### Install the update

    If Glitch asks for permission, tap **Open settings**, allow installs from Glitch and go back to the app. When the download finishes, confirm the update in Android. If you dismissed the prompt, tap **Install** in Glitch to bring it back. After the update, reopen Glitch and check your VPN connection.

    <!-- /film -->

=== "Windows"

    <!-- film install-windows -->

    ### Download the installer

    For a regular installation on 64-bit Windows, download the file ending in `.exe`. The installer needs administrator permission and sets up the VPN service for all users.

    ??? question "What if Edge says the file isn’t commonly downloaded?"
        Check that you downloaded the installer from the Glitch releases page. If you trust the file, open the menu beside it in Downloads and choose *Keep*, then *Keep anyway* if prompted.

    ### Run Setup

    Open the downloaded file. The installer has no digital signature. If you see *Windows protected your PC*, click *More info*. Windows lists *Unknown publisher*. Check the file name and click *Run anyway* only if you downloaded this installer from the Glitch release page.

    Approve the administrator prompt and choose the installer language. Choose whether to create a desktop shortcut and click *Install*. Leave *Launch Glitch* checked and click *Finish*.

    ### Update Glitch on Windows

    Go to **Settings** › **About**. Click **Check now** or, if Glitch has already found an update, **What's new**. If an update is available, click **Update** to open the release on GitHub. Download and run the new `.exe` without uninstalling Glitch. Setup closes the running app and opens it again. If your VPN was on, check that it reconnects.

    <!-- /film -->

    ??? question "What if Windows can’t reach GitHub?"
        Connect to the VPN. If the automatic check failed outside the VPN, Glitch tries once more through it. You can also click **Check now** under **About**.

    ??? question "Can I run Glitch without installing it?"
        Yes. Download the file ending in `-portable.zip` and extract the whole archive to a folder you can save files to. Leave the `portable` file next to `glitch.exe` and run `glitch.exe`. You’ll need administrator rights to connect to the VPN, even if the service is installed.

        The portable copy stores its data without encryption. Anyone who can open its `userdata` folder can read your server keys. Keep that folder private. The installed copy encrypts its database.

    ??? question "How do I update the portable copy without losing my servers?"
        Disconnect the VPN. Look for the Glitch icon next to the clock. If it’s hidden, click the arrow there. Right-click the icon and choose *Quit Glitch*.

        Extract the new ZIP to a separate folder. Copy `userdata` from the old folder into the new one, next to `glitch.exe`. Run the new copy and make sure your servers are there before you delete the old folder.

=== "Android TV"

    <!-- film install-tv -->

    ### Choose an APK for your TV

    If you’re unsure which file to download, choose `Glitch-<version>-universal.apk` (about 120 MB). If your TV is low on space, try `-armeabi-v7a.apk` first. Even TVs with a 64-bit processor can run 32-bit Android.

    ??? question "What if the smaller APK is incompatible?"
        If Android says the file is incompatible, download `-arm64-v8a.apk` for ARM or `-x86_64.apk` for Intel or AMD.

    ### Open the file on the TV

    Copy the APK to a USB drive and plug it into the TV. Open the file with the TV’s file manager. If prompted, allow installs from that file manager, press Back and confirm installation. Open Glitch.

    ### Check for updates

    In Glitch, go to **Settings** › **About** and press Right on your remote. Highlight **Check for updates** and press OK. If there’s a new version, select **Update**.

    ### Install the update

    If Glitch asks for permission, select **Open settings**, allow installs from Glitch and press Back. When the download finishes, confirm the update in Android. If you dismissed the prompt, select **Install** in Glitch to open it again. After the update, reopen Glitch and check your VPN connection.

    ??? question "How do I allow installs if Settings won’t open?"
        On the TV open Settings › Device Preferences › Security & restrictions › Unknown sources. Enable Glitch. The names vary by TV.

    <!-- /film -->

??? question "What if Glitch can’t open my saved data?"
    [Check which recovery options you have](not-working.md#saved) before choosing **Start over**. Confirming with **Delete data** removes your subscriptions, servers, rules and settings from this device.

??? question "Will updating Glitch interrupt my VPN connection?"
    Yes. The VPN disconnects during installation. If you need to stay connected, select **Later** when Glitch offers the update.

    If the VPN was on and you dismissed the Android prompt, the Glitch update window tells you whether the VPN will reconnect automatically.

[Connect with a subscription link](connect.md) · [Add and edit your own servers](own-servers.md)
