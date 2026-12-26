---
hide:
  - toc
---

# Install or update Glitch

Open [Glitch releases](https://github.com/glitch-vpn/glitch/releases). Expand *Assets* under the newest release.

??? question "What does Pre-release mean?"
    It’s a test version. Glitch checks for stable updates only. Download test versions from the releases page.

??? question "Already have Glitch 0.4 on Android?"
    Install Glitch alongside 0.4. Your sign-in doesn’t carry over. [Add a subscription link and connect](connect.md) before removing 0.4.

=== "Android"

    <!-- film install 0 2 6 10 -->

    ### Choose an APK

    For most phones, download the file ending in `-arm64-v8a.apk`. If Android reports that it’s incompatible, download `-armeabi-v7a.apk` for 32-bit ARM. For 64-bit Intel or AMD, use `-x86_64.apk`.

    ### Install

    Open the downloaded APK. If Android asks, allow the browser or file manager that opened it to install apps from this source. Go back, confirm installation and open Glitch.

    ### Check for a new version

    In **Settings**, scroll to **About**. Tap **Check now** or, if a version is already listed, **What's new**. If an update is available, read the changes and tap **Update**.

    ??? question "Installed from Google Play?"
        Finish the update in Google Play when it opens.

    ### Install the update

    If asked, tap **Open settings**, allow installs from Glitch and go back. The install screen tells you whether the VPN will reconnect automatically. Tap **Install** and confirm in Android. Reopen Glitch and check the connection.

    <!-- /film -->

=== "Windows"

    <!-- film install-windows 0 3 8 -->

    ### Download the installer

    For a regular installation on 64-bit Windows, download the file ending in `.exe`. The installer needs administrator permission and sets up the VPN service for all users.

    ??? question "Edge says the file isn’t commonly downloaded?"
        Check that the file came from Glitch releases. In Downloads, open the menu beside the file and choose *Keep*, then *Keep anyway* if prompted.

    ### Run Setup

    Open the downloaded file. The installer is unsigned. If you see *Windows protected your PC*, click *More info*. Windows lists *Unknown publisher*. Check the file name and click *Run anyway* only if you downloaded this installer from the Glitch release page.

    Approve the administrator prompt and choose the installer language. Choose whether to create a desktop shortcut and click *Install*. Leave *Launch Glitch* checked and click *Finish*.

    ### Install a new version

    In **Settings** › **About**, click **Check now** or **What's new**. If a new version appears, click **Update**. On GitHub download the new `.exe` and run it over the installed version. Setup closes a running copy and opens it again. If the VPN was on, check that it reconnects.

    <!-- /film -->

    ??? question "How do I run the portable ZIP instead?"
        Download and extract the entire `-portable.zip` to a writable folder. Leave the `portable` file beside `glitch.exe` and run `glitch.exe`. A VPN connection asks for administrator rights even if the service is installed.

        Anyone with the drive can read the portable copy’s `userdata` folder, including server keys. Keep it private. The installed copy encrypts its database.

    ??? question "Updating the ZIP?"
        Disconnect and quit Glitch from the tray. Extract the new ZIP into a fresh folder. Copy your old `userdata` folder beside the new `glitch.exe` before starting it. Check your servers before removing the old copy.

=== "Android TV"

    <!-- film install-tv 0 3 8 12 -->

    ### Get the APK without a store

    If you’re unsure which file to use, download `-armeabi-v7a.apk` on a computer first. Even TVs with a 64-bit processor can run 32-bit Android. For 64-bit Android, choose `-arm64-v8a.apk` on ARM or `-x86_64.apk` on Intel or AMD.

    ### Open the file on the TV

    Copy the APK to a USB drive and plug it into the TV. Open the file with the TV’s file manager. If prompted, allow installs from that file manager, press Back and confirm installation. Open Glitch.

    ### Check for updates

    In Glitch open **Settings** › **About**, press Right and select **Check for updates** with OK. When a new version appears, choose **Update**.

    ### Allow Glitch to install

    If asked, choose **Open settings**, enable Glitch and press Back. After the download choose **Install** and confirm in Android. Open Glitch and check the VPN.

    ??? question "Settings didn’t open?"
        On the TV open Settings › Device Preferences › Security & restrictions › Unknown sources. Enable Glitch. The names vary by TV.

    <!-- /film -->

??? question "Can I update during a VPN session?"
    Installation interrupts the connection. To keep the VPN running, choose **Later** when Glitch offers an update.

[Add a subscription and connect](connect.md) · [Add your own servers](own-servers.md)
