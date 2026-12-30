# Emblem

Custom icons for your Finder sidebar folders.

![macOS](https://img.shields.io/badge/macOS-14.0+-blue)
![Swift](https://img.shields.io/badge/Swift-5.9-orange)
![License](https://img.shields.io/badge/License-MIT-green)

macOS shows every sidebar Favorite with the same generic folder icon. Emblem lets you pick an SF Symbol or import your own icon for each folder. Give `~/Projects` a hammer and `~/Music` a waveform to tell them apart at a glance.

## How it works

macOS has no supported API for sidebar folder icons. Like [SidebarFavorites](https://github.com/ivg-design/SidebarFavorites), Emblem generates one background app per favorite. Each app embeds a Finder Sync extension whose `CFBundleSymbolName` supplies the icon. Emblem generates, signs, and registers these apps for you. It then guides you through enabling the extension and dragging the folder into the sidebar. See [docs/HOW-IT-WORKS.md](docs/HOW-IT-WORKS.md) for details.

Those apps work on their own, so you can quit Emblem after setup.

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
# Copy Emblem.app from DerivedData/.../Release to /Applications
```

### Download

Download the DMG from [Releases](https://github.com/kevincorvallis/Emblem/releases/latest), then move Emblem into Applications. Tagged releases build a DMG through GitHub Actions. The [Homebrew tap](https://github.com/kevincorvallis/homebrew-tap) pins each download and its checksum.

## Usage

1. Click `+`, or drag a folder from Finder onto the window.
2. Pick an icon from the SF Symbols catalog, or import your own SVG.
3. Follow the setup steps to turn on the icon extension, add the folder and restart Finder.

### Custom SVG icons

1. Export a blank SF Symbol template from the add sheet.
2. Draw your glyph inside the Regular-S guides in a single color.
3. Set a symbol name in the `descriptive-name` field.
4. Import the template into Emblem.

## Limits that come from macOS

- **Cloud folders** (iCloud Drive, Google Drive, Dropbox and anything else in `~/Library/CloudStorage`) can't have sidebar icons. Emblem spots these and can make a symlink to work around it.
- **Desktop, Documents and Downloads** are protected by macOS. Their icons may not show up unless you give the icon app Full Disk Access.
- **Finder holds on to old icons.** The "Restart Finder" step in setup takes care of this.
- **Each icon needs its own small app.** They live in `~/Library/Application Support/Emblem/Apps/`. To remove them all, go to Settings → Maintenance → "Uninstall All".

## Credits

- [rknightuk/custom-finder-sidebar-icons](https://github.com/rknightuk/custom-finder-sidebar-icons) found the original trick.
- [ivg-design/SidebarFavorites](https://github.com/ivg-design/SidebarFavorites) (MIT) showed how to do it with one app per icon. Emblem is a rewrite of that idea.

## License

[MIT](LICENSE). SF Symbols is a trademark of Apple Inc. This project isn't affiliated with Apple.
