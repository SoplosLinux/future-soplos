# Future Soplos

![Version](https://img.shields.io/badge/version-1.0.0--1-blue)
![License](https://img.shields.io/badge/license-GPL--3.0-green)
![Platform](https://img.shields.io/badge/platform-Linux-lightgrey)
![Format](https://img.shields.io/badge/cursors-SVG%20%2B%20XCursor-orange)

The [Future cursors](https://github.com/yeyushengfan258/Future-cursors) in the
colors of Soplos Linux, with a scalable SVG version.

![Future cursors and Future Soplos](screenshots/preview.png)

## Why

GNOME 51.0 draws the pointer itself and loads only scalable (SVG) cursor
themes: a theme with XCursor files only is replaced by the fallback of GNOME.
Mutter 51.1 accepts XCursor themes again. Future Soplos carries both formats, so
it works with GNOME 51.0 and with every program that reads XCursor.

| Folder | Format | Used by |
|--------|--------|---------|
| `cursors_scalable/` | SVG and a `metadata.json` per cursor | GNOME Shell 51, KDE Plasma |
| `cursors/` | XCursor, 24, 30, 36 and 48 | Xfce, X11 programs and older desktops |

## Colors

| Future | Future Soplos |
|--------|---------------|
| Yellow: the tail of the pointer, badges, dots and the wait animation | Soplos orange `#ff7d2e` |
| Red of the forbidden cursors | Soplos red `#ef5a33` |

White, black and grays are the same.

## Installation

### Debian package

```bash
sudo apt install ./future-soplos-cursors_1.0.0-1_all.deb
```

It installs the theme in `/usr/share/icons/Future-cursors/` and depends on no
other package. Then choose **Future Soplos** in the cursor settings of the
desktop. On GNOME, from a terminal:

```bash
gsettings set org.gnome.desktop.interface cursor-theme 'Future-cursors'
```

## Replacing the Future cursors

Soplos Linux came with the Future cursors in `/usr/share/icons/Future-cursors`,
and its settings use that name. The package installs Future Soplos in that same
folder, removing the old cursors, so every setting that asks for
`Future-cursors` gets the new ones and the theme is listed only once, as
**Future Soplos**. A copy in the folder of a user (`~/.local/share/icons` or
`~/.icons`) is not touched and goes first.

## Building

The drawings are in `src/svg/`, and the sizes, hot spots and animation times in
`src/config/`. `src/aliases.list` gives the other names of each cursor.

```bash
./build.py                  # the theme, in build/Future-cursors/
./future-soplos-cursors.sh  # the Debian package
```

`build.py` needs `rsvg-convert` (package `librsvg2-bin`) and `xcursorgen`
(package `x11-apps`).

## License

GPL-3.0, as Future cursors. See `LICENSE` and `AUTHORS`.
