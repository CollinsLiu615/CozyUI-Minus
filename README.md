# CozyUI-

**English** · [简体中文](README.zh-CN.md)

An unofficial backport of [CozyUI+](https://modrinth.com/resourcepack/cozyui-plus) to Minecraft
**1.6.1 – 1.19.4**, shipped as 11 files — one per resource-pack format generation — covering
**63 release versions with zero format warnings**.

**Download:** [Modrinth](https://modrinth.com/resourcepack/cozyui-minus) · [CurseForge](https://www.curseforge.com/minecraft/texture-packs/cozyui-minus)

> **CozyUI+ is a resource pack, not a mod.** The upstream repository contains only a README,
> artwork and PSD sources: no Java code, no `build.gradle`. Backporting it is therefore a question
> of texture paths and GUI geometry rather than loaders, mappings or mixins, and it needs no JDK.
>
> Store copy: [`docs/description-en.md`](docs/description-en.md)

---

Release notes live in [CHANGELOG.md](CHANGELOG.md).

## Download and install

| Platform | Link |
|---|---|
| **Modrinth** | <https://modrinth.com/resourcepack/cozyui-minus> |
| **CurseForge** | <https://www.curseforge.com/minecraft/texture-packs/cozyui-minus> |

Pick the file for your game version, drop it into `.minecraft/resourcepacks/` and enable it in
*Options → Resource Packs*. Do **not** unpack it. Every file uses the same icon `assets/pack.png`.

Packaged builds are not hosted in this repository. `dist/` is produced locally, as described under
[Building from source](#building-from-source).

### Why 11 files instead of one

`pack_format` is a single integer, and the game compares it against the value it expects for the
running version. Any mismatch produces the yellow "made for an older/newer version" notice. A pack
that declares one number for a whole range will therefore always show that notice on part of the
range; avoiding it everywhere requires **one file per pack format**.

| File | Minecraft | `pack_format` | Size |
|---|---|:--:|--:|
| `CozyUI-_1.6.1-1.8.9.zip` | 1.6.1 – 1.8.9 | 1 | 1.0 MB |
| `CozyUI-_1.9-1.10.2.zip` | 1.9 – 1.10.2 | 2 | 1.0 MB |
| `CozyUI-_1.11-1.12.2.zip` | 1.11 – 1.12.2 | 3 | 1.1 MB |
| `CozyUI-_1.13-1.14.4.zip` | 1.13 – 1.14.4 | 4 | 35.5 MB |
| `CozyUI-_1.15-1.16.1.zip` | 1.15 – 1.16.1 | 5 | 35.6 MB |
| `CozyUI-_1.16.2-1.16.5.zip` | 1.16.2 – 1.16.5 | 6 | 35.6 MB |
| `CozyUI-_1.17-1.17.1.zip` | 1.17 – 1.17.1 | 7 | 35.6 MB |
| `CozyUI-_1.18-1.18.2.zip` | 1.18 – 1.18.2 | 8 | 35.6 MB |
| `CozyUI-_1.19-1.19.2.zip` | 1.19 – 1.19.2 | 9 | 35.5 MB |
| `CozyUI-_1.19.3.zip` | 1.19.3 | 12 | 35.5 MB |
| `CozyUI-_1.19.4.zip` | 1.19.4 | 13 | 35.5 MB |

Coverage: 36 release versions in 1.6.1 – 1.12.2, 8 in 1.13 – 1.14.4, 17 in 1.15 – 1.19.2 and
2 in 1.19.3 – 1.19.4 — **63 in total, none missing**. Minecraft 1.20 and newer are served by the
upstream pack, whose official support starts there, so the ranges do not overlap.

### Why there is no colour-cycling gradient

Upstream animates two rectangles — the experience bar foreground at `icons.png (0,69,182,5)` and the
hotbar highlight at `widgets.png (0,0,24,24)` — using the sprite-animation format introduced in
**1.20.2**.

Below that version both sheets are loaded through `SimpleTexture`, whose metadata reader only
understands `blur` and `clamp`; the `animation` section is never consulted. An animated sheet is
read as a single frame, and every button, slider and HUD element then samples the wrong region.

This is a limit of the resource-pack format rather than a gap in the port: no pack can cycle GUI
colours on 1.6.1 – 1.19.4. The feature remains available upstream for 1.20 and newer.

### Version coverage

| | 1.13+ | 1.6.1 – 1.12.2 |
|---|:--:|:--:|
| Container panels (inventory, chest, furnace, crafting, brewing, beacon, hopper, anvil, enchanting, villager…) | ✅ | ✅ |
| Title-screen panorama | ✅ | ✅ |
| Buttons, sliders, text fields, hotbar (`widgets.png`) | ✅ | ❌ vanilla |
| HUD hearts / food / armour (`icons.png`) | ✅ | ✅ |
| Creative tab plates | ✅ | ✅ |
| Bundled font (Emoji+ / MCsans+) | ✅ | ❌ not applicable |
| Brewing recipes & enchantment icons | ✅ | ❌ depend on the bundled font |
| Mod skins | ✅ | ❌ |
| Colored containers via OptiGUI | ✅ with the mod | ❌ |

Where a sheet's layout changed too much between versions, the port leaves it vanilla rather than
shipping a misaligned texture.

## Building from source

The repository contains no binaries: the packaged zips are published on Modrinth and CurseForge, the
Mojang client jars are copyrighted, and the upstream pack is 39 MB — none of them belong in git.
Fetch the inputs first (about 250 MB):

```bash
python3 tools/fetch_inputs.py    # upstream v1.10 pack + 12 vanilla client jars
python3 tools/build.py           # 11 packs -> dist/
python3 tools/flatten_gui.py     # fmt 1-3: GUI sheets back to native size
python3 tools/restore_legacy_regions.py   # fmt 2-3: status effect icons
tools/validate.py                # self-check, expects 11/11
```

Requirements: Python 3.9+, `pillow`, `numpy` (`scipy` only for `coverage_matrix.py`).

## Repository layout

```
tools/build.py               backport builder (version bands -> pack.mcmeta, pruning, layout remap, agreement gate)
tools/animate.py             sheet animation injector (kept for 1.20.2+, unused here)
tools/flatten_gui.py         fmt 1-3 only: GUI sheets back to 1x, 1/256 UV is hardcoded there
tools/restore_legacy_regions.py  fmt 2-3 only: effect icons 1.20.1 moved out of inventory.png
tools/validate.py            artifact self-check, no game required
tools/coverage_matrix.py     layout agreement matrix (artifact x version)
tools/make_proof.py          three-column comparison images (upstream / backport / vanilla)
tools/fetch_inputs.py        fetch build inputs (not tracked)
tools/packformats.json       pack format table with the per-band policy
docs/description-en.md       store copy for Modrinth / CurseForge
CHANGELOG.md                 version history
docs/img/                    comparison images
assets/pack.png              project icon, copied into every artifact (build input; not upstream's)
work/build-report.json       build report: per-texture agreement ratios and drop reasons
```

## Known limitations

1. **Not verified in-game.** All conclusions come from per-image comparison against the official
   client jars, structural self-checks and resource-reference validation (`tools/validate.py`
   reports 11/11). No in-game screenshots were taken.
2. **1.6.1 – 1.8.9 keep a vanilla inventory panel.** The crafting result slot sits at `(143,35)`
   there, while 1.10.2 and later use `(153,27)`. Shipping the upstream panel would put the slot
   under the backpack border, so fmt 1 falls back to the vanilla sheet. Everything else, including
   `tab_inventory.png`, is themed.
3. **`tabs.png` is stretched from 26 to 28 px per column** for 1.19.3+, where the column width
   changed and an extra tab was added. The geometry lines up; the rounded corners are slightly
   flattened.
5. **Cells that had to fall back to vanilla** expose vanilla-coloured patches. Exact coordinates are
   listed in `work/build-report.json` under `art_todo`.
6. **The bundled font does not work with "Force Unicode"**, because the upstream pack replaces the
   whole `font/uniform.json` with bitmap emoji and UI glyphs. This is upstream behaviour; build with
   `--no-fonts` to avoid it.
7. **Third-party mod textures are not version-checked** (18 namespaces). They apply only when the mod
   version matches, and are removed entirely from the 1.6.1 – 1.12.2 files.

## License

CozyUI+ is licensed **GPL-3.0-only**, and its fonts are Noto Sans (SIL OFL 1.1) and Fluent Emoji
(MIT). This port is a modified redistribution of that art under the same license. Full attribution
and a per-item list of modifications are in [`NOTICE`](NOTICE); the license text is in
[`LICENSE`](LICENSE), with both font licenses alongside it.

* Art, design, fonts, original pack — **[零雾〇五 Fogg05](https://github.com/Fogg05)**
* Low-version port, packaging, tooling — **CollinsLiu**
