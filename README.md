# L4D2 Addon.Helper

**[Version] 1.0.0**

**[Python] 3.6+**

**[Game] LEFT 4 DEAD 2**

**[Platform] WINDOWS**

**L4D2 Addon.Helper** is a Python-based console utility designed to automate the routine steps involved in porting survivor models into **Left 4 Dead 2**.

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

* **Python 3.x** (uses only standard libraries; no `pip` dependencies required).
* **Left 4 Dead 2** with the **Left 4 Dead 2 Authoring Tools** installed via Steam (required for the `vpk.exe` and `studiomdl.exe` utilities).
* **Windows** OS (relies on `os.startfile` and Windows-specific executable paths).

---

## Installation and Setup

1. Download the script and place it in a folder of your choice. 2. Run the script for the first time:
```bash
python AddonHelper.py
```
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

## Project Structure

When creating a new mod (for example, the character `Koleda` replacing `Zoey`), the script automatically sets up the following hierarchy within `modsPath`:

```text
Koleda_Zoey/
├── Decompiled/                 # Folder for your source files (.smd, .dmx, .qc, .qci)
│   ├── Viewmodel/              # Source files for first-person arms
│   └── Worldmodel/             # Source files for the third-person character model
├── HUD/                        # Source files for UI icons
├── KoledaZoey/                 # Target folder for VPK compilation
├── addoninfo.txt           # Pre-filled add-on description file
├── materials/
│   └── vgui/               # Place finished VTF/VMT icons here
└── models/
├── survivors/          # Compiled world model goes here
└── weapons/
└── arms/           # Compiled arm model goes here
```

> **💡 `Everyone` Mode:** If you specify `Everyone` as the character to be replaced, the script will automatically generate 8 separate subfolders (e.g., `KoledaNick`, `KoledaRochelle`, `KoledaCoach`, etc.), each with its own `addoninfo.txt` file, covering all survivors from both L4D1 and L4D2.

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
* Generates **8 complete `.qc` files**—one for each character—by automatically updating paths in `$modelname`, mesh names in `$model`, `v_arms_` prefixes, and references to animation files (e.g., `$include "ModName.qci"` or `"Name.qci"`). * **`3` — Compile all models in the folder:** Recursively finds all `.qc` files within the `Decompiled` folder and compiles them one by one using the `studiomdl` tool (as specified in the config) with the `-nop4` flag (files are compiled directly into the game's `left4dead2/models` directory).
* **`4` — Select mod:** Scans the `modsPath` and allows you to choose any existing project formatted as `Character_Survivor`.

---

## Workflow

A step-by-step process for creating a pack for all 8 survivors using this utility:

1. **Initialization:** Run the script, select option **`2` (Create folders)**, enter the name of the character being ported, and type `Everyone`.
2. **Preparing source files:** Place the decompiled files (`.smd`/`.dmx`, `.qci`, and one configured master `.qc` file) into the `Decompiled/Worldmodel` and `Decompiled/Viewmodel` directories. 
* *Note: Ensure that the `$modelname` path in the master `.qc` file points to the correct folder within your project.*
3. **QC Replication:** Go to **`4` (Mod management menu)**, then select **`2` (Modify .qc)**. Choose the master file and specify the animation source (donor). Delete the original master `.qc` file to prevent it from duplicating the newly generated file.
4. **Compiling models:** Select **`3` (Compile all models in the folder)**. The compiler will build the models (`.mdl`, `.vvd`, `.vtx`) into the game's `left4dead2/models` directory; once finished, move them into the corresponding `models` folders for each of your sub-projects. 5. **Textures and HUD:** Place the compiled textures (`.vtf`, `.vmt`) and icons into the `materials` folders within each of the 8 sub-projects.
6. **Packaging into VPK:** Press **`1` (Compile into VPK)**. The script will pack all 8 mods and automatically place them into your game's `addons` folder.
