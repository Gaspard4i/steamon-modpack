# Changelog

All notable changes to the Steamon modpack.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and uses [SemVer](https://semver.org/).

## [Unreleased]

## [2.0.5] - 2026-12-27 (release)

### Changed

- The RCT Trainers+ trainer skins are now always loaded.
- 99 PC boxes instead of 40.
- Steamon Core 1.5.11: Cobblemon berries grow on the farmlands of Oh The Biomes We've Gone.
- Cobblemon Raid Dens 0.13.5.
- Steamon Origin 1.0.11: the Your Origin screen matches the team picker, choosing a team no longer removes the classes of that team, and changing team with an Orb of Origin no longer leaves you without a class.
- Steamon Origin class bonuses: Duelists earn 1 spur per trainer beaten (up to 100 per Minecraft day), Agronomists get longer food effects and a rare free bone meal, Paleontologists can find a random fossil in chests.
- Steamon Wilds 1.0.2: the rare Archaeological Site blocks give Sparkling Stones again.
- Raid Wormhole 0.3.2: portals open again with the new Raid Dens, and the key items of Myths and Legends open their raid.
- Quests no longer reward Mega Stones, Z-Crystals, Mega or Z bracelets or the Dynamax Band.
- Raid den arenas now depend on the boss type, in singleplayer too.
- The Fluix Researcher no longer sells Inscriber presses: find them in meteorites.
- The evolution message of Steamon Origin is turned off.
- Wither Skeleton Skulls can be crafted again.
- Sophisticated Backpacks can no longer pick up Pokemon.
- Analog Audio added.
- Gravestones now keep Curios accessories.

### Fixed

- Running out of memory when reloading resource packs: models are now loaded
  on demand.
- Raids freezing from the first turn. Known issue: using a cheer item in a raid
  still freezes that battle, do not use cheers for now.
- Backpack settings and upgrade tabs can be used again: Steamon Core tabs no
  longer cover them.
- Trainer dialogues showing raw text keys: the trainer resource pack is now
  always loaded.
- Pigs with broken textures: the backported cold and warm variants of pigs,
  cows and chickens are turned off.

## [2.0.4] - 2026-12-23 (release)

### Fixed

- CurseForge download: mods and shaders hosted on CurseForge are now downloaded
  from there, so CurseForge accepts the pack. No gameplay change since 2.0.3.

## [2.0.3] - 2026-12-23 (release)

### Added

- Team quests end with two new quests: beat the three team leaders for their
  badges, and beat the six right and left arms for theirs.
- Cobblemon Utility Items now appear in more chests and in Trial Chamber vaults.
- Leaves Be Gone: leaves decay quickly after a tree is cut down.
- No Creeper Grief on self-hosted server packs (it was missing from them).

### Updated

- Steamon Core 1.5.9.
- Apricogs 1.6.1.
- Cobblemon Utility Items 0.4.0: its ids are now `cobblemonutilityitems:` (items already in worlds are kept).
- Create Coasters Simulated 0.1.6.

### Changed

- Legendary, mythical, Ultra Beast and Paradox Pokémon no longer spawn in the
  world, including by fishing and Poke Snack. Myths and Legends force spawning
  is turned off.
- Ultra-rare Pokémon are four times rarer, and Alpha herds six times rarer.
- The Infinite Candy and the Iota Candy no longer drop from chests.
- Waterfall particles from Dynamic Surroundings are turned off (sounds are kept).

### Fixed

- Saplings and bone meal grow trees anywhere again.
- Phantoms no longer spawn naturally (commands and spawn eggs still work).
- Hostile mobs only spawn in the Aether and the Otherside. Elsewhere they only
  come from spawners, trial spawners and structure generation.
- ParCool no longer plays its running animation while riding a Pokémon.
- The ParCool stamina icons are hidden together with the HUD (F1).

### Removed

- The downloadable server pack no longer ships WorldEdit or the Discord bridge mods.

## [2.0.2] - 2026-12-17 (release)

### Added

- Chipped (mod, decorative furniture/blocks) and its dependency
  Resourceful Lib.

### Changed

- Replaced Tree Harvester (and its dependency Collective, no longer
  needed) with [TreeChop](https://modrinth.com/mod/treechop): chopping
  the base of a tree fells the whole thing in one go, same as before.
  Configured `breakOrDecayLeaves = "BREAK"` (was defaulting to `DECAY`)
  so the tree's leaves break and drop immediately instead of slowly
  decaying after the trunk is felled.
- Waystones teleport cost via Numismatics (Technophobia's compat, `technonw`
  config): creative-mode players now pay the normal cost
  (`creativeBypassesCost` set to `false`, was bypassing cost entirely);
  raised the maximum teleport cost cap from 1024 to 4096 coins
  (`maxCost`), allowing longer-distance warps to scale further before
  hitting the ceiling.
- Steamon Core bumped to 1.5.7: renamed the three rift structures
  (Rift Site 1/2/3) to Nether Rift, Aether Rift and Otherside Rift,
  including the actual structure ids (`steamoncore:nether_rift`,
  `aether_rift`, `otherside_rift`), so `/locate` reflects the new names
  too; old-id compatibility added in 1.5.7 so rifts already generated
  under a previous version keep working without regenerating terrain
  (and a general id-alias mechanism now guards against this kind of
  break on any future structure rename); fixed the purple/black
  checkerboard background on the "Places" and "Steamon Story"
  advancement tabs (missing `parent`, now rooted under
  `steamoncore:places/root` and `steamoncore:story/root`); drastically
  reduced Dense Ores generation across the pack (count and rarity cut
  on all 18 ore features), while ancient debris generation is unchanged
  from its vanilla-pack baseline.
- Steamon Trainers datapack bumped to 2.0.9 (fixes the same checkerboard
  issue for the RCT trainer advancements) and its companion resource
  pack to 0.2.5.
- Full FTB Quests book rework: compact landscape layouts (no more tall
  vertical columns) on 12 chapters; titles added to all 1719 random
  rewards (shown instead of "Random Reward") and to the reward tables
  themselves; Molten Reach quest moved from the Nether chapter to The
  End (it actually generates in End biomes); Steamon Wilds quest
  rewards corrected to point at End/Aether reward tables instead of
  Nether/Overworld ones; Shop chests got 120 new entries (jackpots and
  balanced dud rolls across all 15 crates); new "Steamon Structures"
  hub chapter with 11 advancement-based quests for the custom places
  added by Steamon Core (Spark Laboratory, Relic Museum, Might Ship,
  Marketplace, Nether/Aether/Otherside Rift, Alliance Site, Flare
  Camp, Lanugo Territory); new "Create Ender Transmission" chapter;
  Create Integrated Farming moved into Create Addons; Steamon Start
  now sits above Team Quests; 29 new advancement quests for Cobblemon
  catch/hatch/pokedex milestones; Lucky Color reward reworked to be
  repeatable (tied to the shiny-catch counter instead of the one-shot
  vanilla advancement), giving a Cog instead of Spurs; full reward
  table audit across all 134 original tables plus 78 new ones added
  (5 tiers per chapter: Scraps, Supplies, Haul, Cache, Treasure, with
  tiers matched to how hard a quest actually is rather than its
  position in the chapter); generic filler items (bread, gravel,
  sticks...) cut from ~59% to ~30% of average table weight; all
  equippable rewards (artifacts, armor, backpacks, elytra, rings...)
  capped at 1 per roll and deduplicated across tables in the same
  chapter; Eternal Steak and Everlasting Beef removed (disabled item);
  17 unused reward tables removed.

### Removed

- Double Doors (server-only mod): hard depended on Collective, which
  was removed earlier when Tree Harvester was replaced by TreeChop,
  breaking the server pack build. Nothing else needs it.

## [2.0.1] - 2026-12-15 (release)

### Changed

- Steamon Core bumped to 1.5.2 (release): `enable_badge_it_items`
  config option (false by default) re-enables the Design Table and
  Badge Forge recipes; command blocks removed from the Might ship
  structure; Cobblemon Smartphone recipes moved into the
  `steamon_worldgen_fixes` datapack so they take priority over
  Apricogs' own smartphone recipes (fixes the wrong recipe showing up
  in JEI/crafting).

### Added

- Badge It! (mod, credit badgeit author) + Badge It! Cobblemon Gym
  Badges (datapack, credit same project). Crafting for the Design Table
  (`badgeit:badge_station`) and the Badge Forge
  (`badgeit:manufacturing_station`) disabled by default, pending a
  Steamon Core config option (`enable_badge_it_items`) to re-enable
  them. Licences: mod CC-BY-NC-SA-4.0, datapack All Rights Reserved
  (not yet cleared for public redistribution, same situation as Aether:
  Regenerated).
- Create Numismatics - Waystones Compat Patch (therealtnt99), fixes
  Waystones teleport cost not actually being deducted from the
  Numismatics card balance (patches Technophobia's Create Numismatified
  Waystones Compat). CurseForge-only, project 1839727.
- 4 resource packs ported to pack_format 34 (MC 1.21.1), re-hosted in
  patches/ since the upstream Modrinth versions kept an older
  pack_format and showed as outdated in the pack list: Comforts
  Modernized (credit pedro9006), Dinar's Crafts & Additions (credit
  Din37r), Create Style Sophisticated Storages (credit LopyLuna) and
  Aether: Regenerated (credit IcyCaeli).
- Steamon : Origin, with its Neo Origins dependency.
- FTBChecker back in the pack (Modrinth client side), pointing players
  to install FTB Library, FTB Quests and FTB Teams manually from
  CurseForge (FTB Quests hard crashes without FTB Teams, now listed).
- FTB Quests team questlines: picking a Steamon Origin team (Spark,
  Might, Relic) now automatically unlocks that team's quest chapter,
  using the Origin mod's own team advancement and reset hook. Team
  Wooloo's chapter instead lets the player pick one of the three
  questlines to follow.
- Full story quest content for all 3 team questlines: a trainer
  encounter quest per story fight (defeat advancement) and a talk quest
  per non-combat story beat, chained in story order.

### Changed

- Cobblemon updated to 1.8.4.
- Gazai's Cobblemon Utility+ Resource Pack updated to 1.1.0.
- Apricogs updated to 1.5.2.
- Replaced Cobblemon Utility+ (IVs, EVs, & More) NO RECIPES with Gaz4i's
  Cobblemon Utility Items (No recipes), same kind of IV/EV/level/shiny
  tools without a pack-provided recipe set.

### Fixed

- CraterLib bumped to 1.21-3.1.3 (from 3.1.2). Simple Discord Link
  3.4.5 requires CraterLib 3.1.3 or newer, so the Discord chat relay
  was silently failing on every in-game chat message
  (`NoSuchMethodError` on `CraterServerChatEvent.getSource()`).

## [2.0.0] - 2026-12-13 (release)

First stable release.

### Added

- CC: Tweaked, with turtle crafting disabled (computers, monitors,
  modems, speakers and printers remain available).
- New resource packs enabled by default and removable: Waystones
  texture, grass flowers, RCT Trainers+, LowOnFire, Low Shield,
  Dinar's Crafts & Additions, Create Sophisticated Storage/Backpacks,
  Comforts Modernized, CCC (ComputerCraft x Create, self-ported to
  1.21.1), Cobblemon 3D Pokenavs, E19 Cobblemon Minimap Icons, Aether:
  Regenerated.
  Technophobia's Create Numismatified Waystones Compat.
- Simple Discord Link (server-only), for Discord/Minecraft chat
  bridging.
- Paxi, to load bundled datapacks (Steamon Trainers) automatically.
- Shop chapter quests are now infinitely repeatable; new trade quests
  let players sell rare items for Numismatics currency at
  intentionally generous rates to kickstart the economy.
- Quests rewarding Numismatics currency across Dimensions, Cobblemon,
  Create, Create Addons, Storage and Tech, Food and Drink and
  Treasure and Loot now also grant a random reward from that
  chapter's pool.

### Changed

- Steamon Core, Steamon Origin and Steamon Trainers bumped to their
  latest versions: natural structure/biome integration restored
  (structures adapt to terrain and surrounding biome instead of the
  other way around), resource packs/options/keybinds are now
  initialized on first launch directly by Steamon Core (no longer via
  Default Options or Global Packs, both removed), recipe book tabs
  recolored green, Mindful Darkness enabled by default and wired into
  more GUIs.
- Create: Ender Transmission, Waystones' Warp Stone and every jetpack
  (Create Stuff & Additions) recipe reworked around rarer ingredients;
  its chunk loader can no longer be crafted.
- RCT Trainer Association NPC spawning disabled (Steamon Trainer's own
  NPCs are unaffected).
- ParCool's skill tree disabled and its stamina bar kept always
  visible.

### Removed

- Applied Create, Simple Hats and Create Cobblestone.
- Everlasting Beef (Artifacts) and Eternal Steak made fully
  unobtainable.
- Default Options and Global Packs (superseded by Steamon Core's own
  first-launch handling).

## [2.0.42] - 2026-11-13 (beta)

### Removed

Create Energistics resourcepack. CurseForge used to reject its upload
with an invalid fingerprint match for this file, which was worked
around by force-embedding it as a raw override; now that the matching
CurseForge file is valid again, CurseForge rejects the opposite way,
refusing an override that duplicates a file it hosts itself. Dropped
the resourcepack entirely instead of chasing CF's resolution state.

## [2.0.41] - 2026-11-13 (beta)

### Added

Steamon Core, now approved on Modrinth and CurseForge: republishes the
Let's Do Meadow and Farmer's Delight item tags at the correct path, adds
the missing `c:crops/beetroot` tag, and disables Cobblemon Smartphone's
redundant crafting-table recipes now that Apricogs provides its own.
Replaces the `steamon-patches` datapack dropped in 2.0.38.

### Fixed

NeoEssentials was shipping client-side even though it is a server-only
mod, which also required force-embedding it as a raw CurseForge
override to work around a since-fixed invalid file reference. It no
longer ships on the client at all.

