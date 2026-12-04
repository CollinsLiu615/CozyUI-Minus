# Changelog

Notable changes to this port. Upstream CozyUI+ is at **v1.10**; version numbers follow it, with a
fourth component for port-specific fixes.

The 11 artifacts cover 63 release versions from 1.6.1 to 1.19.4. Minecraft 1.20 and newer are
served by the upstream pack.

## [1.10.1] — 2026-12-05

### Fixed

- **Buttons, sliders and text fields showed a vanilla right half.** The per-cell patcher only
  rewrote the rectangles it recognised, so `widgets.png` kept the vanilla dark edge on the right of
  every control while the left half was CozyUI. Sheets whose layout already matches the target
  version now ship as the upstream original, unmodified: `widgets.png` and `inventory.png` both
  measure 0.00 mean difference against upstream.
- **Status effect icons were invisible on 1.9 – 1.12.2.** 1.20.1 moved the 24 effect sprites out of
  `inventory.png` into `textures/mob_effect/`, leaving the old `(0,198)` block blank. Those three
  generations still read the icons from `inventory.png`, so buffs and debuffs rendered as nothing.
  The block is restored from each band's own client jar.
- **The 1.8.9 inventory panel was misaligned.** Its crafting result slot sits at `(143,35)`, while
  1.10.2 and later use `(153,27)`. The fmt 1 artifact now falls back to the vanilla sheet rather
  than placing the slot under the backpack border.
- **The eight 1.13 – 1.19.4 artifacts still carried the patched sheets.** A rebuild of all eleven
  bands was required; only the three oldest had picked up the first fix.

### Removed

- **The RGB colour-cycling gradient.** It was never functional below 1.20.2. Those two sheets load
  through `SimpleTexture`, whose metadata reader only understands `blur` and `clamp`; the
  `animation` block is ignored and the entire sheet is read as a single frame, which is why every
  control sampled the wrong region. This is a limit of the resource-pack format, not a gap in the
  port. The claims in `README.md`, `README.zh-CN.md` and the store copy were corrected accordingly.

### Changed

- **1.6.1 – 1.12.2 ship native-size GUI sheets.** 1.8 through 1.12 hardcode a `1/256` UV factor in
  `Gui.drawTexturedModalRect`, so a 4× atlas samples the wrong region for every control. Those three
  artifacts now carry 1× textures, which is also why they are about 1 MB instead of 5 MB.
- The size table, coverage matrix and build steps in both READMEs were brought in line with the
  actual artifacts.

## [1.10.0] — 2026-12-04

### Added

- First release: 11 resource packs, one per `pack_format`, covering **63 release versions** from
  1.6.1 through 1.19.4 with no "made for a different version" notice on any of them.
- Container panels, HUD, hotbar, creative tabs, title-screen panorama, bundled font, brewing
  recipes, enchantment icons and OptiGUI support, ported from upstream v1.10.
- `tools/build.py` with a per-texture layout-agreement gate, `tools/validate.py` for artifact
  self-checks, and `tools/fetch_inputs.py` for reproducible inputs.

### Known limitations

- Not verified in-game by the maintainer; all conclusions come from per-image comparison against
  the official client jars plus structural self-checks.
- 1.6.1 – 1.8.9 keep a vanilla inventory panel (see 1.10.1).
- No RGB gradient below 1.20.2 (see 1.10.1).

[1.10.1]: https://github.com/CollinsLiu615/CozyUI-Minus/releases/tag/v1.6.1-1.19.4
[1.10.0]: https://github.com/CollinsLiu615/CozyUI-Minus/releases/tag/v1.6.1-1.19.4
