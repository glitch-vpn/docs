# Geo databases

`geoip:ru` and `geosite:category-ads-all` are names of lists inside two files, `geoip.dat` and `geosite.dat`, in
the v2ray format. Name the files you wrote your [routing profile](routing.md) for:

```json
{
  "geoip": "https://example.com/geo/geoip.dat",
  "geosite": "https://example.com/geo/geosite.dat"
}
```

If you name none, your rules read the user's default files: v2fly's, unless the user changed them. The same
happens when an address breaks the rules in [Addresses you name](routing.md#addresses-you-name).

## A tag only means something inside the file you name

Each builder names its lists as it likes. A tag from one build can be missing from another, or hold other
entries there.

| You write | `v2fly` | `Loyalsoldier/v2ray-rules-dat` | `DigneZzZ/routing` |
|---|---|---|---|
| `geoip:ru` | works | works | works |
| `geosite:category-ru` | works | works | works |
| `geosite:category-ads-all` | works | works | **absent**, the list is named `category-ads` |
| `geosite:category-tr` | absent | absent | absent |

The client marks a rule whose tag is missing and leaves it out when the user connects. That traffic then
follows your other rules or the user's Catch All.

Check your tags [against the file you name](#check-your-own-file). If you build your own, publish the names of
its lists.

## Publish a validator so clients skip unchanged downloads

The client fetches your files when your profile arrives and checks them on every update of the subscription, also
while the user has your group switched off. Without a validator it downloads the whole file each time.

Any one of these is enough:

- an `ETag` or `Last-Modified` header on the file. GitHub releases send one, `/latest/` links included;
- a `<file>.sha256` next to the `.dat`: the 64-character hex digest, alone or first on the line, as `sha256sum`
  prints it.

```
38c25fea171323e0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4
```

## Keep the file small

The client stores only the lists your rules name, but it has to download the whole file to get them, each time
the file changes and often over mobile data. A rule that names a new list downloads the file again.

- Publish only the lists your rules use. That is a few hundred kilobytes instead of twenty megabytes.
- Look at the size of your ad-block list. Two builds of the same list can differ a hundredfold.

## Check your own file

Give a `.dat`, by URL or from disk, and paste your routing profile or one rule per line. The page shows which
tags are missing and how much of the file the client keeps.

The files stay in your browser. A URL works when its host allows cross-origin reads: GitHub's raw files
do, its release files do not. If it fails, download the file and pick it from disk.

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
    <textarea id="geo-rules" data-geo-rules rows="6" style="width:100%" placeholder="geosite:category-ru
geosite:category-ads-all
geoip:ru

— or paste the whole profile JSON"></textarea></p>

  <p><button type="button" class="md-button md-button--primary" data-geo-run>Measure</button></p>

  <div class="admonition info">
    <p class="admonition-title">Measurement</p>
    <div data-geo-out><p>Nothing measured yet.</p></div>
  </div>
</div>

## Files over 150 MiB are refused

The limit is per file. In the settings the user sees ""The geo database is too large to download"" next to the
file, with its size. Rules that need the file are left out until the client gets one it accepts.

The client reads `Content-Length` first and does not start a download over the limit. Without that header it
stops when the limit is passed.

### If your list is that big, apply it on your servers

Your servers see all traffic that goes through the VPN, so they can block or redirect it from one copy of the
list. A change there works at once. A list on the client is as old as its last update.

Leave the client the one decision your servers cannot make: which traffic enters the VPN at all. A country and a
few categories cover that.