## [2.0.40] - 2026-11-12 (beta)

### Fixed

2.0.39's CurseForge upload was broken by a stale fingerprint match:
the Create Energistics resourcepack had been resolved to a CurseForge
file that has since become invalid on CurseForge's end, causing
"Invalid manifest.json ... invalid status: undefined" and blocking
the whole client download on CurseForge. It now ships as an embedded
override instead, same as a couple of other Modrinth-only files
already do.

## [2.0.39] - 2026-11-12 (beta)

### Fixed

2.0.38 failed to load with "Mod discordrpc requires zambielib 1.1 or above,
Currently, zambielib is not installed" - the Discord Presence mod added in
2.0.38 needed this dependency and it was missing from the pack. Added it.

### Changed

NeoForge bumped to 21.1.266.

## [2.0.38] - 2026-11-12 (beta)

### Added

Discord Rich Presence and a custom Minecraft window/taskbar icon, both
using the Steamon logo (client-side only).

### Removed

Dropped the `steamon-patches` datapack (Meadow/Farmer's Delight tag
fixes and the Cobblemon Smartphone craft disable). It kept triggering
CurseForge's manual review on every release and is being replaced by
a dedicated mod instead of a datapack.

### Fixed

Stale mod file hashes in the pack index that predated this release,
unrelated to the changes above.

## [2.0.37] - 2026-11-11 (beta)

### Removed

Distant Horizons is no longer shipped with the modpack. It was tuned
to its lightest settings in 2.0.36 but was still the main source of
client-side lag and freezes reported by players. The modpack stays
compatible with Distant Horizons for anyone who wants to install it
themselves.

## [2.0.36] - 2026-11-11 (beta)

### Fixed

CI fix only, same content as 2.0.35 - the first attempt at tagging
2.0.35 failed before publishing (missing changelog entry blocked the
client job), so this version carries the same changes under a clean
tag.

## [2.0.35] - 2026-11-11 (beta)

### Added

Steamon Wilds, now available via Modrinth.

### Changed

Apricogs, Raid Den Ultra Wormhole and Steamon Wilds now resolve
through Modrinth instead of self-hosted overrides, now that all
three mods have been approved there. Updated 19 third-party mods
(NeoEssentials, ModernFix, KubeJS, Sophisticated Backpacks/Core,
owo-lib, Moonlight Lib, Puzzles Lib, and others) to their latest
Modrinth releases. Apricogs updated to 1.3.0-beta. Distant Horizons
tuned to its lightest default settings (render distance, quality and
thread count all reduced) to cut client-side lag and freezes reported
by players.

### Removed

Dropped the Molten Vents rarity patch and the standalone
`no-ae2-meteorites` patch from the merged datapack - both are now
superseded by what Steamon Wilds does on its own.

## [2.0.34] - 2026-10-30 (beta)

### Changed

Merged 4 self-hosted datapack patches (Meadow/Farmer's Delight tag
fixes, Smartphone craft disable, Molten Vents rarity) into a single
`steamon-patches.zip`. No gameplay change - this fixes CurseForge
sending every release that touched one of these files into manual
review, since each separate zip was an unknown file to CurseForge.

## [2.0.33] - 2026-10-30 (beta)

### Fixed

CurseForge upload was being rejected ("Invalid manifest.json file")
because NeoEssentials (added in 2.0.32) got fingerprint-matched to an
invalid CurseForge file ID. No gameplay change, CI fix only - same
content as 2.0.32.

## [2.0.32] - 2026-10-29 (beta)

### Fixed noisy startup warnings

Distant Horizons no longer spams chat on join (low memory, replay,
mod compatibility, render distance and garbage collector warnings all
silenced), and Terralith's "thank you for downloading" intro message is
gone. The "Unknown series 'steamon'" message is also gone - RCT Mod was
pointed at a trainer series that didn't exist yet; the actual Steamon
League datapack (8 Gym Leaders, Elite Four, Champion) is now bundled.

### Fixed broken JEI previews for Let's Do Meadow and Farmer's Delight

Both mods ship their own item tags (used by Cookpot, Woodcutter and
Cooking Pot recipes) under a pre-1.21 file path that Minecraft 1.21+
no longer reads, so JEI showed those recipes with missing/magenta
ingredient slots even though the recipes themselves still worked. Fixed
by re-publishing the same tags at the correct path. Also adds Farmer's
Delight's missing beetroot crop tag, which wasn't defined anywhere.

### Disabled the Cobblemon Smartphone craft

Both ways to craft it are gone: the Create Mechanical Crafter recipe
Apricogs adds (via its own compatibility config) and the original
crafting table recipe from the Smartphone mod itself.

### Tuned spawn rates

Molten Vents and Cobblemon habitats both spawn 10x more rarely now.

### Singleplayer commands fixed

`/tpa`, `/home`, `/invsee` and the rest of NeoEssentials' commands now
work in singleplayer worlds too, not just on the dedicated server.

## [2.0.31] - 2026-10-29 (beta)

### Removed Odyssey Quests (and Resourceful Lib)

Odyssey Quests (the FTB Quests replacement added in 2.0.30) crashes
every client that connects to a dedicated server: it never initializes
its registry access on the client side, so the quest sync packet always
fails to decode and disconnects the player with "Connection Lost". It
only ever worked in singleplayer/LAN, where that step happens to be
satisfied by the integrated server's own code path by coincidence.

Confirmed this isn't a Steamon-specific issue: checked the mod's actual
source, the bug exists for both NeoForge and Fabric, and has been there
since at least its 1.20.x branch - it's not a version regression, it has
simply never been triggered by singleplayer-style testing. Reported
upstream with the exact one-line fix: https://github.com/terrarium-earth/Heracles/issues/292

No quest system replacement for FTB Quests for now. Resourceful Lib is
removed too since it was only pulled in as Odyssey Quests' dependency.

## [2.0.30] - 2026-10-28 (beta)

### Replaced the FTB mod suite with open-source equivalents

FTB Essentials, Teams, Quests and Library are gone, along with the
CurseForge-only injection that used to bundle them separately. In their
place:

- **NeoEssentials** replaces FTB Essentials: `/tpa`, `/tpahere`, `/home`,
  `/sethome`, `/spawn`, `/warp`, `/setwarp`, `/invsee` all work the same
  way.
- **Odyssey Quests** replaces FTB Quests/Library for the quest book and
  UI. Open it with the Quest Book item, or bind "Open Quests" under
  Options > Controls > Project Odyssey.

FTB Teams has no replacement for now - team/guild features are gone
until a suitable open-source option is found.

### Updated Raid Wormhole to 0.3.0

- New `/raidportals spawn` command (console/command-block friendly, full
  tab completion of every known Pokemon).
- Wormhole Lure effect: natural portals open more often and at higher
  tiers while it's active.
- Natural tier 7 portals can roll Alpha, shiny or perfect IVs.
- `/raidportals list mythic` lists recognized Myth/Legend key items.
- Fixed a crash with Myths and Legends 1.9.0 key items on Cobblemon
  1.8.4, wrong tab-completion entries, a missing Jade tooltip model for
  tier 6/7 bosses, and a missing portal-color texture warning.

## [2.0.26] - 2026-10-28 (beta)

### Actually, actually fixed AllTheMons coming back

The real bug: previous "removed AllTheMons" commits only updated the
pack index, never deleted the mod file itself, so the next refresh
silently brought it right back. The file is gone now, checked directly
against a local export before publishing this time.

## [2.0.25] - 2026-10-28 (beta)

### Actually fixed AllTheMons coming back

2.0.24 was supposed to drop AllTheMons but it kept reappearing - turns
out ATM x Mega Showdown's own update metadata lists AllTheMons as a
required dependency, so the publish pipeline silently re-added it on
every release. ATM x Mega Showdown is now bundled directly instead of
pulled from its usual source, which breaks that loop for good.

## [2.0.24] - 2026-10-28 (beta)

### Fixed a crash on Persian (Alolan)

Any Persian in its Alolan form (yours, another player's, wild, anyone's)
crashed the game the moment it loaded. Cobblemon Journey Mounts was
renaming a part of its 3D model to add mount support, and the game's
own Persian code doesn't recognize that name. Removed the mod - Alolan
Persian renders correctly again, but it can no longer be ridden as a
mount.

### Fixed AllTheMons still being bundled

2.0.23 was supposed to drop AllTheMons (it refuses to load next to
Mega Showdown, which the pack needs), but it shipped with it anyway.
Actually removed this time.

## [2.0.23] - 2026-10-28 (beta)

### Fixed the server crashing on boot

2.0.22 shipped three mods that didn't actually work together or on this
setup, which crashed the server on startup. All reverted/replaced:

