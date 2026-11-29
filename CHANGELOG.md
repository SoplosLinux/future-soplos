# Changelog

All notable changes to Future Soplos are documented in this file.

## [1.0.0-1] - 2026-11-29

### Fixed

- The theme was listed twice in the cursor settings: the link
  `Future-cursors` of 1.0.0 showed as a second theme. Future Soplos is now
  installed in `/usr/share/icons/Future-cursors` itself, the folder name the
  settings of Soplos Linux use, and `Future-Soplos` is gone. A setting that
  asked for `Future-Soplos` has to choose the theme again.

## [1.0.0] - 2026-11-27

First release, based on Future cursors.

### Added

- A scalable version of the theme (`cursors_scalable/`) in the format GNOME
  Shell 51 reads, with every cursor name GNOME asks for, their hot spots and the
  frames of the animations.
- The XCursor files (`cursors/`), with the same sizes, hot spots, animation
  times and names as Future cursors.
- `build.py`, which builds both formats from the drawings with `rsvg-convert`
  and `xcursorgen`.
- The `future-soplos-cursors` Debian package, with no dependencies. It
  replaces the Future cursors of Soplos Linux: `/usr/share/icons/Future-cursors`
  is removed and becomes a link to `Future-Soplos`.

### Changed

- The colors of Soplos Linux: the yellow of Future is the Soplos orange, and the
  red of the forbidden cursors is the Soplos red.
