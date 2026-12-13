# L4D2 Addon.Helper

**[Version] 1.3.0**  
**[Python] 3.6+ (or Standalone .exe)**  
**[Game] LEFT 4 DEAD 2**  
**[Platform] WINDOWS**

**L4D2 Addon.Helper** automates porting survivor models into **Left 4 Dead 2**.

The utility handles workspace scaffolding, addoninfo.txt generation, .qc templates and batch adaptation for all 8 survivors, .smd/.dmx material parsing with .vmt generation, automated PNG -> VTF texture and HUD conversion, model compilation, and .vpk packaging directly into the game's addons directory.

---

## Contents

- [Requirements](#requirements)
- [Installation and Setup](#installation-and-setup)
- [Project Structure](#project-structure)
- [Menu Features](#menu-features)
- [Workflow](#workflow)

---

## Requirements

* Left 4 Dead 2 with Left 4 Dead 2 Authoring Tools installed via Steam (required for vpk.exe and studiomdl.exe).
* Windows OS.
* (Optional) VTFEdit (VTFCmd.exe) for automated PNG -> VTF texture and HUD icon conversion.
* (Optional) Python 3.6+ if running from source instead of the standalone .exe.

---

## Installation and Setup

1. Download the release archive and extract it to any folder.
2. Run the script or executable for the first time.
3. On first launch, a default config.json will be generated next to the program, and the app will exit.
4. Open config.json and fill in your paths:
```json
{
    "modsPath": "C:/Users/Username/Documents/L4D2_Mods",
    "L4D2Path": "C:/Program Files (x86)/Steam/steamapps/common/Left 4 Dead 2",
    "Author": "YourUsername",
    "YourStudioMDL": "studiomdl.exe",
    "VTFCMDPath": "C:/Program Files/Nem's Tools/VTFEdit/VTFCmd.exe"
}
```

* modsPath — Working root directory where all survivor projects are stored.
* L4D2Path — Root installation directory of Left 4 Dead 2.
* Author — Nickname written into addonauthor inside addoninfo.txt.
* YourStudioMDL — Compiler executable inside Left 4 Dead 2/bin (studiomdl.exe by default, or custom compilers like nekomdl.exe).
* VTFCMDPath — (Optional) Full path to VTFCmd.exe. Leave empty ("") if you convert .vtf textures manually.

5. On subsequent runs, the utility checks GitHub Releases for updates automatically (latest release: 1.3.0).
## Project Structure

When creating a project (for example, Miku replacing Zoey), the script builds the following layout inside modsPath:

```text
Miku_Zoey/
├── Decompiled/                 # Source files (.smd, .dmx, .qc, .qci)
│   ├── Viewmodel/              # First-person arm sources
│   └── Worldmodel/             # Third-person character sources
├── HUD/                        # Source Incap, Lobby, and Panel icons (.png or .vtf)
├── Textures/                   # Source character textures (.png) for batch VTF conversion
└── MikuZoey/                   # Target VPK build folder
    ├── addoninfo.txt           # Pre-filled add-on metadata
    ├── materials/
    │   ├── <MaterialSubpath>/  # Character .vmt and .vtf textures (default: survivors/Miku)
    │   └── vgui/               # Sorted VTF HUD icons
    └── models/
        ├── survivors/          # Compiled worldmodel files
        └── weapons/
            └── arms/           # Compiled viewmodel files
```
> **💡 Everyone Mode & Custom Material Paths:** Spaces in character names (e.g., Luna Snow) are kept in addoninfo.txt titles and stripped for folder names (LunaSnow). In Everyone mode, 8 survivor folders plus a shared {CharName}Materials folder are created. You can also define a custom subpath inside materials/ (e.g., Author/Game/Character/Skin01) shared across folder creation, .qc generation, .vmt generation, and PNG -> VTF conversion.

## Menu Features

### Main Menu

* 1 — View look-up: Displays a reference table mapping survivor names to their internal Source codenames (Nick = Gambler, Zoey = Teenangst, etc.).
* 2 — Create folders: Sets up the directory hierarchy, custom material subpath, and addoninfo.txt files for a single survivor or Everyone.
* 3 — Change character names: Updates the active character and target names in memory.
* 4 — Mod workspace menu: Opens the project workspace tools.

### Mod Workspace Menu

[ QC & Models ]
* 1 — Generate QC template: Creates ready-to-edit .qc templates for StudioMDL or NekoMDL (Worldmodel and Viewmodel), including NekoMDL $forceboneposrot proportion presets for all 8 survivors and $include sequence links.
* 2 — Modify QC for "Everyone": Reads a master .qc file and generates 7 adapted .qc copies for the remaining survivors (updating $modelname, v_arms_ prefixes, and .qci includes while keeping the donor master .qc intact).
* 3 — Compile all models: Recursively compiles .qc files with YourStudioMDL and automatically moves freshly built .mdl, .vvd, .vtx, and .phy files from left4dead2/models into the right build folders.

[ Materials & HUD ]
* 4 — Generate VMT materials: Generates Patch-based .vmt files with Standard (Skin, Cloth, Metal) and Anime ($HalfLambert + lightwarp) presets, or parses material names directly from .smd and .dmx files to batch-create templates.
* 5 — Convert images to textures (PNG -> VTF): Converts .png textures from Textures/ into .vtf using VTFCmd.exe with smart budget scaling (up to 5 materials: 2048px base / 1024px _e / RGBA8888 normals; 6+ materials: 1024px base / 512px _e / DXT5 normals), -srgb color handling, and automatic NORMAL / NOMIP flags.
* 6 — Convert & sort HUD icons (PNG -> VTF): Converts Incap (256x128), Lobby (128x128), and Panel (128x128) images (or uses existing .vtf files) from HUD/, renames them to match L4D1 (select_*) and L4D2 (s_panel_lobby_*) naming rules, and copies them into materials/vgui/.

[ Packaging & Game ]
* 7 — Compile to VPK (and install): Packs the project folders (all 8 survivors + Materials in Everyone mode) via vpk.exe and moves the .vpk files into left4dead2/addons.
* 8 — Clean project VPKs from addons: Removes local .vpk builds matching the active character name from left4dead2/addons after in-game testing.

[ Project ]
* 9 — Mod Selector: Lists valid Character_Survivor projects inside modsPath and loads the selected project's metadata.

## Workflow

1. **Initialize Project:** Select 2 (Create folders) in the Main Menu, enter your character name and target (Everyone or a specific survivor), and specify your preferred material subpath.
2. **Generate & Configure QC:** Open 4 (Mod workspace menu) → 1 (Generate QC template) to create your master .qc files in Decompiled/Worldmodel and Decompiled/Viewmodel, then place your .smd/.dmx and .qci files alongside them.
3. **Replicate QC (Everyone mode):** Run 2 (Modify QC for "Everyone") on each master .qc to generate files for the other 7 survivors.
4. **Compile Models:** Run 3 (Compile all models) to build and auto-sort all model binaries into the VPK build folders.
5. **Materials & Textures:** Drop raw .png textures (_d, _n, _e, shader) into Textures/, run 5 (Convert images to textures), and generate matching .vmt files via 4 (Generate VMT materials) (manually or via .smd/.dmx parsing).
6. **HUD Icons:** Drop Incap, Lobby, and Panel files into HUD/ and run 6 (Convert & sort HUD icons).
7. Pack & Test: Run 7 (Compile to VPK) to install the add-on(s) into left4dead2/addons, test in-game, and use 8 (Clean project VPKs) whenever you want to clear test builds.