- Towns and Towers rolled back to 1.13.11 (1.13.12+ targets a newer
  Minecraft version this pack doesn't run).
- The trial spawner fix is now a proper NeoForge build instead of a
  Fabric-only one that needed a compatibility layer we don't have.
- AllTheMons removed - it refuses to load next to Mega Showdown, which
  the pack already has (with its own addon for extended models).

If your game still won't join or shows old content, make sure your
launcher pulled this version - 2.0.22 never ran stably on the server.

## [2.0.22] - 2026-10-28 (beta)

### Fixed random "Network Protocol Error" disconnects

Players were getting randomly dropped with a "Network Protocol Error"
popup. Confirmed as an unresolved vanilla bug (the server tries to send
a disconnect packet in a phase of the connection that doesn't support
it). A mod that works around it is now bundled.

### Fixed trial spawners not activating

Trial Chambers' spawners were silently doing nothing. Turns out natural
mob spawning is off on this server to keep hostile mob lag in check,
and trial spawners have a known bug where they stop working entirely
when that's the case. They're forced back on without re-enabling
natural spawning everywhere else.

### Cobblemon habitats are now about twice as rare

The small habitat structures (berry patches, bug mounds, and the rest)
were showing up way too often while exploring. Doubled the spacing
between them.

### Fixed a missing texture bug (Luxray and others)

A resource pack meant to just add Cobblemon icons to Xaero's Minimap
turned out to also ship a stale, years-old Luxray texture straight into
Cobblemon's own files, overriding the real one. Removed it - the
minimap icons themselves come from elsewhere in the pack already.

### Added CleanMaid

Every 15 minutes, ground items, dropped arrows and XP orbs get cleared
out, with a chat and on-screen warning first. No mobs or Pokemon are
ever touched, and anything freshly dropped or named is protected.

### Added AllTheMons

Extended, more animated 3D models for most Pokemon, including Mega and
Gigantamax forms. Doesn't change what spawns or how often, just what
it looks like.

### Mod updates

Apricogs bumped to 1.2.3-beta (now works with Cobblemon 1.8.1 through
1.8.4 instead of any version, Molten Vents make decorative blocks
instead of raw ore, Poke Ball parts are assembly-line only by default).
AllTheMons x Mega Showdown bumped to v5.0 (Cobblemon 1.8.2 compatible,
fixes Mega Floette not rendering). Towns and Towers bumped to 1.13.13
(fixes duplicated armor stands and a couple of missing loot tables).

### Small fixes

- Auto-jump is now off by default on fresh installs.
- The CurseForge build now actually bundles the real FTB mods (Quests,
  Library, Teams, Essentials, XMod Compat, Filter System) instead of
  just the "go install FTB" nag screen.
- The Discord "how to join" link in release announcements points to
  the current channel.

## [2.0.21] - 2026-10-27 (beta)

### Fixed AE2 meteorites still spawning despite being disabled

The datapack that turns off AE2 meteorites was shipping to the wrong folder:
it only ever reached a world literally named `world`, which almost no
singleplayer save actually is, and wasn't guaranteed on the server either.
It now ships through the Global Packs mod, which loads it into whichever
world you actually play. The same fix applies to the no-creeper-grief
datapack.

### Fixed FTB mods missing from the CurseForge build

The CurseForge upload was shipping FTBChecker (a "go install FTB" nag
screen) instead of the actual FTB Quests/Library/Teams/Essentials mods it
points to. The real FTB mods are now bundled directly in the CurseForge
build instead, along with FTB XMod Compat and FTB Filter System.

## [2.0.20] - 2026-10-23 (beta)

### Fixed the freeze when rejoining a world

**Cobblemon Gym Badges has been removed.** It was the cause of a permanent freeze
some players hit when quitting a world and rejoining it in the same client session
(first load always worked fine, which made it tricky to track down). Confirmed
with a full dependency-tree bisection across the pack — no update or replacement
for it exists yet.

### Mod updates

Artifacts, Cobblemon: Mega Showdown, Create: Central Kitchen, Create: Let The
Adventure Begin, Entity Culling, Enhanced Boss Bars, Every Compat (Wood Good),
Extreme Sound Muffler, Just Zoom, Moog's Structure Library, ParCool!, Simple Hats,
Sophisticated Backpacks/Core/Storage (+ their Create compat add-ons), Trash Cans,
Vanilla Backport, and Xaero's World Map / Minimap are all bumped to their latest
versions. Cobblemon Quests Reloaded and the FTB mods (Library/Teams/Quests) are
also up to date on the CurseForge build.

Let Me Despawn stays on 1.5.0 for now — the newer release needs a NeoForge bump
we're not doing yet.

### New default settings (fresh installs only — never overwrites your own settings)

- FOV 90°, brightness set to Bright, render/simulation distance 10, fast clouds.
- Rebalanced sound mix (music and jukebox lower, hostile mobs and blocks louder).
- GUI scale defaults to 3.
- Several resource packs that were shipped but not actually turned on by default
  are now active out of the box: Create Sophisticated Backpacks, Create
  Energistics, E19 Cobblemon Minimap Icons, Emissive Cobblemon Ores,
  Gazai Utility RP, Low Shield, Low On Fire, Simple Grass Flowers, and the
  built-in Cobblemon/Mega Showdown/Deep Aether bonus texture packs (region bias
  forms, region bias MSD, Deep Aether additional assets).
- Cleaned up a batch of default keybind conflicts (backpack on B, world map on
  the comma key, resume Pokémon summary on the grave key, smartphone on I, and
  several colliding bindings freed up across other keys).

### Server

Fresh world, random seed.

### Small fixes on top of 2.0.10

- Cobblemon Quests Reloaded is no longer bundled: it needs FTB Quests to
  work at all, and shipping it alone was a guaranteed crash for anyone
  without FTB Quests manually installed. It's still listed on the
  FTBChecker screen like the other FTB mods, so nothing changes for
  players who already followed those install links.
- Distant Horizons updated to 3.3.3.
- Fixed a bug on the CurseForge upload where one resourcepack
  (Create Energistics) was getting flagged and blocking the whole
  upload. Should not happen again going forward.
- FTBChecker was showing FTB Essentials twice on the missing-mods
  screen, and could occasionally flag a mod the pack doesn't even use.
  Both fixed.

## [2.0.10] - 2026-09-29 (alpha)

### Fixed the crash when creating a new world, big cleanup, server caught up to client

**The crash when opening Singleplayer / Create New World is fixed.** It turned out two
crafting recipes were quietly broken: they needed items from a mod (SimpleTMs) that was
never actually installed on the client, only on the server. The game choked trying to
load them. Both recipes are gone now and the crash is gone with them.

**The pack got a big spring cleaning.** A bunch of custom content that wasn't pulling its
weight got removed: old gym leader battle content, some custom textures, and a couple of
leftover scripts. Nothing you'd notice day to day, it just makes the pack lighter and
easier to keep working correctly.

**Mods removed** (mostly things that were unused, redundant, or actively causing
problems):
- Open Parties and Claims and its three add-ons (land claiming, no longer included)
- Construction Sticks, Berry Harvester, Crawl, Create Nuclear, Create: Vibrant Vaults,
  Lootrmon, Retraining, Runelic, Create: Ochrum Recipe
- Waystones Teleport Pets, Traveler's Titles, Xaero's Waystones Compatibility
- Cobblemon Move Inspector, MoreCobblemonTweaks, Pet Your Cobblemon, Resource Pack
  Overrides
- A handful of server-only leftovers that weren't doing anything useful anymore

We double-checked that nothing else in the pack actually needed these before pulling
them, so nothing else should break.

**Mods added:**
- Chalk (leave chalk marks / annotations in the world)
- Dense Ores, Only Hammers and Excavators (denser ore veins, mined with the right tools)
- Dynamic Surroundings (nicer ambient sounds and atmosphere)
- Mechanical Healing Machine (a Create-powered way to heal your Pokemon)
- Cobblemon Gym Badges (earn badges from the gym leaders you fight)

**Another crash fixed:** the "Fully Hisuian Starters" texture pack had a broken model for
one specific Pokemon (Hisuian Rowlet) that crashed the game whenever it tried to show up.
That texture pack has been removed.

**The server was seriously out of date compared to the client**, badly enough that
players might not have been able to connect properly (Cobblemon itself was two versions
behind). Every shared mod on the server has been brought up to the same version as the
client, and a few things that only existed on one side or the other got cleaned up so
both sides match. If you host a dedicated server with this pack, it should now behave
exactly like singleplayer, including generating the same style of world.

**New installs now default to friendlier settings** for people with 8 GB of RAM or less:
lower render/simulation distance, faster graphics mode, fewer particles. Shaders are off
by default either way, you can always turn everything back up yourself once you know your
PC handles it.

## [2.0.9] - 2026-07-27 (alpha)

### Correct FTB download links + 10 GB RAM notice

- FTBChecker links now use the correct -forge CurseForge slugs and the
  /download/<id> format, all five tested and working (FTB Library 2101.1.34,
  FTB Quests 2101.1.28, FTB Teams 2101.1.10, FTB Essentials 2101.1.10,
  Cobblemon Quests Reloaded 1.3.5).
- Modrinth description now states the pack needs at least 10 GB of RAM.
- Consolidates everything from the 2.0.x alpha iterations (full season-2
  datapack: Steamon League, legendary rework, Create loot, Ghast Tears,
  enchant unlock, structure density, crash fixes) into a single clean build.

## [2.0.4] - 2026-07-27 (alpha)

### FTBChecker: direct version-pinned links + Ghast Tear Create recipes

- Players kept downloading the wrong FTB builds (2100.x / MC 1.20) from the
  generic mod pages, which crashed with "requires ftbquests 2101.0.0 or above".
  FTBChecker now disables the native page links and lists every required mod
  with a DIRECT CurseForge file link pinned to the exact 1.21.1 version that
  matches the pack: FTB Library 2101.1.33, FTB Quests 2101.1.27, FTB Teams
  2101.1.10, FTB Essentials 2101.1.10, Cobblemon Quests Reloaded 1.3.5.
- Added two Create recipes to craft **Ghast Tears** in the steamon-tweaks
  datapack: an easy-but-expensive Compacting recipe (soul sand/soil +
  prismarine crystals + phantom membrane + heated water) and a
  hard-but-cheap Sequenced Assembly (a single prismarine shard run through
  deploying soul sand / prismarine crystals / phantom membrane + pressing).

## [2.0.8] - 2026-07-27 (alpha)

### Fix CI: CurseForge override guard is now non-blocking

- The CF fingerprint detect is non-deterministic (a different set of mods
  fails to resolve to a CF file each run), so the override allowlist guard
  kept hard-failing the client build and blocking the Modrinth publish for a
  CurseForge-only quirk. It now only warns; unresolved mods ship as CF
  overrides. Modrinth publish is no longer blocked by CF resolution.

## [2.0.7] - 2026-07-27 (alpha)

### Fix CI flakiness: smoke test now retries CDN timeouts

- The download smoke test failed intermittently when the Modrinth CDN timed
  out (a transient network issue, not a broken mod). It now retries 4x with
  backoff and a 30s timeout, so only real HTTP errors fail the build. Same
  pack content as 2.0.5/2.0.6.

## [2.0.6] - 2026-07-27 (alpha)

### Fix CurseForge build: allowlist 3 more Modrinth-only override mods

- Added EnchantmentLevelBreak, Beautify and Sophisticated Storage to the CF
  override allowlist so the CurseForge zip stops rejecting them. Modrinth
  build unaffected. Same content as 2.0.5 (full season-2 datapack).

## [2.0.5] - 2026-07-27 (alpha)

### Ship the actual season-2 datapack content (was missing from earlier alphas)

- Earlier alpha builds (2.0.0-2.0.4) shipped the config changes but the
  `steamon-tweaks` datapack edits themselves were never committed, so the
  packs did not actually contain them. This build includes it all:
- **Steamon League**: full `data/rctmod/` (13 chained trainers, series, mobs,
  dialogs, defeat advancements) plus 13 trainer skins.
- **Legendary rarity rework** now actually present in 326 loot tables: linked
  legendary per structure at 0.05% (~1 per 2000 chests), the parasite
  83-legendary random pool removed from the 6 MVS tables, and the Create giga
  component pool on create_ltab tables.
- 28 densified vanilla structure sets, `resourcepackoverrides.json`, the
  Myths & Legends injection nerf, the In Control spawn rules and the default
  options are all committed and shipped.
- Also includes the two Ghast Tear Create recipes (easy/compacting,
  hard/sequenced-assembly) added earlier.

## [2.0.3] - 2026-07-26 (alpha)

### Fix client boot crash: Almanac was server-only but Let Me Despawn needs it client-side

- The client crashed on boot with `ClassNotFoundException:
  com.frikinjay.almanac.Almanac` — Let Me Despawn (side=both) has a mixin that
  references Almanac, but Almanac was marked `side = "server"`, so it never
  shipped to the client and the mixin failed to attach.
- Almanac is now `side = "both"` (client + server), satisfying the rule that
  any required dependency of a both/client mod must itself be both/client.
- Audited every other required dependency: Almanac was the only mis-sided one,
  no other client boot crash of this kind remains.

## [2.0.2-alpha-2026-07-26] - 2026-07-26 (alpha)

<!-- Renamed from "2.0.2" on 2026-12-17: that version number was later
reused for the 2.0.2 (release) published in December, same collision
already fixed once for 2.0.1 below. -->

### Fix CurseForge build: CC: Tweaked resolved to an invalid unofficial reupload

- The CurseForge export fingerprinted **CC: Tweaked** to an unofficial
  reupload (CF project 1579830, file id 8273779 — invalid/removed) instead of
  the official project, so the CF manifest referenced a dead file id.
- CC: Tweaked is now kept out of `packwiz curseforge detect` (like Aether's
  Delight) and ships as an allowlisted override jar, so the CurseForge zip no
  longer references the bad file id. No change to the Modrinth build.

## [2.0.1-alpha-2026-07-26] - 2026-07-26 (alpha)

<!-- Renamed from "2.0.1" on 2026-12-15: that version number was later
reused for the 2.0.1 (release) published in December, and the publish
workflow matched this older alpha section by mistake when extracting
the changelog body for the Discord/Modrinth announcement. -->

### Fix Modrinth boot crash: Cobblemon Quests Reloaded moved to manual install

- Removed **Cobblemon Quests Reloaded** from the Modrinth client build. It
  hard-depends on FTB Quests (`mandatory ftbquests`), and FTB is All Rights
  Reserved so it cannot ship on Modrinth — the missing dependency crashed the
  game on boot before FTBChecker could even show its screen.
- It stays in the server pack (the server installs the FTB stack manually).
- FTBChecker now also lists Cobblemon Quests Reloaded (with its Modrinth link)
  alongside FTB Library / Quests / Teams / Essentials, so Modrinth players get
  a startup screen telling them exactly which mods to install to enable the
  quest book and its Cobblemon catch/level/starter tasks.
- Confirmed no other mod in the client pack hard-depends on any FTB mod, so
  this was the only boot blocker.

## [2.0.0] - Unreleased (Season 2)

### 2026-07-26 — Steamon League, legendary rarity rework, Create loot, enchant unlock

**Steamon League (custom RCTMod trainer story)**
- Full 13-trainer league added as the `steamon` RCTMod series: 8 gyms, an
  Elite Four and a Champion, chained in strict order via `requiredDefeats`.
- Themed teams (carnival, aether, frostfae, pirate, archaeology, grass,
  dark/chaos, steampunk/steel, ghost, circus, sandstorm, bug, champion),
  level curve 13 -> 72, competitive movesets, 31 IVs, per-role EVs,
  nicknames, single/double formats per leader.
- `initialSeries = "steamon"` forces every new player into the league on
  spawn. 13 trainer skins bundled (client resource).
- FTB Quests `steamon_league` chapter filled: one quest per trainer on the
  RCTMod defeat advancement, graduated rewards, Champion pays shiny card +
  master candy + master ball.
- Non-existent forms substituted after checking Cobblemon 1.7.3 + Mega
  Showdown + Nava's ZA Megas: Mega Golurk/Scovillain/Golisopod/Greninja are
  not real -> normal (or Ash) forms used instead.

**Legendary key item rarity rework**
- Removed a parasite pool of 83 random Myths & Legends key items (0.0001%,
  no theme) from 6 MVS tables (houses_rare, crystal, rare, cathedral_rare,
  cathedral_common, floating_islands) that let unrelated legendaries drop.
- Each structure now keeps a single themed linked legendary, rate raised to
  0.05% (~1 per 2000 chests) across all 149 tables.
- Myths & Legends chest injection (config.toml + loot_tables_config.json)
  flattened from 0.4%-160% per chest down to a uniform 0.05%.

**Create loot + enchant**
- Added a giga random Create component pool (155 mechanical items:
  cogwheels, shafts, casings, mechanisms, andesite/brass/copper, kinetic
  parts...) to the 14 create_ltab loot tables, on top of the existing pools.
- Added EnchantmentLevelBreak (unlocks `/enchant` beyond the vanilla cap).

**Worldgen + resource packs + spawns**
- Densified 14 vanilla structure sets (spacing ~/3) to counter the
  ultra-spaced structures caused by the 4x larger biomes; big biomes kept.
- Resource Pack Overrides config so all 15 bundled resource packs stay
  enabled by default; updated ATM x MSD (3.6.1) and Low On Fire (26.2).
- In Control: no phantom natural spawns; hostile natural spawns only for
  silverfish, warden and spawner/trial-spawner sources (Aether, Otherside,
  Deep Dark keep their hostiles).

### 2026-07-26 — Culinary chapter overhaul: one branch per Delight addon

- Culinary went from 17 mostly-flat item tasks to 78 quests, one branch per
  cooking mod instead of a single mixed grid.
- Farmer's Delight trunk kept (crops, knife, cutting board, cooking pot,
  skillet, stove) and extended with two real mod advancements (Rich Soil,
  Cut Some Straw) plus an 11-dish collection grid (soups, stews, burger,
  dumplings, feast blocks) capped by the mod's own `master_chef`
  advancement (reward: free Netherite Knife + Cog coin).
- New branch: **Brewin' and Chewin'** — Keg placement, temperature control,
  fermenting a drink, aging cheese, cooking Fiery Fondue, a 3-drink
  collection row, Pizza Slice, capped by the mod's `chef_of_the_ages`
  advancement. All tasks use the mod's real advancement IDs
  (`brewinandchewin:root`, `place_keg`, `brew_drink`, `ferment_cheese`,
  `cook_fiery_fondue`, `chef_of_the_ages`).
