# CCC port: CC: Tweaked 1.100 (MC 1.20.1) to 1.122.0 (MC 1.21.1)

Method: file list of `assets/computercraft/` in `cc-tweaked-1.21.1-forge-1.122.0.jar` diffed against CCC `pack/assets/computercraft/` (231 files), plus a check that every texture referenced by each model resolves.

## Corrections to the initial hypothesis
- Computers: the jar still has `computer_{normal,advanced,command}_{front,side,top}.png`, `computer_blink.png` (+ `.mcmeta`, frames [0,1], frametime 8) and `computer_on.png`. CCC already ships these exact paths and an identical `.mcmeta`. No rework needed.
- Turtles: the jar still has `block/turtle_{normal,advanced}_{front,back,left,right,top,bottom,backpack}.png` and `turtle_colour_{body,frame}_*.png`. CCC ships the same paths. Only difference: jar textures are 32x32, CCC 16x16. Model UVs are relative, so 16x16 renders identically (lower resolution only). No change.
- Only the 8 modem models are overridden by CCC; all other models come from the jar.

## (a) Same path, direct replacement (160 of 174 texture refs used by jar models)
Computers, monitors (0-47), disk drive, printer, speaker, cable, modem_back, turtles, wired/wireless modem faces, item textures, GUI border/sidebar/pocket_bottom.

## (b) Moved / needs metadata
| CCC path | 1.122.0 path | Note |
|---|---|---|
| `gui/buttons/{terminate,turned_on,turned_off}[_hover].png` | `gui/sprites/buttons/...` | moved (GUI sprite atlas), same 12x12 size |
| `gui/border_*.png`, `sidebar_*.png`, `pocket_bottom_*.png` | same path | now need a `.mcmeta` with `gui.scaling.nine_slice` (sizes match: 36x36, 17x14, 36x20). Copied from the jar; a pack that ships the PNG without it loses the scaling. |

## (c) Obsolete, dropped (path no longer exists and nothing references it)
`computer_*_front_on/blink`, `computer_{normal,advanced,command}.png`, `crt_*`, `printer.png`, `printer_status_*`, `turtle_{normal,advanced,colour}.png`, `gui/corners_*`, `gui/term_background.png`, `gui/buttons.png`.

## Still broken upstream (not a port issue)
`wired_modem_on.json` and `wired_modem_on_peripheral.json` reference `block/wired_modem_on` and `block/wired_modem_peripheral_on`, which CCC never shipped (upstream issue #3). No art exists, none invented.

## Not covered by CCC (stay vanilla CC: Tweaked)
redstone relay (new block), pocket computer entity textures, turtle selected-slot sprites, `wired_modem_full`, turtle upgrade models, printout, turtle overlays (elf, rainbow, trans, shulker).

## Not done
In-game verification (no 1.21.1 NeoForge instance used). The pack is validated statically only.
