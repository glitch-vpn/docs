---
hide:
  - toc
---

# Install or update Glitch

Open [Glitch releases](https://github.com/glitch-vpn/glitch/releases). Choose the latest stable version and expand *Assets*. The version in the file name changes with each release.

=== "Android"

    <!-- film install 0 2 6 10 -->

    ### Choose an APK

    Check the Android architecture in the device specifications. Match it to the end of the file name.

    - 64-bit ARM · `-arm64-v8a.apk`
    - 32-bit ARM · `-armeabi-v7a.apk`
    - 64-bit Intel or AMD · `-x86_64.apk`

    ### Install

    Open the downloaded APK. If Android asks, allow the browser or file manager that opened it to install apps from this source. Go back, confirm installation and open Glitch.

    ### Check for a new version

    In **Settings**, scroll to **About**. Tap **Check now** or, if a version is already listed, **What's new**. Read the changes and tap **Update**.

    ??? question "Installed from Google Play?"
        Finish the update in Google Play when it opens.

    ### Install the update

    If asked, tap **Open settings**, allow installs from Glitch and go back. After the download, read what will happen to the VPN. Tap **Install** and confirm in Android. Reopen Glitch and check the connection.

    <!-- /film -->

=== "Windows"

    <!-- film install-windows 0 3 8 13 -->

    ### Installer or ZIP

    For a regular installation on 64-bit Windows, download the `.exe`, for example `Glitch-1.0.0.exe`. The installer needs administrator permission and sets up the VPN service for all users.

    ### Run Setup

    Choose the installer language and approve the Windows prompt when asked. Choose whether to create a desktop shortcut. Install, leave Glitch selected to launch and finish.

    ### Run a portable copy

    For a portable copy, extract the entire `-portable.zip` to a writable folder. Leave the `portable` file beside `glitch.exe` and run `glitch.exe`. A VPN connection asks for administrator rights even if the service is installed.

    ??? question "Can someone read my servers?"
        Anyone with the drive can read the portable copy’s `userdata` folder, including server keys. Keep it private. The installed copy encrypts its database.

    ### Install a new version

    In **Settings** › **About**, click **Check now** or **What's new**, then **Update**. On GitHub download the new `.exe` and run it over the installed version. Setup closes a running copy and opens it again. Check that the VPN reconnects.

    ??? question "Updating the ZIP?"
        Disconnect and quit Glitch from the tray. Extract the new ZIP into a fresh folder. Copy your old `userdata` folder beside the new `glitch.exe` before starting it. Check your servers before removing the old copy.

    <!-- /film -->

=== "Android TV"

    <!-- film install-tv 0 3 8 12 -->

    ### Get the APK without a store

    On a computer, choose the APK for the TV’s Android system. Use `-armeabi-v7a.apk` for 32-bit ARM, `-arm64-v8a.apk` for 64-bit ARM or `-x86_64.apk` for x86-64. A 64-bit TV processor can run 32-bit Android.

    ### Open the file on the TV

    Copy the APK to a USB drive and plug it into the TV. Open the file with the TV’s file manager. If prompted, allow installs from that file manager, press Back and confirm installation. Open Glitch.

    ### Check for updates

    In Glitch open **Settings** › **About**, press Right and select **Check for updates** with OK. When a new version appears, choose **Update**.

    ### Allow Glitch to install

    If asked, choose **Open settings**, enable Glitch and press Back. After the download choose **Install** and confirm in Android. Open Glitch and check the VPN.

    ??? question "Settings didn’t open?"
        On the TV try Settings › Device Preferences › Security & restrictions › Unknown sources. Enable Glitch. The names vary by TV.

    <!-- /film -->

??? question "Can I update during a VPN session?"
    Installation interrupts the connection. Choose **Later** if you need it now. On Android, the install screen tells you whether Glitch will reconnect automatically. If it doesn’t, open Glitch and connect again.

[Add a subscription and connect](connect.md) · [Add your own servers](own-servers.md)
