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

## Text for a bot

Send the subscription URL in its own message so the user can copy it in one step.
For a Telegram button, link to the HTTPS page containing **Open in Glitch**.

```text
https://sub.example.com/abc123token
```

Send the instructions separately. These steps are for first setup. For an existing installation,
link to [Add another subscription](../guides/subscriptions.md).

=== "English"

    ```text
    1. Install Glitch from https://github.com/glitch-vpn/glitch/releases
    2. Copy the subscription link in the previous message.
    3. Open Glitch and choose Paste link or config. Select Paste, then Add.
    4. When the servers appear, select Done. Finish setup and choose CONNECT.

    https://glitch-vpn.github.io/docs/guides/connect/
    ```

=== "Russian"

    ```text
    1. Установите Glitch с https://github.com/glitch-vpn/glitch/releases
    2. Скопируйте ссылку на подписку из предыдущего сообщения.
    3. Откройте Glitch и выберите «Вставить ссылку или конфиг». Нажмите «Вставить», затем «Добавить».
    4. Когда появятся серверы, нажмите «Готово». Завершите настройку и нажмите «ПОДКЛЮЧИТЬ».

    https://glitch-vpn.github.io/docs/ru/guides/connect/
    ```

## Guides to link to

| Question | English | Russian |
|---|---|---|
| How do I connect? | [Connect](../guides/connect.md) | [Подключение](../../ru/guides/connect/) |
| Why can’t I connect? | [Troubleshooting](../guides/not-working.md) | [Если не работает](../../ru/guides/not-working/) |
| How do I update after paying? | [Subscriptions](../guides/subscriptions.md) | [Подписки](../../ru/guides/subscriptions/) |
| How do I add a subscription on TV? | [TV setup](../guides/tv.md) | [Телевизор](../../ru/guides/tv/) |
