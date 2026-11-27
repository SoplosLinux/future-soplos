# Changelog

All notable changes to Future Soplos are documented in this file.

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
- The `future-soplos-cursors` Debian package, with no dependencies.

### Changed

- The colors of Soplos Linux: the yellow of Future is the Soplos orange, and the
  red of the forbidden cursors is the Soplos red.