- New branch: **Create: Central Kitchen** — gated behind the Stove and
  Create's Rotational Power (reuses `create:mechanical_arm`,
  `create:deployer`, `create:andesite_funnel`, `create:mechanical_mixer`,
  all already introduced in the Create chapters), ends on an "Automated
  Kitchen" gear rewarding brass. Central Kitchen adds no items of its own
  (verified: pure mixin/ponder compatibility layer over Farmer's Delight,
  Brewin' and Chewin' and Miner's Delight), so its quests use Create items
  instead of inventing fake ids.
- New small branch: **Display Delight** (`displaydelight:food_plate`,
  purely decorative, off the Stove).
- Existing single-item branches (Cultural Delights, End's Delight, Miner's
  Delight, My Nether's Delight, Aether's Delight, Youkai's Feasts) each
  expanded into a 4-dish collection row plus a gear capstone with a themed
  reward (corn kernels, shulker shell, copper carrot, bullet peppers,
  ginger, tea seeds).
- Master Chef final gear now depends on every branch capstone (10
  dependencies) instead of the old 7-dish flat grid; still pays out the
  existing `master_chef_rewards` table.
- All added items verified against the actual mod jars on the test server
  (`assets/<modid>/lang/en_us.json` extraction, not just display names):
  farmersdelight, culturaldelights, ends_delight, minersdelight,
  mynethersdelight, aethersdelight, youkaisfeasts, brewinandchewin,
  displaydelight, create. Chef's Delight confirmed to add no items or
  advancements of its own (villager professions + village loot table only)
  and was intentionally left out of the quest tree.
- Deployed and reloaded on the test server: `Loaded 7 chapter groups, 21
  chapters, 707 quests, 19 reward tables`, 0 parse errors, 0 invalid item
  warnings, 0 quest coordinate overlaps.

### 2026-07-25 — Quest entry gates, non-obtainable item cleanup, reward table repair, reward rebalance

**Entry gates per category (one clear starting point per quest line)**
- Added a checkmark "Welcome to X" gate quest to every category chapter:
  Cogs & Crates, Rotational Power, Sparks & Circuits, Beyond the Machine,
  Culinary, Nether, The End, Otherside, The Aether, First Steps, Trainer's
  Path, Myths & Legends, Berries, Cobblemon Cooking, Evolution Items, PvP
  Battle Items. Each gate depends on the correct Steamon Journey trunk
  milestone (or the previous category's completion marker); every other
  quest in the category now depends on its gate, directly or through a
  row-head, instead of several quests pointing at the trunk independently.
- Berries, Cobblemon Cooking, Evolution Items and PvP Battle Items were flat
  grids (dozens of root quests with no dependency at all). Restructured into
  a real tree: gate -> one head quest per row -> the rest of that row.
- Adventure & Loot's existing "Adventure Awaits" checkmark already matched
  the pattern; left as-is, description updated for the new theme (see below).

**Adventure & Loot rework: Poke Ball grid replaced with Relics/Artifacts**
- The chapter was a Poke Ball collection grid, which duplicated First Steps.
  Rebuilt around the Artifacts and Relics mods: running shoes, digging
  claws, flippers, power/vampiric glove, crystal heart, obsidian skull,
  cloud in a bottle, universal attractor, warp drive, steadfast spikes
  (Artifacts), then a "Welcome to Relics" sub-gate leading into kinetic
  belt, hunting belt, jellyfish/reflective necklace, leafy/midnight mantle,
  golden tooth, rider flute, cut glass boot (Relics). Structure exploration
  quests (village/mineshaft/ancient city) kept as-is. `adventure_rewards`
  reward table re-themed to match (icon, added a Relics item).

**Non-obtainable items removed from quests (verified against the live jars
and `item_obliterator.json5` / datapack recipe stubs)**
- `createendertransmission:chunk_loader` (Beyond the Machine) — real recipe
  but disabled via `neoforge:conditions:false`, no loot/shop source. Quest
  removed entirely.
- All `cobblemon_utility` caps/candy/treat/relic/orb items still present in
  quests — `woodencap`, `commoncandy`, `mastercandy`, `shinycard`,
  `poketreat`, `transmutationorb` (Cobblemon Cooking, First Steps, Myths &
  Legends) and the full Silver/Golden/Obsidian/Void cap rows in PvP Battle
  Items (26 quests, y=5..8) — all disabled via stub recipes resolving to
  `minecraft:air`, none obtainable any other way. Quests removed; PvP Battle
  Items regated afterward (fewer rows to reconnect).
- `mythsandlegends:zygarde_cube` (Myths & Legends) — blacklisted in
  `item_obliterator.json5` alongside `zygarde_core`/`zygarde_cell`. Quest
  removed (no duplicate-free replacement item available in that grid).
- `cobblemon:fairy_feather` — used only as a quest icon (Aether), not as a
  task/reward item, but the item itself is unobtainable since Cobblemon
  1.6.1. Icon swapped to `cobblemon:fairy_gem` (has an active datapack
  recipe).
- Verified obtainable and left untouched: `cobblemon:rare_candy` (lootable
  in a dozen structures despite two disabled alt-recipes),
  `createendertransmission:energy_transmitter` (real active recipe, distinct
  from chunk_loader), all Create/Aether/DeeperDarker/Relics/Artifacts items
  referenced in the rebuilt reward tables (checked item-by-item against the
  mod jars' `lang/en_us.json`).

**Reward tables: fixed a pack-wide "gives air" bug**
- 18 of 19 reward tables used a bare `{id, weight}` entry with no `reward`
  block at all — every table in the pack was silently handing out nothing.
  Rebuilt all of them with real `{reward:{id,type,item},weight}` entries,
  themed per category, weighted common-to-rare, including a Numismatics
  currency tier on the rarer slots (bevel/sprocket/cog/crown).
- 5 dimension capstones (Adventure & Loot, The Aether, Culinary, The End,
  Nether) had a `type:"random"` reward with no `table_id` at all — pointed
  each at its matching table (converted hex chapter id to the signed Long
  FTB Quests expects for `table_id`).
- Fixed two items renamed incorrectly during the table rebuild: Aether
  `zanite_ingot`/`gravitite_ingot`/`enchanted_gravitite_ingot` don't exist —
  corrected to `zanite_gemstone`/`gravitite_ore`/`enchanted_gravitite`;
  DeeperDarker `resonarium_ingot`/`hollow_gem`/`bloom_ingot` don't exist —
  corrected to `resonarium`/`soul_crystal`/`crystallized_amber`;
  `simpletms:tm_normal` doesn't exist — corrected to `tm_blank`;
  `create:copper_ingot`/`create:crushed_iron_ore` don't exist — corrected to
  `minecraft:copper_ingot`/`create:crushed_raw_iron`.

**Reward rebalance — anti-cheat and variety**
- Fixed a reward exploit: a Nether quest asked for 4 Netherite Scrap and
  handed back a full Netherite Ingot for free (worth 4 scrap + 4 gold ingot
  to craft normally) — reward changed to 4 Gold Ingot + spur (gives the
  player what they're missing to craft it themselves, not the finished
  product). A second Nether quest handed an Enchanted Golden Apple for 2
  Gold Blocks (cheaper than the real recipe); changed to a plain Golden
  Apple. An Otherside quest handing the same big loot table as the branch's
  final gear for a single catch task had its reward pool cut down to size
  (XP 500 -> 150, table swapped for a single Echo Shard).
- Diversified currency: quests now graduate between `numismatics:spur`
  (default), `bevel` (chapters classified "mid" difficulty, spur count >=6)
  and `bevel`/`sprocket` (chapters classified "hard"/endgame, spur count
  >=5 or >=9) instead of stacking ever-larger spur counts.
- Diversified reward variety on ~15% of single-item collection quests
  across the pack (replaced the flat spur reward with extra XP only, no
  item) to break up the repetition — reverted everywhere the swap would
  have handed out a free extra copy of a rare/unique item (Artifacts,
  Relics, Myths & Legends key items, Mega Stones, Cobblemon Armory pieces,
  Create Nuclear reactor parts, Create Stuff Additions jetpacks, DeeperDarker
  armor) instead of a common consumable.
- All ~2600 quest/task/reward ids re-verified unique pack-wide after every
  edit; reload tested clean (21 chapters, 633 quests, 19 reward tables,
  0 errors) on steamon-test.

### 2026-07-25 — Quest tree rebalance: reward tables fixed, dependencies loosened, dedup

**Bugs fixed**
- 18 of 19 reward tables were using an invalid entry format (`{id, weight}` with no
  `reward` block) — every random reward on the quest tree was silently broken.
  Rebuilt all of them with real, thematic items in the correct
  `{reward:{id,type,item},weight}` format.
- 17 chapter capstone quests had a `type:"random"` reward with no `table_id` —
  fixed by pointing each at its matching reward table (as a signed Long).
- Fixed an `ftbquests:missing_item` on the Overworld Waystone quest and on the
  Otherside portal quest icon (cosmetic, wrong item id).
- Removed the Feathers grid from Cobblemon Cooking and Cobblemon 2 — Feathers
  have not been obtainable since Cobblemon 1.6.1; replaced with the X Item
  line (X Attack/Defense/Sp. Atk/Sp. Def/Speed/Accuracy, Dire Hit).

**Deduplication — one home per item family**
- Vitamins, evolution stones/Link Cable, Power Items and PvP held items were
  duplicated across Cobblemon 1/2 and their dedicated chapters. Removed from
  Cobblemon 1/2, kept only in Cobblemon Cooking / Evolution Items / PvP Items.
- Removed a duplicate Shiny Card quest from PvP Items (kept in Cobblemon 3,
  next to the Shiny Hunter quest).

**Dependency rebalance — less rigid, more parallel**
- Cobblemon 1 (Poke Balls), Cobblemon 2 (Mega Stones, Armory, Fossils) and
  Cobblemon 3 (Myths & Legends key items) had long strict A→B→C→D chains.
  Converted to flat grids: every item now depends directly on its branch's
  head quest, so missing one item no longer blocks a dozen others.
  `min_required_dependencies` added on capstones so players don't need every
  single collectible to finish a category.
- Berries: same fix across all 8 sub-branches.
- Evolution Items / PvP Items / Cobblemon Cooking capstones previously had
  zero dependencies (completable instantly); added a soft dependency on a
  handful of early items instead of the whole grid.
- Overworld trunk: Nether, Aether, Otherside and End were gated in a strict
  cascade (Nether → Nether Mastery → Ancient City → Glowstone → End Portal).
  All three side dimensions now unlock in parallel directly from "Into the
  Nether"; Dragon Slayer requires only one of the three dimension milestones
  instead of the full chain.
- Create: moved Trains/Track Station from Create 1 to Create 4 (endgame),
  Chicken Roost from Create 2 to Create 1 (base kinetics), Ender Transmission
  from Create 3 to Create 4 (post-nuclear). Added the missing
  create-klinks-n-klangs branch (Poke Ball crafting, the Create↔Cobblemon
  bridge) to Create 3.

Net result: 734 → 642 quests (removed pure duplicates), same 21 chapters,
19 reward tables all valid, 0 registry errors on reload, 0 dependency
collisions across ~2400 quest/task/reward ids.

**Loot — MVS structures rethemed per ambiance**
- Rebuilt all 25 MVS structure loot tables so the loot actually matches the
  structure. Off-theme items removed — most notably `houses_flower` (a flower
  house) no longer drops Create cogwheels/andesite alloy; it now drops flowers,
  seeds, berries, mints and a Leaf Stone. Create loot is kept only where it
  makes sense (cartographer tower = tech/mapping, carts = freight).
- Each structure now has a **linked legendary**: one thematic Myths & Legends
  key item at **0.00001%** (`chance: 1e-07`) — Celebi's GS Ball in the flower
  house, Kyogre's Blue Orb in ponds, Arceus' Azure Flute in the cathedral,
  Rayquaza's Jade Orb on floating islands, Calyrex's Reins of Unity in stables,
  Cobalion's sword in pillager loot, and so on for all 25.
- Existing rare pools (master ball, nuclear parts, jetpack, shiny card, exp
  candy and Create component tiers, M&L endgame pool) preserved untouched.
- All 300 item ids validated against the live jars; client and server datapack
  copies byte-identical.

**Accessories**
- **Charm slot count set to 2** (datapack override of
  `accessories:accessories/slot/charm`, `amount: 2`) — the base mod defined 1
  while the Aether defined 2; the pack now settles it at 2.

### 2026-07-24 — Worldgen: Continents, Deeper Oceans & rarer Molten Vents

**Changed**
- **Molten Vents** made ultra rare: overrode the 12 placed features'
  `rarity_filter` chance x15 (land 1000→15000, aquatic 690→10350). They were
  spawning far too often. Only the placed_features are overridden (the
  configured_features' `feature` reference is kept intact) to avoid the
  worldgen boot crash seen last season.
- **Deeper Oceans** config left at defaults (depth x2, deep-ocean trial
  chambers disabled, monument offset -20). **Continents** needs no config.

**Mods added**
- **Continents** 1.1.14 (Stardust Labs) — reshapes the overworld into large
  continents and islands separated by wide oceans; always spawn on a medium
  continent. Compatible with BWG/Biomes We've Gone (it redistributes vanilla
  biome placement to make oceans common and land sparse, without touching how
  BWG injects its biomes via TerraBlender). Both sides.
- **Deeper Oceans** 2.0.1 — deeper, more varied ocean floors. Depends on
  Lithostitched (already in the pack). Both sides.
- Requires a fresh world to take effect (map reset on the test server).

### 2026-07-23 — Quest system (full FTB Quests tree) & FTB Essentials

**Quests — complete tree (21 chapters, 734 quests, 19 reward tables)**
- **Steamon Journey** (main line, horizontal left-to-right): from-scratch
  progression (wood → stone → iron → diamond → nether → deep dark → aether →
  end → dragon) with 13 side derivations that branch off to and unlock each
  category. Gates alternate between item tasks and in-game advancements. Uses
  FTB `quest_links` (`linked_quest`) to jump to each branch's first quest.
- **Cascade unlock**: finishing a main-line milestone (or the previous branch)
  unlocks the next branch via cross-chapter dependencies.
- **Create** (renamed thematically): Cogs & Crates (vanilla kinetics + trains),
  Rotational Power (automation), Sparks & Circuits (Create Addition / FE),
  Beyond the Machine (nuclear, jetpacks). **Cobblemon**: First Steps, Trainer's
  Path, Myths & Legends. **Dimensions**: Nether, End, Aether, Otherside.
  **Culinary, Steamon League, Adventure & Loot, Welcome, Daily Quests**
  (repeatable, `can_repeat` + `repeat_cooldown`).
- **Collection chapters** (Cobblemon section): **Cobblemon Cooking** (all
  vitamins, feathers, mints, mochi, candies, aprijuices, medicine, Utility+
  treats), **Evolution Items** (stones + trade/held evo items), **PvP Battle
  Items** (competitive held items, power items, ability items, Utility+ caps).
  Grid-of-one layout like the Berries chapter.
- **Every quest has a reward** (XP / item / `cobblemon:relic_coin` "spurs").
  Category-end buttons (gear) roll a themed **reward table** (`type:"random"`).
- **Dependency lines visible everywhere** (`default_hide_dependency_lines:false`,
  grids hierarchised into linked sub-blocks). Each chapter reads as a tree.
- Reward-table SNBT fixed to the correct nested format
  (`{ reward:{...}, weight:N.Nf }`). 11 invalid item ids corrected
  (createnuclear:uranium→raw_uranium, createaddition:accumulator→capacitor,
  create:funnel→andesite_funnel, cobblemon puffs→rare_candy,
  journeymount juices→relic_coin). All ids unique, no dangling refs, clean
  in-game reload. Copies kept in `docs/quests/` (+ `reward_tables/`).
- FTB Quests, Library, Teams and **FTB Essentials** (`/tpa /back /spawn
  /sethome /rtp /warp`) are CurseForge-only (ARR) — installed on the server,
  never in the packwiz repo.

**Loot — vanilla structures now Pokemon-themed**
- 44 vanilla structure loot tables overridden with restrained, repetitive
  Cobblemon/Create loot themed to each structure (mineshafts, temples,
  shipwrecks/ocean ruins, strongholds, bastions, pillager outpost, ruined
  portal, trail ruins, trial chambers, woodland mansion, all village houses,
  spawn bonus chest). Vanilla base loot kept; themed balls/stones/berries added,
  rares isolated in low-chance pools.
- **Shiny Card** (`cobblemon_utility:shinycard`) at 0.001% (1e-05) added to
  endgame chests only: End City, Woodland Mansion, Stronghold Library, and
  Trial Chambers ominous reward (which also gets master ball at 1e-06).

**Loot — tighter, thematic, repetitive**
- Rebuilt the 25 MVS structure loot tables: from ~73 unique items each (up to
  150) down to ~8-12 thematic items, repeated (higher weights / stacked counts)
  instead of one-of-everything. Rare pools (master ball, jetpack, nuclear,
  M&L legendaries) kept unique and untouched.
- Evolution stones no longer scattered across ~40 tables — kept only in
  dedicated structures (crystal, jungle_tower on the MVS side; plus the already
  thematic desert/nether/snow/dark/aether tables). Feathers and vitamins
  likewise concentrated by theme (feathers → combat/training structures,
  vitamins → noble/brewing structures) instead of appearing everywhere.

### 2026-07-23 — Rebalance, loot refactor, exploration dimension & spawns

**Mods added**
- **Resource World** 2.0 (+ Server I18n API) — server-side, regenerating
  overworld-like exploration dimension (`resource_world:exploration`).
- **No Chat Reports** — unreportable chat (both sides).
- **Particle Core, Runelic, Shoulder Surfing Reloaded, Stylish Effects,
  Subtle Skybox, Traveler's Titles** — client QoL/cosmetic.
- **Retraining** — recycle/reroll villager trades (replaces Visible Traders).
- **Gensokyo Delight ~ Youkai's Feasts** 1.1.0 — Japanese-style food/drink addon
  for Farmer's Delight (143+ dishes). Both sides.
- **Display Delight** 1.6.0 — place every Farmer's Delight food item in 3D.
  Both sides.

**Mods removed**
- **Visible Traders** (replaced by Retraining).
- **DropLootTables** + **Counter re-added** — DropLootTables crashed boot
  ("Registry already frozen"); removed. Counter kept (required by Unchained).

**Recipes / configs (datapack `steamon-tweaks`)**
- Nerfed Create auto-fishing (cooldown x16, maxBlocks 64).
- Removed all Create↔Aether recipes; disabled Dragons+ bulk enchanting & moa
  incubation; blocked netherite scrap from nether-brick crushing.
- Disabled ComputerCraft turtles + DnDesires handheld drill (kept portable drill).
- Ball Synchronizer recipe = blank ball + advanced computer.
- Smartphones: nether_star → advanced computer.
- Enchanted Golden Apple → hard sequenced assembly.
- Removed Enchantment Industry infested recipes / XP.

**Loot refactor (MVS + endgame)**
- MVS structure loot: replaced "evolution-stones-only" Cobblemon pool with a
  broad pool (basic balls, EV feathers, vitamins/candies, evolution stones).
  Master Ball removed from normal pools.
- **Master Ball** now 0.0001% only in endgame chests (End City, Ancient City,
  Bastion) + rare MVS (cathedral_rare, crystal).
- **Beast Ball** only in End, Otherside and Aether chests (~5%).
- **Golden Poké Snack** (instant max friendship) moved out of normal pools to a
  rare 0.01% roll.
- **Exp Candy** tiered by rarity: XS common, S super-rare (0.5%),
  M mythic (0.1%), L legendary (0.01%), XL no longer obtainable from loot.
- **Create components** tiered in loot: andesite alloy uncommon (15%),
  brass rare (0.3%, low count), electron tube mythic (0.1%),
  precision mechanism legendary (0.01%) — encourages producing them via Create.
- **Chunk Loader** (Create Ender Transmission) fully blacklisted via Item
  Obliterator — recipe off, removed from inventories/drops, hidden from JEI.
- **Nuclear reactor parts** (createnuclear controller/core/casing/frame/cooler/
  input/output/blueprint) in a dedicated 0.0001% loot pool in endgame chests
  (End City, Ancient City, Bastion) + rare MVS — separate from the endgame pool.

**Spawns — no legendaries / paradox / ultra beasts in the overworld**
- **Cobblemon Otherside Spawns** 2.1 — themed Ghost/Dark/Dragon/Paradox spawns
  in the Otherside.
- **Cobblemon Biome Expanded Spawns** 5.9 — broader spawns; all 82 of its
  special mons (72 legendaries/paradox + 10 Ultra Beasts, incl. Terapagos,
  Koraidon, Miraidon, Poipole) now fully `enabled:false` in the overworld
  (previously 63 blocked + Ultra Beasts only weight-reduced — that let Terapagos
  and Poipole still spawn).
- Disabled the bundled AllTheMons spawn packs that were leaking overworld
  spawns: **`legendary_spawns_atm`** (74), **`paradox_spawns_atm`** (17, all
  were active), **`ultra_beast_spawns_atm`** (8, Poipole's real source) — every
  entry forced `enabled:false`. Legendaries/UB now come only from their intended
  structures/mechanics, never wild in the overworld.

**Loot — themed per structure**
- Per-structure themed loot across ~17 structure mods, restrained (2-3 balls
  max, one dominant theme, rare items in separate `random_chance` pools):
  - **Create LTAB** (14 tables): industrial Create loot, low-tier balls,
    biome-flavored stones; electron tube / precision mechanism in rare pools;
    Netherite Jetpack kept at 0.0001% in Create legend chests only.
  - **Aether / Deep Aether** (6 tables): divine/pure/light theme — fairy/heal/
    premier balls, moon/shiny stones, feathers; Beast Ball preserved; no
    legendary items.
  - **Deeper Darker / Otherside** (2 chest tables): dark/Ghost/Sculk — dusk
    ball/stone, random Ghost/Dark TMs, defensive held items rare; Beast Ball
    pool preserved.
  - **Villages** (CTOV, Towns & Towers, BWG — 15 tables): keep vanilla village
    loot + light sprinkle (berries, basic balls, random TM in libraries, one
    Create item in smiths, dusk ball in Salem/halloween).
  - **Explorify / Beautify / Supplementaries** (5 tables): camp supplies,
    dark-forest/mausoleum dusk theme, botanist berries, aquatic galleon
    (dive/lure/net balls, poké rod + fishing smithing template).
- Random TMs added to several structure pools (via SimpleTMs type tags) so loot
  isn't always about rare items.

**Item rarity tuning**
- **Golden Poké Snack** → 0.01% rare roll (was normal pool).
- **Exp Candy** tiered: XS common, S 0.5%, M 0.1%, L 0.01%, XL not lootable.
- **Create components** tiered: andesite alloy uncommon, brass rare (low count),
  electron tube 0.1%, precision mechanism 0.01%.
- **XP Nuggets** reduced (max 5, weight 1) — were far too common.
- **Empty Z-Crystal** available at 0.01% in endgame (Ultranecrozium stays out).
- **Chunk Loader** fully blacklisted (Item Obliterator) — no recipe, no loot,
  hidden from JEI.
- **Nuclear reactor parts** in a dedicated 0.0001% pool, separate from the
  endgame/legendary/mythic pools.

**Resource packs**
- Updated Fresh Waystones Texture to 3.3; re-enabled Fresh Animations,
  RCT Trainer Animation and Fresh Moves in default options (15/15 active).
- Added **Gazai's Cobblemon Utility+** resource pack (retexture/rename).

**Fix**
- Datapack load order: `steamon-tweaks` must load last so its recipe overrides
  win over mod runtime datapacks (some disables were being overwritten).

### Added
- **Oh The Biomes We've Gone** 2.6.0 — a large biome and worldgen expansion
  (new overworld and nether biomes, trees, blocks). Client + server. Uses the
  TerraBlender, Oh The Trees You'll Grow, GeckoLib and CorgiLib libraries
  already in the pack.
- **Myths and Legends** 1.9.0 (Cobblemon sidemod) — adds key items and new
  spawning conditions so Legendary and Mythical Pokemon are obtained through
  special items and location based rituals instead of appearing on their own.
  Client + server (Cobblemon and Architectury already in the pack).
- **WorldEdit** 7.3.8 is now on the client too (was server only) — in-game
  world editing available client side (single player and staff tooling).
- **Tomtaru's Cobblemon and Farmer's Delight Tweaks** 2.0.3 — integration tweaks
  between Cobblemon and Farmer's Delight. Client + server.
- **Cobblemon Raid Dens** 0.11.3 — raid dens where players fight and catch
  Pokemon in group encounters. Client + server.
- **Cobblemon Journey Mounts** 1.7.2 — ride Pokemon as mounts to travel.
  Client + server.
- **Create: Design n' Decor** 2.2b — decorative blocks and building parts for
  Create. Client + server.
- **Cobblemon: Armory** 1.5.4 — craftable armor and weapons themed after
  Pokemon. Client + server.
- **Cobblemon Drop Loot Tables** 1.9.0 (+ Cobblemon Tim Core) — per Pokemon
  custom drop tables (server side, drops configured via datapack).
- **MVS - Moog's Voyager Structures** 5.0.14 (+ Moog's Structure Lib) — extra
  overworld structures to explore. Server side.
- **YUNG's Cave Biomes** 3.1.1 — new cave biomes and underground variety.
  Client + server (uses YUNG's API already in the pack).
- **Catch Indicator** 1.7.0 — visual catch/seen/shiny indicator on Pokemon
  nametags. Client only.
- **Cobblemon Utility+** 1.7.4 — IV/EV bottle caps, feathers, candies, relics
  and more. Client + server. All 44 of its crafting recipes are disabled via
  the steamon-tweaks datapack, so these items are obtained through loot/rewards
  only, not crafting.

### Removed
- **Myths and Legends Zygarde items** (zygarde_cell/core/cube) blacklisted via
  Item Obliterator (recipes, loot and inventories cleared, hidden from JEI).
  Mega Showdown handles Zygarde instead.
- **Cobblemon Utility+ bottle caps (except Golden Cap) and candies** — the 25
  silver/obsidian/void/shining/wooden caps plus common/master candy are
  blacklisted via Item Obliterator (hidden from JEI, removed from loot). Only
  the Golden Cap remains obtainable. Also pulled from the Moog's loot tables.
- **FTB Quests questing system** — the pack now ships a quest line through FTB
  Quests. FTB Library and FTB Quests are CurseForge only and cannot be
  redistributed in a Modrinth .mrpack, so the two builds differ:
  - **CurseForge build**: FTB Library + FTB Quests 2101.1.18 are installed
    automatically alongside Cobblemon Quests.
  - **Modrinth build**: ships **FTBChecker** 1.3.0 (client) which shows a
    startup screen listing FTB Library and FTB Quests with their CurseForge
    download links, asking the player to install them manually.
- **Cobblemon Quests Reloaded** 1.3.5 (FTB Quests addon) — Cobblemon quest
  tasks and rewards (catch, defeat, KO, level, evolve, XP) plus a **Defeat NPC
  Trainers** task compatible with Radical Cobblemon Trainers (RCT), so quests
  can target trainer battles. Client + server. Inert until FTB Quests is
  installed. Replaces the base Cobblemon Quests (same mod id, drop-in fork).
- **Cobblemon - Exp. All** 0.0.1 — shares battle experience across your whole
  party like the Exp. Share. Client + server.
- **CC: Tweaked** 1.120.0 — ComputerCraft: programmable computers, turtles and
  peripherals with a Lua API. Client + server.
- **Armor of the Ages** 1.5.10 — animated armor sets themed after various
  cultures. Client + server.
- **CosmeticArmours** 1.5.3.1 — cosmetic armor slots to change your look
  without losing stats. Client + server.

### Changed
- WorldEdit side switched to both (client + server).
- Disabled natural spawns for 74 Legendary and Mythical Pokemon that can be
  obtained through Myths and Legends key items (datapack override, enabled
  false on the AllTheMons legendary_spawns_atm entries). They are now caught
  through the special items only. The 8 without a Myths and Legends item
  (Chien-Pao, Chi-Yu, Wo-Chien, Manaphy, Phione, Munkidori, Okidogi,
  Fezandipiti) still spawn naturally so they stay obtainable.

### Removed
- **Harvest with ease** (kept RightClickHarvest, which is more popular and better maintained).
- **Dark Paintings**.
- All **Let's Do** mods: Beachparty, Farm & Charm, Meadow, Vinery.
- **Immersive Lanterns**.
- **Cobblemon Effectiveness** — redundant with Cobblemon Move Inspector, which
  already shows type effectiveness plus move power, accuracy and description.
- **Only Hammers And Excavators** — area mining gadget, overlaps Create tooling.
- **Durability Tooltip** — redundant with Jade, which already shows durability.
- **Exposure: Polaroid** — wall decor overlap with Immersive Paintings (base
  Exposure mod kept).
- **Tectonic** — it forced its terrain generator onto every world preset except
  vanilla default, which broke superflat worlds (they generated normal terrain).
- **Terralith** — it conflicts with Oh The Biomes We've Gone over biome feature
  ordering ("Feature order cycle found"), which crashed world generation. BWG is
  kept as the overworld biome overhaul; Terralith removed to fix the cycle.
- **Cobblemon Industries** and **Cobblemore Library** — kept Create: Klinks n'
  Klangs instead. Klinks n' Klangs does not depend on Cobblemore Library.
- **EasyAFK** and **Starter Kit** — trimmed; their roles overlap with FTB
  Essentials on the server. Also removed the orphan Essential Commands config.

### Performance
- **Sodium Dynamic Lights** switched from REALTIME to FAST mode — REALTIME
  recomputed lighting every frame and roughly halved FPS while holding a torch
  (120 to 60). FAST keeps dynamic lighting with no visible difference and
  restores the FPS.
- **Noisium** 2.3.0 added — optimizes biome/noise world generation, which is
  the heaviest part of this biome-rich pack. Client + server.
- **C2ME** `globalExecutorParallelism` set to 13 (from default ~9) to use more
  CPU threads for chunk generation. Config shipped in client and server.
- **Almost Unified** 1.4.2 added — unifies duplicate items shared between mods
  (plates, sheets, alloys, gears...) via common `c:` tags, so recipes point to
  a single item. Client + server.

## [1.9.0] - 2026-07-17

### Added
- **Create: Numismatics** — a Create styled currency mod adding vendors, a
  bank terminal, depositors and coins for player run shops. Client + server.
- **WorldEdit** 7.3.8 — in-game world editing for staff. Server only.

### Updated
- **JEI** 19.27 -> 19.39 (required by the Sophisticated family updates).
- **Create Slice & Dice** 4.2.4 -> 4.3.2 (required by Create Encased 1.9).
- Major Create ecosystem bumps: **Create: Connected** 1.2.2 -> 1.3.2,
  **Create: Central Kitchen** 2.4.0 -> 2.5.0, **Create: Dragons Plus** 1.10.1
  -> 1.11.2b, **Create Encased** 1.8.1 -> 1.9.0-ht1, **Create Crafts &
  Additions** 1.5.11 -> 1.6.0, **Create Cobblestone** 1.4.9 -> 1.4.11,
  **Create: Integrated Farming** 1.2.2 -> 1.2.6, **Create: Let The Adventure
  Begin** 4.0.0 -> 4.0.3, **Create Stuff 'N Additions** 2.1.3 -> 2.1.4.a.
  Client + server.
- **Cobblemon Smartphone** 1.0.9-rev01 -> 1.1.1, **Cobblemon: Create
  Industries** 1.3.2 -> 1.5.0. Client + server.
- **Lithium** (server) 0.15.3 -> 0.15.4, matching the client side build.
- 40+ mod patch updates across the rest of the pack (Cobblemon add-ons,
  Sophisticated Storage/Backpacks family, GeckoLib, ModernFix, Moonlight
  Lib, Puzzles Lib, Balm, Kiwi, Lithostitched, Waystones, Lootr, ServerCore,
  FancyMenu, Terralith, Tectonic, Amendments and general QoL/decoration
  mods). No gameplay-breaking changes expected.

### Notes
- **Xaero's Minimap/World Map stay on 26.2.1/1.42.0**: the 26.3/1.43 builds
  require the new XaeroLib which is not published on Modrinth yet.
- **Sodium stays on 0.6.13**: the dynamic lights ecosystem (Sodium Options
  API, Sodium Dynamic Lights, Create Dynamic Lights, Immersive Lanterns) is
  not compatible with Sodium 0.8 yet. **Supplementaries stays on 3.6.4** for
  the same reason (3.7+ requires Sodium 0.8). **Enchantment Descriptions
  stays on 21.1.9** (21.1.10 requires a newer NeoForge).
- The **Holystone Stove** (Aether's Delight) crafting recipe is disabled on
  the server: the block crashes when used for cooking with the current
  Farmer's Delight, with no upstream fix available.

## [1.8.2] - 2026-07-10

### Changed
- **Cobblemon Spawn Alerts** is now preconfigured. The multiplayer warning
  popup is disabled, and alerts are limited to shinies, legendaries,
  mythicals, ultra beasts, paradox Pokemon and ultra rare spawns. Normal
  rare spawns no longer trigger an alert.

## [1.8.1] - 2026-07-09

### Fixed
- **Open Parties and Claims** updated 0.26.2 to 0.27.6 to fix a mod loading
  error where the updated Xaero's Minimap and World Map required
  OpenPartiesAndClaims 0.27.0 or above.

## [1.8.0] - 2026-07-09

### Added
- **Trash Cans** — adds trash cans that void items, fluids and energy. Items
  and fluids can be whitelisted or blacklisted, and an energy transfer limit
  can be set. Client + server.

### Changed
- **Xaero's Minimap** updated 25.3.13 to 26.2.1.
- **Xaero's World Map** updated 1.40.16 to 1.42.0.

### Removed
- **NeoEssentials** (server) — replaced by a manual server-side setup, not
  tracked in this repo.

## [1.7.0] - 2026-07-09

### Added
- **Create: Klinks n' Klangs** — a Create x Cobblemon compatibility mod. Every
  Cobblemon potion, heal and vitamin now has a fluid and can be mixed, filled
  and emptied with Create machines. Adds Pokeball Assembly (cast blank balls,
  apply a stencil with a Deployer, finish with paint) for large scale factories.
  No original Cobblemon recipes are disabled, and every process shows up in JEI.
  Replaces Create Cobblemon Potion. Client + server.
- **Create: Blocks & Bogies** — larger train bogies (with and without valve
  gear) and more parts for Create's railway system. Client + server.
- **Immersive Paintings** — drag and drop your own images to create custom
  paintings and hang them at any size, on servers too. Client + server.
- **Fzzy Config** (dependency of Immersive Paintings) — shared config library.
  Client + server.

### Changed
- **Kotlin for Forge** updated 5.11.0 to 5.12.0.

### Removed
- **Create Cobblemon Potion** — replaced by Create: Klinks n' Klangs, which
  covers the same Cobblemon potion brewing and adds vitamins and Pokeball
  Assembly on top.

## [1.6.4] - 2026-07-05

### Added
- **Construction Sticks** — place many blocks at once to build faster (five tiers
  from Wood to Netherite, plus upgrades). Client + server.

## [1.6.3] - 2026-07-05

### Added
- **Maintenance Mode** (server) — lets admins put the server in maintenance so only
  allowed players can join. No client update needed.

## [1.6.2] - 2026-07-05

### Added
- **Create: Threaded Trains** (server) — runs the railway network calculations on
  a separate thread parallel to the server tick, big win for large train networks.
  No client update needed.

### Removed
- **Noisium** (server) — abandoned/archived worldgen optimizer, redundant with
  C2ME which already handles parallel chunk generation.

## [1.6.1] - 2026-07-05

### Added
- **Lithium** (client) — game-logic optimizations now run client-side too.

### Changed
- **ServerCore tuning** — enabled dynamic performance scaling, prevent-moving-into-
  unloaded-chunks (fewer lagspikes on chunk load), villager lobotomization, fast
  biome lookups and duplicate-fluid-tick cancelling.
- **Frogport (Package Port) reach** increased from 5 to 9 blocks.

### Fixed
- Removed orphaned `GLARES`/`RASCALS` mobcap categories (from the removed Friends
  & Foes mod) that made ServerCore's config invalid and blocked its optimizations.

## [1.6.0] - 2026-07-05

### Added
- **Create Cobblemon Potion** — brew Cobblemon medicines at scale with Create
  (Mechanical Mixer + Basin + Spout).
- **Berry Pouch [Cobblemon]** — a pouch to carry your Cobblemon berries.
- **Berry Harvester** — Create Mechanical Harvesters can now auto-harvest and
  replant Cobblemon berry bushes.
- **Echo Shard** recipes: 1 amethyst shard + 1 sculk (crafting), 1 Heart of the
  Deep cut into 8 echo shards (stonecutter), and a Create deploying variant
  (apply sculk on an amethyst shard).
- **Shulker Shell** recipe: 5 dried chorus flowers in a helmet shape around 1
  popped chorus fruit.

### Removed
- Our custom Create mixing recipes for Cobblemon medicines (27 `med_*` recipes)
  are replaced by the Create Cobblemon Potion mod.

## [1.5.6] - 2026-07-04

### Added
- **WorldEdit** (server) — re-added after the 1.5.5 revert; kept for admin world
  editing (its only issue was a one-time startup cost, not in-game lag).

## [1.5.5] - 2026-07-04

### Removed
- **Alternate Current**, **KryptonFoxified**, **WorldEdit** (server) — reverted the
  1.5.4 server-side additions after they were linked to severe TPS drops. Create
  config improvements (schematicannon speed, longer tracks, reactor rod lifespan)
  from 1.5.4 are kept. (WorldEdit re-added in 1.5.6.)

## [1.5.4] - 2026-07-04

### Added
- **Alternate Current** (server) — faster redstone engine, drastically lower tick
  time on large redstone circuits. No client update needed.
- **KryptonFoxified** (server) — network stack and entity tracker optimizations.
  No client update needed.
- **WorldEdit** (server) — world editing tools for admins (`//set`, `//copy`, etc.).
### Updated
- **Entity Culling** (client) 1.10.2 -> 1.10.5 — skips rendering entities hidden
  behind blocks for better client FPS.

### Changed
- **Schematicannon** is now much faster (delay 10 -> 2 ticks between blocks).
- **Train tracks** can be placed in longer stretches at once
  (`maxTrackPlacementLength` 32 -> 128).
- **Create Nuclear reactor rods** last longer (uranium and graphite lifespan
  3600 -> 5000 ticks).

## [1.5.3] - 2026-07-02

### Changed
- **Waystones teleport cost** — teleporting within the same dimension is now
  **free**; crossing between dimensions costs **1 level** (down from 7 levels
  same-dimension / 27 levels interdimensional). Warp plates and global waystones
  stay free.

## [1.5.2] - 2026-07-01

### Fixed
- **Removed LuckPerms** (server) — LuckPerms 5.4.140 is broken on NeoForge 1.21.1
  and caused every player to be kicked with "Invalid player data" at login.
  Permissions are already handled by NeoEssentials, so LuckPerms was redundant.

## [1.5.1] - 2026-07-01

### Fixed
- Removed the obsolete `steamon-gym-badges` resource pack (badges are now real
  KubeJS items with their own textures). This also drops the dev-only `.bat`/`.py`
  helper files that CurseForge rejected, unblocking the CurseForge upload.

## [1.5.0] - 2026-07-01

### Added
- **KubeJS** (+ Rhino) — scripting backbone for the new gym badge system.
- **Gym Badges** — seven collectible gym badges (Chaos, Carnival, Greenhouse,
  Terapagos, Frostfae, Iron Will, Aether) as real items with custom art. Right
  click to auto-equip; each plays an equip sound.
- **Badge Case** — a craftable accessory (2 string + 2 leather + 1 gold nugget)
  worn in the charm slot; it opens a dedicated row of badge slots so you can
  display the badges you have earned.
- **Badge accessory slot** (Curios) — a dedicated slot type for badges, shown in
  the accessories screen with its own icon.

### Changed
- Server pack rolls up the 1.4.1 server-only changes (Essential Commands removed,
  NeoEssentials tracked, anti-spam disabled, Create Spout poison recipes).

## [1.4.1] - 2026-06-30 (server only)

### Added
- **Create Spout poison recipes** (steamon-tweaks datapack) — all 10 Deep Aether
  poison conversions are now automatable with a Create Spout filling
  `deep_aether:poison_fluid` (250 mb each): enchanted berry to blue berry,
  enchanted dart/dart shooter to golden, enchanted gravitite to gravitite ore,
  healing stone to holystone, potato to poisonous potato, remedy bucket to
  poison bucket, quicksoil glass to quicksoil, clorite to raw clorite, skyroot
  remedy bucket to skyroot poison bucket.

### Removed
- **Essential Commands** removed (server) — it duplicated and conflicted with
  NeoEssentials (both registered /home, /back, /spawn, /tpa, /warp, etc.),
  causing player-join kit errors and command clashes. NeoEssentials is now the
  single essentials/permissions/chat provider.

### Changed
- **NeoEssentials** is now tracked in the packwiz server pack (was deployed
  manually) so it survives modpack re-installs/updates.
- **Anti-spam filter disabled** in the NeoEssentials chat config — the split-config
  AntiSpamManager threw a "config is null" exception on every chat message,
  flooding the server thread and causing multi-second tick stalls.

## [1.4.0] - 2026-06-30

### Added
- **Toni's Immersive Lanterns** — placeable hanging/standing lanterns and
  decorative lighting (uses Accessories, already in the pack).
- **Aether's Delight** — Farmer's Delight-style cooking with Aether ingredients.
- **Accessories Compatibility Layer** (+ TxniLib) — runs Curios on top of
  Accessories so there is a single accessory interface instead of two separate
  ones. Both systems stay installed (mods depend on each); players only see one.
- **Resource Pack Overrides** (client) — keeps your resource packs enabled and
  ordered across server restarts/reconnects.
- **Create x Aether recipes** (steamon-tweaks datapack) — crushing for Ambrosium
  Ore, Zanite Ore and Holystone, plus compacting Ambrosium/Zanite shards into
  blocks. Automate Aether material processing with Create.

### Removed
- **Create Live Radio** removed (client + server).
- **Friends & Foes** (and the Beekeeper Hut addon) removed — the Glares were
  accumulating in large numbers and contributing to server lag spikes.
- **Stack Refill** removed from the client pack (it was already removed
  server-side in 1.3.3 to fix the inventory-shuffle bug).

### Changed
- **Enchanted Golden Apple** Create recipe rebalanced: 25% chance for the
  enchanted apple, otherwise a weighted consolation drop (gold nugget, apple,
  gold ingot, or golden apple).

## [1.3.3] - 2026-06-29 (server only)

### Added
- **LuckPerms** (server-side) — permission/group management backing the
  moderator and admin roles (also drives the Discord moderation bridge).
- **Enchanted Golden Apple** Create sequenced-assembly recipe (steamon-tweaks
  datapack): golden apple + 1000mb experience + 25mb fire resistance + a press.
  Yields the enchanted apple 25% of the time; the rest of the time it returns a
  weighted consolation drop (gold nugget, apple, gold ingot, or golden apple).

### Removed
- **Stack Refill** removed from the server — its server-side auto-refill was
  reorganising players' inventories on its own (items moving between slots,
  hotbar tool jumping back to the first slot). This is a known Stack Refill
  behaviour when a held stack runs out. Removed server-side to stop the
  inventory shuffling. Also removed from the client pack (no client release cut
  yet — that will follow in a later client update).

### Fixed
- **Empty `c:foods/milk` tag** — several cooking recipes (Cultural Delights'
  Spicy Curry, Brewin' & Chewin', End's Delight) require the `c:foods/milk`
  item tag, but no mod populated it, so the ingredient showed as an empty tag
  and the recipes were uncraftable. Added a steamon-tweaks datapack tag mapping
  `minecraft:milk_bucket` into `c:foods/milk`.

## [1.3.2] - 2026-06-17

### Fixed
- **Sophisticated Storage** bumped to 1.5.60 (from 1.5.47) — Storage 1.5.47 was paired with Sophisticated Core 1.4.58 in 1.3.0, but that combination is incompatible: Storage 1.5.47 references `UpgradeGuiManager$IUpgradeInventoryPartFactory`, a class that does not exist in Core 1.4.58, causing a client crash at startup (`NoClassDefFoundError` during `RegisterMenuScreensEvent`). 1.5.60 is the Storage build released alongside Core 1.4.58 and matches its API.

## [1.3.0] - 2026-06-17

### Added
- **Create Live Radio** (1.0.2) — play in-game radio stations and music streams powered by the Create mod's rotational energy. Place a receiver block, spin it with a Create power source, and tune in to internet radio.
- **Create: Connected** (1.2.2) — quality-of-life additions for Create: displays, nixie tubes, and linked controls that make large Create builds easier to wire and monitor.
- **Sophisticated Storage Create Integration** (0.1.17) — connects Sophisticated Storage barrels and chests to Create logistics: filter items in and out with funnels, read stock levels with Create readers, and automate sorting through conveyor belts.
- **Sophisticated Backpacks Create Integration** (0.1.6) — lets Create funnels and belts interact with Sophisticated Backpacks, so automated crafting lines can pull from and push into backpacks directly.

### Fixed
- **Sophisticated Backpacks** bumped to 3.25.63 and **Sophisticated Core** bumped to 1.4.58 — the Backpacks Create Integration requires Sophisticated Backpacks 3.25.55 or above (and that version in turn requires Sophisticated Core 1.4.55 or above). The previous versions caused a crashloop on server boot.

## [1.2.7] - 2026-06-16 (server only)

### Removed
- **Chunky** removed — world pre-generation around spawn is done, the mod no
  longer had any task running (just sitting loaded). Removed from server/ and
  client/ in the repo. Can be re-added later if new areas need pre-generating.

## [1.2.6] - 2026-06-16 (server only)

### Removed
- **CobbleDex (rei-emi-jei)** removed from the server — it is a client-side
  Pokedex UI addon that was wrongly running server-side, re-syncing ~1 MB of
  Pokedex data to every client on each login (on the main thread), causing a
  lag spike at every connection. Removed from server/ and client/ in the repo
  (client keeps it until the next client release).

## [1.2.5] - 2026-06-16 (server only)

### Added
- **Item Obliterator** + **Necronomicon API** (server-side) — removes the
  Eternal Steak and Everlasting Beef (Artifacts) everywhere: inventories, chests,
  drops, and disables their recipes. These items were too strong (infinite food).
  Server-only, no client update needed.

## [1.2.4] - 2026-06-15

### Changed
- **Cobblemon Smartphone** updated to 1.0.9-rev01 — PokeNav and Waystone no longer require the item in your inventory (now part of the smartphone upgrade system, crafted smartphones come pre-upgraded). Removed the server-side `waystone_free` smartphone action override, which is now handled natively by the mod.

### Added
- **Deep Aether** (1.21.1-1.1.5.1) — expands the Aether dimension with new biomes, mobs, and structures.
- **TerraBlender** (4.1.0.8) — required dependency for Deep Aether.

## [1.2.3] - 2026-06-11 (server only)

### Added
- **EasyAFK** (server-side) — marks idle players as AFK and kicks them after
  5 minutes of inactivity, with anti-bypass checks (boat / water flow). Clients
  are unaffected (server-only), no client update needed.

## [1.2.2] - 2026-06-11

### Added
- **Navas ZA Megas** — adds the Mega Evolutions from Pokémon Legends Z-A to
  Cobblemon (requires Mega Showdown, already in the pack).

## [1.2.1] - 2026-06-09

### Added
- **Cultural Delights** — Farmer's Delight expansion adding regional dishes and
  cooking ingredients.
- **Pet Your Cobblemon** — pet and interact with your Pokémon.
- **Cobblemon Unchained** — Cobblemon gameplay expansion.

### Removed
- **Snow Real Magic** — caused a server crash during entity pathfinding.
- **Carry On** — recurrent crash that disconnected all players.
- **Friends for Life**.

## [1.2.0] - 2026-06-04

Big update bundling everything since 1.0.7: claim protection, recipes, and a
performance pass on both client and server. Detailed per-step notes are kept
below (1.0.8 → 1.0.17).

### Performance
- **Client FPS:** added **BadOptimizations** (engine-level optimizations) and
  **Sodium Extra** (OptiFine-style video settings — lower particles, fog,
  clouds, animations to gain FPS on weaker PCs without losing any content).
- **Dropped Saturn** (redundant — its mixins were all overridden by Lithium /
  ModernFix, doing nothing but spamming conflict warnings).
- **Added C2ME** (Concurrent Chunk Management Engine) for multithreaded chunk
  generation/loading — big help against exploration freezes.
- **Pre-generated** the area around spawn (Chunky) so generation lag is gone
  inside the played zone.
- `entity-broadcast-range-percentage` lowered to 80 (server).

### Claim protection (OPAC) — per-claim toggles, protected by default
- Armor stands & hat stands, decorations (bell, globe, hourglass, clock, flags,
  etc.), the whole Create ecosystem (interact only), and all remaining modded
  containers (backpacks, gilded chests, easy villagers, kegs, cabinets, etc.).
- Vault interaction (toggle, on by default). Warp plate right-click removed.
- Carry On: picking up other players disabled.
- You can break your own gravestone in any claim.

### Mobs
- Zombie/Skeleton Horse traps disabled (In Control).

### Recipes (steamon-tweaks datapack)
- Create recipes added: blank TR / blank TM (sequenced assembly + soap),
  Zygarde Cell, Disc Fragment 5.
- Ender Transmission transmitters reworked (crying obsidian / eye of ender /
  warp stone); chunk loader recipe removed.
- Crying obsidian no longer obtainable via Haunting.
- **Removed the Easy Villagers mod entirely** (client + server), along with its
  datapack recipe and its entries in the OPAC Modded_Storage group.

## [1.0.17] - 2026-06-03

Server-only release (client stays on 1.0.7). Recipe overrides via the
`steamon-tweaks` datapack.

### Changed
- **Ender Transmission transmitters reworked.** Energy / item / fluid
  transmitters now use crying obsidian (was obsidian), eye of ender (was ender
  pearl) and a warp stone (was eye of ender). The chunk loader recipe is removed.
- **Easy Villagers are now Create-only.** All seven blocks (trader, auto trader,
  breeder, converter, farmer, incubator, iron farm) can only be made in a
  Mechanical Crafter, not the vanilla crafting table.

### Removed
- **Crying obsidian can no longer be made by Haunting** (disabled the create_sa
  and create_ultimate_factory haunting recipes), keeping it a deliberate
  ingredient.

## [1.0.16] - 2026-06-03

Server-only release (client stays on 1.0.7).

### Fixed
- **Supplementaries statue moved from Decorations to containers.** The statue
  has an item slot, so it belongs to `Modded_Storage` (protected like a
  container), not the cosmetic `Decorations` group.

### Changed
- **Seats group extended to every modded sittable.** Added CobbleFurnies
  (chairs/armchairs/stools/sofas tags), let's-do Meadow (chairs, benches,
  sofas), Beachparty (beach/palm chairs, bar stool, towel) and Vinery chair on
  top of Create / Comforts / Another Furniture. Sitting stays enabled by default.

## [1.0.15] - 2026-06-02

Server-only release (client stays on 1.0.7). Three new per-claim OPAC toggles,
all protected by default and enableable by the claim owner.

### Added
- **Decorations toggle** — interaction with purely cosmetic blocks (vanilla
  `bell`, Supplementaries globe / sepia globe / hourglass / clock / flags /
  crystal display / doormat / statue / faucet / bellows / candelabra / candle
  holders / sconces / relayer / turn table).
- **Create toggle** — `Create{create*:*}` covers the whole Create ecosystem
  (Create + all its addons), interaction only (no breaking), so visitors can't
  mess with machines in a claim unless the owner allows it.
- **Modded containers expanded** — `Modded_Storage` now also covers
  Sophisticated Backpacks, Cobblemon gilded/gimmighoul chests, Easy Villagers,
  Supplementaries safe/jar/urn/flower box/lunch basket, Supplementaries Squared
  sacks, Aether chests, Brewin' kegs, the let's-do / nether's-delight cabinets,
  Farm & Charm bags, Miner's Delight basket, and Vinery containers. (Vanilla,
  Spud's Shop and Lootr stay handled separately.)

## [1.0.14] - 2026-06-02

Server-only release (client stays on 1.0.7).

### Changed
- **Armor stand / hat stand protection is now a per-claim toggle (claim-aware).**
  Dropped the global lockout. Added `anything$Armor_Stands{minecraft:armor_stand}`
  and `anything$Hat_Stands{supplementaries:hat_stand}` as OPAC optional entity
  exception groups with player-config options. Result: outside claims anyone can
  interact; inside a claim it is protected by default (`N`), and each claim owner
  can enable it for their own claim from the OPAC menu.

### Fixed
- **You can now break your own gravestone in any claim.** Added
  `break$gravestone:gravestone` to `forcedBlockProtectionExceptionList`. OPAC no
  longer blocks breaking the grave inside claims; the Gravestone mod's own
  `only_owners_can_break=true` still restricts it to the grave's owner (+ admins),
  so only you can break your grave, anywhere.

## [1.0.13] - 2026-06-02

Server-only release (client stays on 1.0.7).

### Changed
- **Armor stand / hat stand interaction blocked server-wide again.** Re-added
  `minecraft:armor_stand` and `supplementaries:hat_stand` to
  `completelyDisabledEntityInteractions`. Root cause of the theft was found: the
  Spawn claim had `entitiesByPlayers = "E"` (all entities open to everyone), so
  claim-based protection couldn't help there. The global block is the reliable
  fix — it stops item theft from both stands everywhere without touching other
  entities. Trade-off: stands are decorative only (nobody, owner included, can
  equip/remove items). Breaking/placing still works.

## [1.0.12] - 2026-06-02

Server-only release (client stays on 1.0.7).

### Changed
- **Armor stand / hat stand protection is now claim-based again.** Dropped the
  server-wide `completelyDisabledEntityInteractions` lockout (which blocked the
  owner too) and removed the `Armor_Stands` exception group entirely, so both
  entities fall under the base `entitiesByPlayers` claim protection only: the
  claim owner and party can use them, others cannot. (Testing whether this holds
  against the Aether arms / Supplementaries interaction paths.)

## [1.0.11] - 2026-06-02

Server-only release (client stays on 1.0.7).

### Removed
- **Old starter kits Starter1–Starter7 dropped.** Only the new `Default` kit
  remains, so every new player gets the same up-to-date kit.

## [1.0.10] - 2026-06-02

Server-only release (client stays on 1.0.7).

### Changed
- **Armor stands and hat stands can no longer be interacted with — anywhere, by
  anyone.** Both are entities (`minecraft:armor_stand`,
  `supplementaries:hat_stand`) whose item slots could be looted even inside
  claims: the Aether arms mixin and Supplementaries route the take/equip through
  a code path that bypassed OPAC's claim protection. Added both to OPAC's
  `completelyDisabledEntityInteractions`, which blocks interaction server-wide
  and is not bypassable. They stay decorative — placing and breaking them still
  works, only equipping/removing items is gone. A true claim-aware block is not
  possible with these mods.

## [1.0.9] - 2026-06-02

Server-only hotfix (client stays on 1.0.7).

### Fixed
- **End lockout disabled and de-bugged.** The 1.0.8 lockout used
  `execute in the_end as @a`, which does not filter players by dimension (the
  `in` only sets the execution dimension) — so every player, including those in
  the overworld, was teleported to spawn every tick and could not move. The
  function is now correct (`execute as @a if dimension minecraft:the_end`) but
  left **out of the `tick` tag**, so the End is open again. Re-enable by adding
  `steamon:disable_end_tick` back to the tick tag.

## [1.0.8] - 2026-06-02

Server-only release (client stays on 1.0.7). Config tweaks to mob spawning,
claim protection, Carry On, and a temporary End lockout.

### Changed
- **Zombie and Skeleton Horse traps disabled.** In Control now denies
  `minecraft:skeleton_horse` and `minecraft:zombie_horse` outright. The
  previous hostile-only spawn deny rule never caught them, since trap horses
  are not flagged hostile, so lightning storms kept spawning skeleton-horse
  traps.
- **Warp plate no longer interactable by right-click in claims.**
  `waystones:warp_plate` was removed from the OPAC `Waystones` exception
  group. Warp plates still work by walking onto them; only the right-click
  interaction in foreign claims is gone.
- **Carry On: picking up other players is disabled** (`pickupPlayers = false`).
- **The End is closed for now.** A `steamon-tweaks` datapack tick function
  bounces any player who enters `the_end` back to the overworld spawn. Vanilla,
  reversible — remove `steamon:disable_end_tick` from the `minecraft:tick` tag
  to re-open it.

### Added
- **Vault exception in OPAC** (`minecraft:vault`), enabled by default on the
  server and toggleable per claim. Lets players activate vaults inside claims.

## [1.0.7] - 2026-05-31

Cleanup release: drops two unused mods that were silently bloating the
client download, and unblocks the CurseForge auto-publish pipeline.

### Removed
- **WATERMeDIA: Multimedia API** and its companion **wm_binaries** (171 MB
  of media codecs) dropped from the client. Nothing in the pack actually
  used them — no other mod referenced WaterMedia's APIs, and there's no
  feature in Steamon that needs video/audio playback in-world. Dropping
  them shaves ~180 MB off the client download for everyone.

### CI
- **CurseForge auto-publish now works end-to-end.** The previous pipeline
  uploaded the Modrinth `.mrpack` to CurseForge — CurseForge silently
  rejected those uploads (HTTP 200 + a fileId but the file never showed
  up in the dashboard) because it expects a CF-native zip with
  `manifest.json` at the root, not Modrinth's `modrinth.index.json`.
  The pipeline now runs `packwiz curseforge export` for the client and
  uploads the CF-native zip instead. Combined with the WaterMedia
  cleanup above, the CF upload fits under the API's size limit and goes
  through automatically on every release.

## [1.0.6] - 2026-05-31

Big quality-of-life pass on claims, anti-grief, and chat clutter. Adds the
Radical Trainer Card to starter kits, fixes Magnum Torches blocking your own
party send-outs, and drops two orphan mods.

### Added
- **Radical Trainer Card** in every starter kit (slot 9). New players can
  start tracking and challenging RCT trainers immediately, no detour to
  find the card item.
- **Carry On blacklist extended** to cover the rest of the modded content
  that was still pickup-able by accident: every Exposure block + entity,
  the Spud's Shops blocks, every Let's Do block + entity (Meadow, Vinery,
  Nethervinery, Farm & Charm, Beachparty), the three Immersive mods
  (Furniture, Melodies, Aircraft), the Create addons whose namespace
  doesn't start with "create" (Dreams & Desires, Molten Vents, Stam1o
  Tweaks, Slice and Dice), and RCT trainers (so you can't carry an NPC
  away mid-fight).
- **OPAC claim QoL exceptions** (default-on, owner-disablable): waystones,
  warpstones, Cobblemon healing machines and PCs all stay usable inside
  someone else's claim. Lootr blocks stay interactable even when forced
  by the owner. Harvest tools, seats, modded storage and cooking blocks
  also covered.
- **OPAC anti-grief forced rules**: gravestones, Spud's Shops blocks,
  Lootr containers and the brush/pokeball items stay interactable
  everywhere, with no opt-out — prevents lock-out exploits.

### Changed
- **Healing machine recharge is now infinite** (`infiniteHealerCharge`).
  No more sitting on a hill for two minutes mid-progression — heal up
  and keep going.
- **Resourcepack priority**: the auto-generated `mod_resources` is now
  pinned at the bottom of the list (highest priority), so mod textures
  always win over the base pack stack when there's a conflict.
- **Magnum Torch**: removed `cobblemon:pokemon` from the blacklist. The
  torch couldn't tell a wild spawn from a player sending out their own
  party, so it was breaking send-outs in claimed areas. It now blocks
  only RCT trainers (on top of vanilla hostiles).
- **Cobblemon Unchained chat notifications** silenced for hidden-ability
  and perfect-IV rolls (12 of 18 boosters). Shiny notifications are kept
  — they're rare enough to be worth the visibility. Boosters still work
  silently; you discover the reward by inspecting the pokemon.
- **Keybinds remap** (Default Options, first install only — never resets
  existing player choices): `²` opens the Cobblemon summary (was the
  smartphone), `V` opens the voice-chat menu, `N` mutes the mic.

### Removed
- **TerraBlender** dropped. Orphan dependency: Terralith 2.5+ migrated to
  Lithostitched, Tectonic uses Lithostitched too, nothing in the pack
  references TerraBlender anymore.
- **Man of Many Planes** + its Create-recipes datapack dropped. Unused
  content weight, no mod in the pack depends on it.

### Fixed
- The `unchained.notification.hidden.spawn` raw lang key no longer shows
  up in chat. Root cause was Unchained being server-side only — the
  client never had the translation file. Silencing the HA/IV notifications
  removes the issue at the source.

### CI
- **CurseForge auto-publish** added (was Modrinth-only). Same `.mrpack`
  goes to both stores.
- **Changelog auto-extraction** from `docs/CHANGELOG.md`. The same
  English changelog now ships to Modrinth, CurseForge and the Discord
  `#changelog` embed automatically — no more manual PATCH after release.
- **Featured auto-toggle on Modrinth**: on a `-release` tag, the new
  version is featured and previous versions are un-featured.
- **Pipeline speedup**: packwiz binary cached, smoke test and depcheck
  parallelised. Run time drops from ~3 min to ~1 min 15.

## [1.0.5] - 2026-05-28

### Changed
- **Claims per player lowered from 500 to 100 (Open Parties & Claims).** 500 chunks each was
  far more than anyone needs and let a few players fence off huge areas; 100 claimed chunks
  is still plenty for a base + farms while keeping the map open for everyone. Party members
  still pool their claims, and forceloads stay at 5.

## [1.0.4] - 2026-05-28

### Fixed
- **Relics research screen no longer flickers** (client). ImmediatelyFast's `enhanced_batching`
  (it batches GUI draw calls to save performance) was breaking Relics' custom research /
  ability-unlock puzzle screen, making it flash/blink. Batching is now disabled in
  `config/immediatelyfast.json` — the screen renders cleanly. Negligible perf impact, and
  it also avoids the same glitch on other complex modded GUIs.

## [1.0.3] - 2026-05-28

### Added
- **Visible Traders** (client + server): a villager's *locked* trades (the higher-tier
  offers normally hidden until you level the villager up) are now shown in the trade
  screen, so you can see what a villager will eventually sell before grinding it. Pairs
  with Easy Villagers' trade cycling. Trades revert if the mod is ever removed (no exploit).

### Changed
- **Discord bridge: advancement messages removed from chat.** Every player advancement
  used to spam the Discord #in-game-chat ("X has made the advancement …"); those messages
  are now off. Normal chat, joins/leaves and deaths still bridge as before.

## [1.0.2] - 2026-05-28

Bug-fix and balance pass: kills the night-time mobs that slipped past our spawn rules,
removes a redundant mod that made villager trades cycle twice, locks down a carriable
block, and adds the last batch of Mega-item crafting recipes.

### Removed
- **Trade Cycling** mod removed. It did the exact same thing as Easy Villagers (cycle a
  villager's offers), and both were bound to the same key — so a single press cycled the
  trade **twice**. Easy Villagers keeps the feature on **C**; now one press = one cycle.

### Changed
- **Hostile spawns tightened (In Control).** Phantoms (the night-time "insomnia" mobs)
  and village-siege / reinforcement zombies were still spawning at night because they
  don't use the normal spawn path our rule blocked. They're now denied too, and
  `doInsomnia` is off so phantoms never trigger in the first place. Spawners, trial
  spawners and summons are unaffected.
- **Carry On: Cobblemon Display Case is no longer carriable.** Picking it up with Carry On
  could drop its stored item / desync its block entity, so it's blacklisted like the
  other inventory-sensitive blocks.

### Added (custom recipes — steamon-tweaks datapack)
- **Mega items are now craftable**, so Mega Evolution no longer depends purely on finding
  drops:
  - **Keystone**: compress a Radiated Mega Meteorite block 20× in a sequenced assembly —
    70% chance to yield the Keystone, otherwise you get a plain Mega Meteorite block back.
    Also a Create deploying recipe.
  - **Mega Stone**, **Blank Z-Crystal**, **Wishing Star**, **Sparkling Stone** (light & dark):
    each gets a shaped recipe plus a Create variant (deploying / mixing / assembly).

## [1.0.1] - 2026-05-27

### Added
- **Starter Kit** (server): every new player gets a random kit on first join (1 of 7 variants) —
  a Pokédex (random color), 10 Poké Balls, Running Shoes, a Sophisticated Backpack, 10 Oran Berries,
  and 4 random-color Apricorn seeds. Admins can re-give with `/sk give <player> <kit>`.
- **Just Zoom** (client): zoom keybind set to **C**, adjustable with the scroll wheel.
- **Sodium Dynamic Lights** + **Create: Dynamic Lights** (client): held/dropped light-emitting items
  (and Create light sources) now light up their surroundings.

### Changed
- Sophisticated Backpacks are now owner-locked (other players can't open them).

## [1.0.0] - 2026-05-27 — First stable release

Out of beta. Full recap of the pack and everything that changed across the betas.

### Content & mods
- Create x Cobblemon core (MC 1.21.1 / NeoForge).
- Mega Showdown + AllTheMons x MSD (Mega Evolution, Dynamax, Terastallization, Z-Moves).
- Cobblemon addons: Fight or Flight, Unchained, Capture XP, CobbleStats, Counter, Release Rewards,
  Safe Pastures, Paleontology, CobBreeding, SimpleTMs, Cobblemon Industries (Create), Smartphone,
  PokeNav/CobbleNav, Cobbledex.
- Large Create stack (Steam'n'Rails, Createaddition, Create Nuclear, Ultimate Factory, and more).
- Worldgen: Terralith, Tectonic, Towns & Towers, CTOV, YUNG's structures, Explorify, Sky Villages.
- QoL/social: Waystones (+ teleport pets), Simple Voice Chat, Sophisticated Storage & Backpacks,
  Jade, JEI, Carry On, Gravestone, Easy Villagers, Tree Harvester, Open Parties & Claims,
  Discord <-> MC chat bridge.
- Client: Xaero's minimap (mob icons, top-right), default resourcepacks pre-enabled,
  CraftPresence ("Playing Steamon"), tuned default options.

### Changed (balance & config)
- Hostile mobs no longer spawn naturally at night, except in the Aether, the Otherside (Deep Dark
  dimension) and the vanilla Deep Dark biome. Spawners / trial spawners / summons still work.
- Cobblemon can no longer spawn in the Otherside dimension.
- Magnum Torch (diamond) also blocks wild Cobblemon and Radical trainers, wider range.
- Carry On: only block-entity blocks are carriable; Create machines & Pokémon stay non-carriable.
- Waystones: warp cost ~1 level (same dim) / ~3 levels (interdimensional).
- Claims (OPAC): 5 forceloads, 500 claims per player (stack in parties).
- Mega Showdown: multiple Megas, Dynamax anywhere, Tera shard cost reduced to 16.
- Tree Harvester: chop without sneaking, no auto-replant.
- Create Nuclear: reactor explosion disabled.
- Jade: shows all Pokémon stats (caught or not).
- Gravestone: owner-only grave breaking. Servercore perf tuning. Internal mod backups disabled.
- Eternal Steak / Everlasting Beef: loot removed (no longer obtainable).
- Minecraft tutorial (move/jump/punch a tree) disabled by default.

### Added (custom recipes — steamon-tweaks datapack)
- Smartphone: Mechanical Crafter recipe (any pokefinder + apricorn + warp stone + healing machine +
  nether star + PC + precision mechanism + ender chest); vanilla recipe removed; re-dye to any color.
- Base villager (Easy Villagers): emeralds + brown mushroom + Heart of the Deep + any crop.
- 18 Type Gems (amethyst + diamond + a type item).
- 18 Tera Shards + Stellar: gem -> 4 shards via cutting board (iron+ pickaxe / diamond+ knife) or
  Create saw; reverse 4 shards + 4 diamonds -> 1 gem; Stellar = nether star cut the same way.
- Rare Candy: Create sequenced assembly (exp candy XL -> deploy apricorn -> spout honey ->
  deploy paper -> deploy blue dye -> press); old mixing recipe removed.
- Applin apples: Sweet (honeycomb), Tart (sweet berries), Syrupy (honey bottles).
- Skeleton Skull: bone block on a cutting board (+ bonus bone meal). Wither Skeleton Skull: mixing
  (wither rose + skull) OR a 10-step sequenced assembly (80% success, scrap on failure).
- Wither Rose: haunting a poppy -> 1% wither rose / 99% ash.
- Nether Star duplication: 4 stellar shards + 4 diamonds + 1 star -> 2.
- Cobblemon staples now craftable: everstone, leftovers, lucky egg.
- All Cobblemon medicines ported to Create mixing (27 recipes, same berries as brewing);
  brewing stand & campfire still work too.

## [Unreleased]

### Added
- Initial repository structure (packwiz client + server, GitHub Actions CI)
