# Emblem

Custom icons for your Finder sidebar folders.

![macOS](https://img.shields.io/badge/macOS-14.0+-blue)
![Swift](https://img.shields.io/badge/Swift-5.9-orange)
![License](https://img.shields.io/badge/License-MIT-green)

macOS shows every sidebar Favorite with the same generic folder icon. Emblem lets you pick an SF Symbol or import your own icon for each folder. Give `~/Projects` a hammer and `~/Music` a waveform to tell them apart at a glance.

## How it works

macOS has no supported API for sidebar folder icons. Like [SidebarFavorites](https://github.com/ivg-design/SidebarFavorites), Emblem generates one background app per favorite. Each app embeds a Finder Sync extension whose `CFBundleSymbolName` supplies the icon. Emblem generates, signs, and registers these apps for you. It then guides you through enabling the extension and dragging the folder into the sidebar. See [docs/HOW-IT-WORKS.md](docs/HOW-IT-WORKS.md) for details.

The generated apps are self-sufficient — Emblem doesn't need to stay running.

## Install

### Homebrew

Requires macOS 14 or later:

```sh
brew install --cask kevincorvallis/tap/emblem
```

The current release includes a signed, notarized app.

### Build from source

Requires Xcode 15+ and [XcodeGen](https://github.com/yonaskolb/XcodeGen):

```bash
git clone https://github.com/kevincorvallis/Emblem.git && cd Emblem
brew install xcodegen
xcodegen generate
xcodebuild -scheme Emblem -configuration Release build
# Product: DerivedData .../Release/Emblem.app — copy to /Applications
```

### Download

Download the DMG from [Releases](https://github.com/kevincorvallis/Emblem/releases/latest), then move Emblem into Applications. Tagged releases build a DMG through GitHub Actions. The [Homebrew tap](https://github.com/kevincorvallis/homebrew-tap) pins each download and its checksum.

## Usage

1. **Add a favorite** — click `+` or drag a folder from Finder onto the window.
2. **Pick an icon** — search the full SF Symbols catalog, or import an SF Symbol template SVG.
3. **Follow the setup steps** to enable the icon extension, add the folder, and restart Finder.

### Custom SVG icons

1. Export a blank SF Symbol template from the add sheet.
2. Draw your glyph inside the Regular-S guides in a single color.
3. Set a symbol name in the `descriptive-name` field.
4. Import the template into Emblem.

## Limitations (macOS, not Emblem)

- **Cloud folders** (iCloud Drive, Google Drive, Dropbox — anything under `~/Library/CloudStorage`) can't get FinderSync sidebar icons. Emblem detects these and can create a symlink workaround.
- **Desktop / Documents / Downloads** are TCC-protected; icons may not appear unless the icon app has Full Disk Access.
- **Finder caches icons** aggressively — the setup flow's "Restart Finder" step handles this.
- Each icon needs its own generated app; they live in `~/Library/Application Support/Emblem/Apps/`. Settings → Maintenance → "Uninstall All" removes every trace.

## Credits

- Engine approach from [ivg-design/SidebarFavorites](https://github.com/ivg-design/SidebarFavorites) (MIT), refined and rewritten
- Original technique discovered by [rknightuk/custom-finder-sidebar-icons](https://github.com/rknightuk/custom-finder-sidebar-icons)

## License

MIT — see [LICENSE](LICENSE). SF Symbols is a trademark of Apple Inc.; this project is not affiliated with Apple.
