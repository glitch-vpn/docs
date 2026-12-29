# A button for your users

## Website

Put the button beside a copyable subscription URL and a setup guide. Replace both occurrences of
`https://sub.example.com/abc123token` with the same private URL for that user.

```html
<a href="glitch://add/https://sub.example.com/abc123token">Open in Glitch</a>
<p>Subscription link: <code>https://sub.example.com/abc123token</code></p>
<a href="https://glitch-vpn.github.io/docs/guides/connect/">How to connect</a>
```

The button opens the installed app for confirmation. For a URL with query parameters,
[encode the button payload](deep-links.md#subscription-url-with-a-query) and leave the copyable
URL in its original form. If the button doesn’t open Glitch, the user can install the app and paste the URL.

## Remnawave subscription page

In Subpage Builder, add the Android object to `platforms.android.apps` and the Windows object
to `platforms.windows.apps`. Keep the other apps in each array. The examples use the default
icons and languages. If you added a language, include it in every `title`, `description` and `text`.

Leave `{{SUBSCRIPTION_LINK}}` as written. Remnawave fills it in for each user.

=== "Android"

    ```json
    {
      "name": "Glitch",
      "svgIconKey": "Android",
      "featured": false,
      "blocks": [
        {
          "title": {"en": "Set up Glitch", "ru": "Настройка Glitch", "zh": "设置 Glitch", "fa": "راه‌اندازی Glitch", "fr": "Configurer Glitch"},
          "description": {"en": "If you’re unsure which APK to install, choose the file ending in -universal.apk. Then open the link in Glitch.", "ru": "Если не знаете, какой APK установить, выберите файл с окончанием -universal.apk. Затем откройте ссылку в Glitch.", "zh": "安装适合您设备的 APK，然后在 Glitch 中打开链接。", "fa": "فایل APK مناسب دستگاه خود را نصب کنید، سپس پیوند را در Glitch باز کنید.", "fr": "Installez l’APK adapté à votre appareil, puis ouvrez le lien dans Glitch."},
          "svgIconKey": "CloudDownload",
          "svgIconColor": "blue",
          "buttons": [
            {
              "type": "external",
              "link": "https://github.com/glitch-vpn/glitch/releases",
              "svgIconKey": "DownloadIcon",
              "text": {"en": "Download Glitch", "ru": "Скачать Glitch", "zh": "下载 Glitch", "fa": "دانلود Glitch", "fr": "Télécharger Glitch"}
            },
            {
              "type": "subscriptionLink",
              "link": "glitch://import/{{SUBSCRIPTION_LINK}}",
              "svgIconKey": "Plus",
              "text": {"en": "Open in Glitch", "ru": "Открыть в Glitch", "zh": "在 Glitch 中打开", "fa": "باز کردن در Glitch", "fr": "Ouvrir dans Glitch"}
            }
          ]
        }
      ]
    }
    ```

=== "Windows"

    ```json
    {
      "name": "Glitch",
      "svgIconKey": "Windows",
      "featured": false,
      "blocks": [
        {
          "title": {"en": "Set up Glitch", "ru": "Настройка Glitch", "zh": "设置 Glitch", "fa": "راه‌اندازی Glitch", "fr": "Configurer Glitch"},
          "description": {"en": "Run the installer, then open the link in Glitch.", "ru": "Запустите установщик, затем откройте ссылку в Glitch.", "zh": "运行安装程序，然后在 Glitch 中打开链接。", "fa": "نصب‌کننده را اجرا کنید، سپس پیوند را در Glitch باز کنید.", "fr": "Lancez le programme d’installation, puis ouvrez le lien dans Glitch."},
          "svgIconKey": "CloudDownload",
          "svgIconColor": "blue",
          "buttons": [
            {
              "type": "external",
              "link": "https://github.com/glitch-vpn/glitch/releases",
              "svgIconKey": "DownloadIcon",
              "text": {"en": "Download Glitch", "ru": "Скачать Glitch", "zh": "下载 Glitch", "fa": "دانلود Glitch", "fr": "Télécharger Glitch"}
            },
            {
              "type": "subscriptionLink",
              "link": "glitch://import/{{SUBSCRIPTION_LINK}}",
              "svgIconKey": "Plus",
              "text": {"en": "Open in Glitch", "ru": "Открыть в Glitch", "zh": "在 Glitch 中打开", "fa": "باز کردن در Glitch", "fr": "Ouvrir dans Glitch"}
            }
          ]
        }
      ]
    }
    ```

Remnawave’s default `Fallback Base64` rule supplies a [base64 list of links](subscription.md#body-formats)
to clients that match no earlier rule. Glitch reads that list. If you customize the rules,
use `XRAY_BASE64` for requests whose `User-Agent` starts with `Glitch/`. Glitch does not display
a separate `serverDescription`. Put the identifying text in the server name.

## Text for a bot

Send the subscription URL in its own message so the user can copy it in one step.
For a Telegram button, link to the HTTPS page containing *Open in Glitch*.
Glitch can also [import a link from the page’s URL](deep-links.md#a-bot-button-that-opens-a-web-page) if the user copies it.

```text
https://sub.example.com/abc123token
```

Send the instructions separately. These steps are for first setup on Android phones and Windows.
For an existing installation, link to [Add another subscription](../guides/subscriptions.md).

=== "English"

    ```text
    1. Install Glitch from https://github.com/glitch-vpn/glitch/releases
       On Android, if you’re unsure which file to choose, download the one ending in -universal.apk.
    2. Copy the subscription link in the previous message.
    3. Open Glitch and choose Paste link or config. Select Paste, then Add.
    4. When the servers appear, select Done. Finish setup and choose CONNECT.
    5. On Android, select Continue. Check that the VPN request names Glitch and select OK if you agree.
    6. Look for DISCONNECT and a running timer.

    https://glitch-vpn.github.io/docs/guides/connect/
    ```

=== "Russian"

    ```text
    1. Установите Glitch с https://github.com/glitch-vpn/glitch/releases
       Если не знаете, какой файл скачать для Android, выберите файл с окончанием -universal.apk.
    2. Скопируйте ссылку на подписку из предыдущего сообщения.
    3. Откройте Glitch и выберите «Вставить ссылку или конфиг». Нажмите «Вставить», затем «Добавить».
    4. Когда появятся серверы, нажмите «Готово». Завершите настройку и нажмите «ПОДКЛЮЧИТЬ».
    5. На Android нажмите «Продолжить». Проверьте, что в запросе на подключение к VPN указано приложение Glitch. Если согласны, нажмите «ОК».
    6. На главной появится кнопка «ОТКЛЮЧИТЬ» и запустится таймер.

    https://glitch-vpn.github.io/docs/ru/guides/connect/
    ```

## Guides to link to

| Question | English | Russian |
|---|---|---|
| How do I connect? | [Connect with a subscription link](../guides/connect.md) | [Как подключиться к VPN по ссылке](../../ru/guides/connect/) |
| Why can’t I connect? | [The VPN won’t connect or websites won’t load](../guides/not-working.md) | [VPN не подключается или сайты не открываются](../../ru/guides/not-working/) |
| How do I update after paying? | [Update, add or delete a subscription](../guides/subscriptions.md) | [Как обновить, добавить или удалить подписку](../../ru/guides/subscriptions/) |
| How do I add a subscription on TV? | [Send a subscription to Android TV](../guides/tv.md) | [Как передать подписку на Android TV](../../ru/guides/tv/) |
