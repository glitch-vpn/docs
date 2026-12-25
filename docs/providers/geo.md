# Geo databases

`geoip:de` matches an address list. `geosite:category-ads-all` matches a domain list.
Both look up a tag in a v2ray `.dat` file. If you build your own lists, publish the files
and name them in the [routing profile](routing.md).

```json
{
  "geoip": "https://example.com/geo/geoip.dat",
  "geosite": "https://example.com/geo/geosite.dat",
  "direct": ["geoip:de"],
  "reject": ["geosite:category-ads-all"]
}
```

## Which file a rule uses

Glitch chooses the source separately for `geoip` and `geosite`.

| Profile | Source |
|---|---|
| Your profile supplies an accepted URL | The file at that URL or a usable saved copy. For v2fly’s latest release URL, Glitch uses the included copy |
| URL omitted or [refused](routing.md#addresses-you-name) | The corresponding URL from the user’s enabled default group, if set |
| Neither supplies a URL | The v2fly files included with Glitch |

**A missing file or tag does not prevent a connection.** Glitch skips the affected rules.
Traffic follows the remaining rules and then **Catch All**. If you supply a valid URL and the download
fails, Glitch waits for your file. It never substitutes a different database for it.

Glitch reconnects automatically when all the files the session is waiting for arrive.

## Publishing the files

Use a separate URL for each file. Tag names and contents vary between builds. Check each tag against
the exact file you serve. Use up to 93 ASCII letters, digits, underscores or hyphens for a tag.
A `geosite` tag can also contain `!` after the first character. In a rule, `@` selects an attribute
and a leading `!` inverts a `geoip` match. See [rule entries](routing.md#rule-entries).

| Limit | Per file |
|---|---|
| Size | 150 MiB (157,286,400 bytes) |
| Redirects | Up to five, subject to the [address restrictions](routing.md#addresses-you-name) |
| Waiting for data | 15 seconds |
| Body download | 30 minutes |

Glitch checks `Content-Length` and also counts the bytes received. For a file over the limit,
the user can see **The geo database is too large to download**.

Glitch downloads the whole file and keeps the lists needed by enabled rules. A new rule that needs
a list missing from the saved copy can trigger another full download. To reduce mobile data use,
publish just the lists your profile needs.

## Updates and cache validators

Glitch checks your files when an enabled group needs them. While the app is running, it also
checks them on subscription refreshes, including `304` responses. Android background refreshes
update servers and rules but skip geo files. A disabled group alone triggers no geo downloads.
Network settings and recent failed attempts can delay a check.

When rules use the included files, Glitch checks for updates about every 30 days for `geoip`
and every 7 days for `geosite`. After a failed background update of an included file, Glitch
waits at least a day before another automatic attempt.

Give each file an `ETag` or `Last-Modified` and return `304 Not Modified` when it is unchanged.

```http
HTTP/1.1 200 OK
Content-Type: application/octet-stream
ETag: "geoip-42"
```

You can also publish a SHA-256 digest alongside your file. For `https://example.com/geo/geoip.dat`,
serve `https://example.com/geo/geoip.dat.sha256`. Keep the response within 4 KiB. Start it with
the 64 hexadecimal digits of the digest, optionally followed by whitespace and the filename.
To generate the file, run this in the directory you publish.

```sh
sha256sum geoip.dat > geoip.dat.sha256
```

When Glitch has the lists it needs, it checks the digest first. A match saves the request for the
database. Otherwise Glitch requests the file with any stored HTTP validators. Without a usable
digest or validators, expect another full download.

## Check your own file

Choose a file or enter its URL. Paste one rule per line or a JSON profile and select **Measure**.
The checker reports missing tags and estimates how much of the file Glitch keeps.

For JSON profiles, the checker reads the top-level rule lists and the `match` lists of
[named routes](routing.md#route-by-server-name). It checks base tags only, without `@` attributes.

Files selected from disk stay in the browser. A URL works only if the host allows cross-origin
requests. If the browser cannot fetch the file, download it and select it from disk.

<div data-geo-slice markdown="0">
  <p><label for="geo-site-url"><strong>geosite.dat</strong></label><br>
    <input type="url" id="geo-site-url" data-geo-url="geosite" style="width:100%"
           placeholder="https://example.com/geo/geosite.dat"><br>
    <small>or from disk:</small> <input type="file" data-geo-file="geosite"></p>

  <p><label for="geo-ip-url"><strong>geoip.dat</strong></label><br>
    <input type="url" id="geo-ip-url" data-geo-url="geoip" style="width:100%"
           placeholder="https://example.com/geo/geoip.dat"><br>
    <small>or from disk:</small> <input type="file" data-geo-file="geoip"></p>

  <p><label for="geo-rules"><strong>Rules</strong></label><br>
    <textarea id="geo-rules" data-geo-rules rows="6" style="width:100%" placeholder="geosite:category-ads-all
geoip:de"></textarea></p>

  <p><button type="button" class="md-button md-button--primary" data-geo-run>Measure</button></p>

  <div class="admonition info">
    <p class="admonition-title">Measurement</p>
    <div data-geo-out><p>Nothing measured yet.</p></div>
  </div>
</div>
