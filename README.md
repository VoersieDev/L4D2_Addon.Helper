# L4D2 Addon.Helper

**[Version] 1.2.0**  
**[Python] 3.6+ (or Standalone .exe)**  
**[Game] LEFT 4 DEAD 2**  
**[Platform] WINDOWS**

**L4D2 Addon.Helper** automates porting survivor models into **Left 4 Dead 2**. For detailed documentation, structure, and usage instructions of version 1.2.0, please refer to the project repository.

The script handles folder hierarchy creation, `addoninfo.txt` generation, batch adaptation of `.qc` files for all characters, model compilation, and packaging the finished mods into `.vpk` files—with an option to automatically move them into the game directory.

---

## Contents
- [Requirements](#requirements)
- [Installation and Setup](#installation-and-setup)
- [Project Structure](#project-structure)
- [Menu Features](#menu-features)
- [Workflow](#workflow)

---

## Requirements

* **Left 4 Dead 2** with the **Left 4 Dead 2 Authoring Tools** installed via Steam (required for the `vpk.exe` and `studiomdl.exe` utilities).
* **Windows** OS (relies on Windows-specific executable paths).

---

## Installation and Setup

1. Download the script and place it in a folder of your choice.
2. Run the script for the first time
3. Upon its first execution, the program will not find a configuration file; it will automatically create a **`config.json`** template in the same directory as the script and then exit.
4. Open `config.json` and specify your actual paths:

```json
{
"modsPath": "C:/Users/Username/Documents/L4D2_Mods",
"L4D2Path": "C:/Program Files (x86)/Steam/steamapps/common/Left 4 Dead 2",
"Author": "YourUsername",
"YourStudioMDL": "studiomdl.exe"
}
```

| Parameter | Description |
| :--- | :--- |
| **`modsPath`** | The working directory where all your projects will be created and stored. |
| **`L4D2Path`** | The root folder where the game *Left 4 Dead 2* is installed. |
| **`Author`** | Your nickname. This is automatically inserted into the `addonauthor` field when generating `addoninfo.txt`. |
| **`YourStudioMDL`** | The name of the compiler executable file located in the game's `bin` folder. The default is `studiomdl.exe`, but custom compilers (e.g., `nekomdl.exe`) are also supported. | ---

5. On another run, script will check for updates. Latest update: 1.2.0
## Project Structure

When creating a new mod (for example, the character `Miku` replacing `Zoey`), the script automatically sets up the following hierarchy within `modsPath`:

```text
Miku_Zoey/
├── Decompiled/                 # Folder for your source files (.smd, .dmx, .qc, .qci)
│   ├── Viewmodel/              # Source files for first-person arms
│   └── Worldmodel/             # Source files for the third-person character model
├── HUD/                        # Source files for UI icons
└── MikuZoey/                   # Target folder for VPK compilation
    ├── addoninfo.txt           # Pre-filled add-on description file
    ├── materials/
    │   └── survivors/               # Character .vmt and .vtf textures
    │   └── vgui/               # Place finished VTF/VMT icons here
    └── models/
        ├── survivors/                  # Compiled world model goes here
        └── weapons/
            └── arms/                       # Compiled arm model goes here
```

> **💡 `Everyone` Mode & Display Names:** Spaces in character names (e.g., `Luna Snow`) are preserved for `addoninfo.txt` titles while stripped for folder and script paths (`LunaSnow`). If you specify `Everyone` as the character to be replaced, the script automatically generates 8 survivor subfolders (e.g., `LunaSnowNick`, `LunaSnowRochelle`, etc.) plus a dedicated **`{CharName}Materials`** folder (each with its own `addoninfo.txt`) so shared textures can be packed into a separate `.vpk`.

---

## Menu Features

### Main Menu
* **`1` — View Cheat Sheet:** Displays a table mapping survivor names to their internal codenames used in the Source engine (e.g., `Nick` = `Gambler`, `Zoey` = `Teenangst`, etc.).
* **`2` — Create Folders:** An interactive tool for setting up the folder structure and `addoninfo.txt` file for a new mod.
* **`3` — Change Character Names:** Allows you to quickly switch to a different project name within the script's memory.
* **`4` — Mod Management Menu:** Access tools for generating `.qc` files, compiling, and packaging your mod.

### Mod Management Menu
* **`1` — Compile to VPK:** Runs `vpk.exe` for the current project and **automatically moves** the resulting `.vpk` file to the `left4dead2/addons` directory, overwriting any existing file. For "Everyone" projects, it processes all 8 add-ons in a loop.
* **`2` — Modify .qc for "Everyone" Type Mods:**
  * Locates the master `.qc` file in the `Decompiled` folder and identifies its type (`Viewmodel` or `Worldmodel`) based on the folder name. 
  * Prompts for the name of the "donor" survivor (the character whose skeleton/animations are used in the master file). 
  * Generates **8 complete `.qc` files**—one for each character—by automatically updating paths in `$modelname`, mesh names in `$model`, `v_arms_` prefixes, and references to animation files (e.g., `$include "ModName.qci"` or `"Name.qci"`).
* **`3` — Compile all models in the folder:** Recursively compiles `.qc` files via `YourStudioMDL` and **automatically moves** output files (`.mdl`, `.vvd`, `.vtx`, `.phy`) from `left4dead2/models` directly into the project's survivor or arm/weapon folders.
* **`4` — Generate VMT example:** Automatically creates `.vmt` materials via `Patch` (including shared base files) with presets for **Standard** (Skin, Cloth, Metal) and **Anime** ($HalfLambert) styles.
* **`5` — Generate QC template:** Automatically creates a `.qc` file with presets for NekoMDL or StudioMDL compiler, Worldmodel and Viewmodel types. Worldmodel uses bone presets for each character in NekoMDL compiler preset, and an `$include` for `$DeclareSequence` lines.
* **`6` — Select mod:** Scans the `modsPath` and allows you to choose any existing project formatted as `Character_Survivor`.

---

## Workflow

A step-by-step process for creating a pack for all 8 survivors using this utility:

1. **Initialization:** Run the script, select option **`2` (Create folders)**, enter the name of the character being ported, and type `Everyone`.
2. **Creating a QC template file:** Go to **`4` (Mod workspace menu)**, then select **`5` (Generate .QC template)**. Choose the compiler you use, what the model you're compiling and the animation set source (donor) for `$DeclareSequence` and `$IncludeModel` lines.
3. **Preparing source files:** Place the decompiled files (`.smd`/`.dmx`, `.qci`, and one configured master `.qc` file) into the `Decompiled/Worldmodel` and `Decompiled/Viewmodel` directories. 
4. **QC Replication:** Go to **`4` (Mod workspace menu)**, then select **`2` (Modify .qc)**. Choose the master file and specify the animation source (donor).
5. **Compiling models:** Choose **`3` (Compile all models in the folder)** to build models and have the script auto-sort them into project sub-folders.
6. **Textures and HUD:** Add compiled `.vtf` textures and HUD icons (or utilize the **VMT Generator**), placing shared character textures into the `{CharName}Materials` folder for `Everyone` packs.
7. **Packaging into VPK:** Select **`1` (Compile to VPK)** to pack all survivor mods and the shared `{CharName}Materials` add-on directly into your game's `addons` directory.

*Uses datamodel.py from Blender Source Tools (GPL-3.0)*
