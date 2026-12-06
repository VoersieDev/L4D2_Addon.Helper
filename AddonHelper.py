# Version: 1.1.0

import os
import shutil
import subprocess
import time
import json
from pathlib import Path
import sys
import urllib.request

"""
L4D2 Addon.Helper

© VoersieDEV
"""

VERSION = "1.1.0"
username = os.getenv("USERNAME")    # DO NOT TOUCH THIS

SURVIVORS_DATA = {
    "Nick": {"world": "gambler", "view": "gambler_new"},
    "Rochelle": {"world": "producer", "view": "producer_new"},
    "Coach": {"world": "coach", "view": "coach_new"},
    "Ellis": {"world": "mechanic", "view": "mechanic_new"},
    "Bill": {"world": "namvet", "view": "bill"},
    "Zoey": {"world": "teenangst", "view": "zoey"},
    "Louis": {"world": "manager", "view": "louis"},
    "Francis": {"world": "biker", "view": "francis"}
}
VPK_PATH = ""
L4D2ADDONS_PATH = ""
L4D2_PATH = ""
MODS_PATH = ""
AUTHOR = ""
COMPILER = ""
STUDIOMDL_PATH = ""
CONFIG = {}
BASE_DIR = Path(sys.executable).resolve().parent if getattr(sys, 'frozen', False) else Path(__file__).resolve().parent

charName = None # DO NOT TOUCH THIS
charNameDisplay = None # THIS EITHER
replaceName = None # NOT EVEN THIS
folderName = None # AND THIS ALSO IS FORBIDDEN TO BE TOUCHED

# Helper functions under the hood

def checkUpdates():
    url = f"https://api.github.com/repos/VoersieDEV/L4D2_Addon.Helper/releases/latest"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "L4D2-Addon-Helper"})
        with urllib.request.urlopen(req, timeout=3) as response:
            data = json.loads(response.read().decode("utf-8"))
            latestVersion = data.get("tag_name", "").lstrip("v")
            if latestVersion and latestVersion != VERSION:
                print(f"[UPDATE] New version available: v{latestVersion} (Current: v{VERSION})")
                print(f"[UPDATE] Download: {data.get('html_url')}\n")
            else: 
                print(f"[UPDATE] You are up-to-date! (Current version: v{VERSION})")
    except Exception:
        pass

def clearConsole():
    os.system("cls" if os.name == "nt" else "clear")

def backToMenu():
    input("\nPress Enter to continue")
    clearConsole()
    print("\nReturning to menu...")
    time.sleep(1)
    clearConsole()

def backToModMenu():
    input("\nPress Enter to continue")
    clearConsole()
    print("\nReturning to mod menu...")
    time.sleep(1)
    clearConsole()
    
clearConsole()

# Config loading

def loadConfig(configFile="config.json"):
    global CONFIG, MODS_PATH, VPK_PATH, L4D2ADDONS_PATH, AUTHOR, COMPILER, STUDIOMDL_PATH, L4D2_PATH
    # Could probably do without globals, but whatever. Will keep it as long as it works)

    fullPath = Path(configFile) if Path(configFile).is_absolute() else BASE_DIR / configFile # Could probably shorten this, but whatever
    print(f"[INFO] Loading configuration from {fullPath}...")

    try:
        CONFIG = json.loads(fullPath.read_text(encoding="utf-8"))
        MODS_PATH = Path(CONFIG["modsPath"])
        L4D2_PATH = Path(CONFIG["L4D2Path"])
        VPK_PATH = L4D2_PATH / "bin" / "vpk.exe"
        L4D2ADDONS_PATH = L4D2_PATH / "left4dead2" / "addons"
        AUTHOR = CONFIG["Author"]
        COMPILER = CONFIG["YourStudioMDL"]
        STUDIOMDL_PATH = L4D2_PATH / "bin" / COMPILER

        print("[SUCCESS] Configuration loaded successfully.")
        return True

    except FileNotFoundError:
        print(f"[WARNING] Configuration file not found: {fullPath}. After creating the file, the script must be RESTARTED")
        defaultConfig = {
            "modsPath": f"C:/Users/{username}/Documents/L4D2_Mods",
            "L4D2Path": "C:/Program Files (x86)/Steam/steamapps/common/Left 4 Dead 2",
            "Author": "default",
            "YourStudioMDL": "studiomdl.exe"
        }
        fullPath.write_text(json.dumps(defaultConfig, indent=4, ensure_ascii=False), encoding="utf-8")
        # I DIDN'T MAKE YOURSTUDIOMDL FOR NOTHING!!!! I PERSONALLY USE nekomdl.exe, THAT'S WHY I ADDED THIS UNIQUE SOLUTION
        return False

    except json.JSONDecodeError as e:
        print(f"[ERROR] JSON syntax error in configuration file: {e}")
        return False

    except Exception as e:
        print(f"[ERROR] Unexpected error while loading configuration: {e}")
        return False

# Menu

def main():
    global folderName

    if not loadConfig():
        print("[ERROR] Configuration file was not loaded. Read the error above.")
        sys.exit()
    if not MODS_PATH.exists():
        print("[ERROR] Mods folder is not found. Creating again...")
        MODS_PATH.mkdir(parents=True, exist_ok=True)
    if not L4D2ADDONS_PATH.exists():
        print("[ERROR] Did you even install Left 4 Dead 2? If yes, then check if you set up config.json correctly")
        sys.exit()
    if not VPK_PATH.exists():
        print("[ERROR] vpk.exe is not found. Check if you installed Left 4 Dead 2 Authoring Tools and if you set up config.json correctly")
        sys.exit()
    if not STUDIOMDL_PATH.exists():
        print(f"[ERROR] {COMPILER} is not found at {STUDIOMDL_PATH}. Check if you set up config.json correctly.")
        sys.exit()

    checkUpdates()

    while True:

        print("""
              __ _     _                          
         /(_//  )_)   /_| _/_/     )__/_ /  _ _ 
        (__//(_//____(  |(/(/()/)./  /(-(/)(-/  
                                        /       """)

        print("""
        Select an option:
        1 - View look-up
        2 - Create folders
        3 - Change character names
        4 - Mod workspace menu
        0 - Exit
        """)

        if not folderName:
            pass
        else:
            print(f"        Current project: {folderName}")

        menuChoice = input()

        if menuChoice == "1":
            clearConsole()
            lookUp()
        elif menuChoice == "2":
            clearConsole()
            createFolders()
        elif menuChoice == "3":
            clearConsole()
            changeNames()
        elif menuChoice == "4":
            clearConsole()
            modMenu()
        elif menuChoice == "0":
            clearConsole()
            print("Bye-bye!")
            time.sleep(1)
            clearConsole()
            break
        else:
            clearConsole()
            print("\nYou messed something up. Try again.")

# Look-up

def lookUp():
    print(f"""
    Survivor names look-up sheet:

    L4D2:

    Nick = Nick/Gambler
    Rochelle = Rochelle/Producer
    Coach = Coach
    Ellis = Ellis/Mechanic

    L4D1:

    Bill = Bill/Namvet
    Zoey = Zoey/Teenangst
    Louis = Louis/Manager
    Francis = Francis/Biker
    
    To create a mod replacing everyone, type "Everyone"
    """)

    backToMenu()

# Folder creation

def generateAddonInfo(targetDir, charName, targetSurvivor): 
    addonInfoPath = Path(targetDir) / "addoninfo.txt"
    desc = f"Shared materials for {charName}. Created by {AUTHOR}" if targetSurvivor == "Shared Materials" else f"{charName} replaces {targetSurvivor.replace('as ', '')}. Created by {AUTHOR}"

    content = f'''"AddonInfo"
{{
    addonSteamAppID         550
    addontitle "{charName} {targetSurvivor}" 
    addonversion 1.0
    addontagline "survivors"
    addonauthorSteamID ""
    addonDescription "{desc}"
    addonauthor "{AUTHOR}"
    addonContent_Script 0
    addonContent_Music 0
    addonContent_Sound 0
    addonContent_prop 0 
    addonContent_Prefab 0 

    addonContent_BackgroundMovie 0 
    addonContent_Survivor 1 
    addonContent_BossInfected 0
    addonContent_CommonInfected 0 
    addonContent_WeaponModel 0
    addonContent_weapon  0
    addonContent_Skin 0 
    addonContent_Spray 0 
    addonContent_Map 0
}}'''

    addonInfoPath.write_text(content, encoding="utf-8")

def ensureNames():
    global charName, replaceName, charNameDisplay
    if not charName or not replaceName:
        charNameDisplay = input("\nEnter the character name you're porting: ").strip()
        charName = charNameDisplay.replace(" ", "")
        replaceName = input("Enter the character name you're replacing: ").replace(" ", "")

        if charNameDisplay != charName:
            print(f"\n[INFO] Character name you're porting has two different looks: {charNameDisplay} (Display Name) and {charName} (For scripts)")
    else:
        print("Continuing...\n")

def createFolders():
    global folderName, charNameDisplay
    
    ensureNames()

    modRoot = f"{charName}_{replaceName}"

    pathDecompiledViewmodel = MODS_PATH / modRoot / "Decompiled" / "Viewmodel"
    pathDecompiledViewmodel.mkdir(parents=True, exist_ok=True)
    print(f"[SUCCESS] Created folder {pathDecompiledViewmodel}")

    pathDecompiledWorldmodel = MODS_PATH / modRoot / "Decompiled" / "Worldmodel"
    pathDecompiledWorldmodel.mkdir(parents=True, exist_ok=True)
    print(f"[SUCCESS] Created folder {pathDecompiledWorldmodel}")

    pathRawHUD = MODS_PATH / modRoot / "HUD"
    pathRawHUD.mkdir(parents=True, exist_ok=True)
    print(f"[SUCCESS] Created folder {pathRawHUD}")

    if replaceName.lower() == "everyone":
        survivors = ["Nick", "Rochelle", "Coach", "Ellis", "Bill", "Zoey", "Louis", "Francis"]

        print(f"\n[MULTI-CREATION MODE] Deploying structure for 8 survivors...")

        for survivor in survivors:
            innerName = f"{charName}{survivor}"
            pathCompileTarget = MODS_PATH / modRoot / innerName

            pathVGUI = pathCompileTarget / "materials" / "vgui"
            pathVGUI.mkdir(parents=True, exist_ok=True)
            pathMain = pathCompileTarget / "models" / "survivors"
            pathMain.mkdir(parents=True, exist_ok=True)
            pathArms = pathCompileTarget / "models" / "weapons" / "arms"
            pathArms.mkdir(parents=True, exist_ok=True)

            generateAddonInfo(pathCompileTarget, charNameDisplay, f"as {survivor}")

        print(f"\n[SUCCESS] Folders created for all 8 survivors in: {modRoot}")

        pathMaterials = MODS_PATH / modRoot / f"{charName}Materials"
        (pathMaterials / "materials" / "survivors" / charName).mkdir(parents=True, exist_ok=True)
        generateAddonInfo(pathMaterials, charNameDisplay, "Shared Materials")
        print(f"[SUCCESS] Created folder {pathMaterials} (with addoninfo.txt).")

        print("[SUCCESS] Structure is completely ready (including addoninfo.txt).")

    else:
        innerName = f"{charName}{replaceName}"
        pathCompileTarget = MODS_PATH / modRoot / innerName

        pathVGUI = pathCompileTarget / "materials" / "vgui"
        pathVGUI.mkdir(parents=True, exist_ok=True)
        print(f"[SUCCESS] Created folder {pathVGUI}")
        pathMain = pathCompileTarget / "models" / "survivors"
        pathMain.mkdir(parents=True, exist_ok=True)
        print(f"[SUCCESS] Created folder {pathMain}")
        pathArms = pathCompileTarget / "models" / "weapons" / "arms"
        pathArms.mkdir(parents=True, exist_ok=True)
        print(f"[SUCCESS] Created folder {pathArms}")
        pathMaterials = pathCompileTarget / "materials" / charName
        pathMaterials.mkdir(parents=True, exist_ok=True)
        print(f"[SUCCESS] Created folder {pathMaterials}")

        print(f"\n[SUCCESS] Folder structure created in: {modRoot}")

        generateAddonInfo(pathCompileTarget, charNameDisplay, f"as {replaceName}")

        print("[SUCCESS] Structure is completely ready (including addoninfo.txt).")

    folderName = modRoot

    backToMenu()

# Compile

def compileVPK():
    global folderName
    charNameRaw, replaceNameRaw = folderName.split('_', 1)
    charNameClean = charNameRaw.replace(" ", "")
    replaceNameClean = replaceNameRaw.replace(" ", "")
    
    if replaceNameRaw.replace(" ", "").lower() == "everyone":
        clearConsole()
        print(f"\n[MULTI-BUILD MODE] Detected mass mod for character: {charNameClean}")

        survivors = ["Nick", "Rochelle", "Coach", "Ellis", "Bill", "Zoey", "Louis", "Francis", "Materials"]
        targetsToCompile = []

        for survivor in survivors:
            generatedInnerName = f"{charNameClean}{survivor}"  # Results in "KoledaNick", etc.
            survivorPath = MODS_PATH / folderName / generatedInnerName
            if survivorPath.is_dir():
                targetsToCompile.append(generatedInnerName)

        if not targetsToCompile:
            print(f"[ERROR] No folders like {charNameClean}Nick, {charNameClean}Louis, etc. found inside.")
            return

        print(f"[INFO] Found folders to pack ({len(targetsToCompile)}): {', '.join(targetsToCompile)}")

        compiledCount = 0
        for innerName in targetsToCompile:
            targetProjectPath = MODS_PATH / folderName / innerName
            print(f"\n[INFO] Running vpk.exe for folder: {innerName}...")

            try:
                subprocess.run([VPK_PATH, targetProjectPath], check=True)

                expectedVPKName = f"{innerName}.vpk"
                createdVPKPath = MODS_PATH / folderName / expectedVPKName
                finalVPKPath = L4D2ADDONS_PATH / expectedVPKName

                if createdVPKPath.exists():
                    if finalVPKPath.exists():
                        finalVPKPath.unlink()
                    shutil.move(createdVPKPath, finalVPKPath)
                    print(f"[SUCCESS] {innerName}.vpk successfully built and moved!")
                    compiledCount += 1
                else:
                    print(f"[ERROR] Created VPK not found for {innerName}")
            except subprocess.CalledProcessError as e:
                print(f"[ERROR] Unable to compile {innerName}. Build failed using vpk.exe: {e}")
            except FileNotFoundError:
                print(f"[ERROR] Unable to compile {innerName}. vpk.exe not found at path: {VPK_PATH}")

        print(f"\n[SUMMARY] Successfully compiled mods: {compiledCount} out of {len(targetsToCompile)}")

    else:
        clearConsole()

        innerName = f"{charNameClean}{replaceNameClean}"

        selectedMod = MODS_PATH / folderName / innerName

        if not selectedMod.exists():
            print(f"[ERROR] Folder for compilation {selectedMod} not found!")
            return

        print(f"\nRunning vpk.exe for folder: {selectedMod}...")
        try:
            subprocess.run([VPK_PATH, selectedMod], check=True)

            expectedVPKName = f"{innerName}.vpk"
            createdVPKPath = MODS_PATH / folderName / expectedVPKName
            finalVPKPath = L4D2ADDONS_PATH / expectedVPKName


            if createdVPKPath.exists():
                if finalVPKPath.exists():
                    finalVPKPath.unlink()
                shutil.move(createdVPKPath, finalVPKPath)
                print(f"[SUCCESS] Compilation finished! File moved to: {finalVPKPath}")
            else:
                print("[ERROR] Script could not find the created VPK file.")
        except FileNotFoundError:
            print(f"\n[ERROR] vpk.exe not found at path: {VPK_PATH}")
            return
        except subprocess.CalledProcessError:
            print("\n[ERROR] Error while building with vpk.exe.")
            return

    answer = input("\nOpen the folder with ready VPKs? (Y/n): ").lower()
    if answer in ["y", ""]:
        os.startfile(L4D2ADDONS_PATH)

    backToModMenu()

def compileModels():
    global folderName

    targetDecomFolder = MODS_PATH / folderName / "Decompiled"
    gameDir = L4D2_PATH / "left4dead2"
    
    for file in targetDecomFolder.rglob("*.qc"):
        try:
            subprocess.run([STUDIOMDL_PATH, "-game", gameDir, "-nop4", str(file)], check=True)
        except subprocess.CalledProcessError as e:
            print(f"\n[ERROR] Unable to compile {file}. Error during compile via {COMPILER}: {e}")
            backToModMenu()
            return
        except FileNotFoundError:
            print(f"\n[ERROR] Unable to compile {file}. {COMPILER} can't be found at: {STUDIOMDL_PATH}")
            backToModMenu()
            return
    
    activeMapping = {}
    for survivor, codes in SURVIVORS_DATA.items():
        activeMapping[f"survivor_{codes['world']}"] = survivor
        activeMapping[f"v_arms_{codes['view']}"] = survivor

    charNameClean = folderName.split('_', 1)[0].replace(" ", "")
    modelsDir = gameDir / "models"
    validExts = (".mdl", ".vvd", ".vtx", ".phy")
 
    try:
        for compiledFile in modelsDir.rglob("*"):
            if compiledFile.is_file() and compiledFile.suffix.lower() in validExts:
                match = next(((code, surv) for code, surv in activeMapping.items() if code in compiledFile.name.lower()), None)
                if match:
                    codeName, survivor = match
                    subFolder = Path("weapons/arms") if codeName.startswith("v_arms_") else Path("survivors")
                    targetDir = MODS_PATH / folderName / f"{charNameClean}{survivor}" / "models" / subFolder
                    targetDir.mkdir(parents=True, exist_ok=True)
                    
                    shutil.move(compiledFile, targetDir / compiledFile.name)
                    print(f"[MOVED] {compiledFile.name} -> {charNameClean}{survivor}/models/{subFolder}")

    except FileNotFoundError:
        print(f"\n[ERROR] file {modelsDir} was not found.")
        
    backToModMenu()

# Автогены файлов

def autoEditQC():
    global folderName
    
    selectedModFolder = MODS_PATH / folderName
    decompiledPath = selectedModFolder / "Decompiled"

    if not decompiledPath.exists():
        print(f"[ERROR] Folder Decompiled is not found in {folderName}!")
        backToModMenu()
        return

    qcFiles = list(decompiledPath.rglob("*.qc"))

    if not qcFiles:
        print("[ERROR] No .qc files were found in Decompiled folder!")
        return

    print("\n.qc files available for adaptation:")
    for idx, qcPath in enumerate(qcFiles, 1):
        relPath = Path(qcPath).relative_to(decompiledPath)
        print(f"{idx} - {relPath}")

    try:
        qcChoice = int(input("\nSelect a source master-.qc: ")) - 1
        if qcChoice < 0 or qcChoice >= len(qcFiles):
            return
    except ValueError:
        return

    sourceQcPath = Path(qcFiles[qcChoice])
    qcDir = sourceQcPath.parent
    isViewmodel = "viewmodel" in str(qcDir).lower()

    modeKey = "view" if isViewmodel else "world"
    activeMapping = {survivor: codes[modeKey] for survivor, codes in SURVIVORS_DATA.items()}

    print("\nWhose BASE set of animations are used in this master-.qc file as donor?")
    survivorList = list(activeMapping.keys())
    for idx, s in enumerate(survivorList, 1):
        print(f"{idx} - {s}")

    try:
        donorIdx = int(input("Select a survivor-donor: ")) - 1
        if donorIdx < 0: raise IndexError
        donorName = survivorList[donorIdx]
        donorCodeName = activeMapping[donorName]
    except (ValueError, IndexError):
        print("[ERROR] Invalid donor selection.")
        return

    with open(sourceQcPath, "r", encoding="utf-8", errors="ignore") as f:
        qcLines = f.readlines()

    print(f"\n[INFO] Generating files for {'Viewmodel (Arms)' if isViewmodel else 'Worldmodel (Third-person)'}...")

    for survivor, targetCodeName in activeMapping.items():
        newLines = []

        for line in qcLines:

            # --- РЕЖИМ 1: ОБРАБОТКА VIEWMODEL (РУКИ) ---
            if isViewmodel:
                if f"v_arms_{donorCodeName}" in line:
                    line = line.replace(f"v_arms_{donorCodeName}", f"v_arms_{targetCodeName}")

                elif f"v_arms_{donorName.lower()}" in line.lower():
                    idx = line.lower().find(f"v_arms_{donorName.lower()}")
                    oldPart = line[idx: idx + len(f"v_arms_{donorName}")]
                    line = line.replace(oldPart, f"v_arms_{targetCodeName}")

            # --- РЕЖИМ 2: ОБРАБОТКА WORLDMODEL (ТЕЛА) ---
            else:
                # Меняем путь компиляции ($ModelName)
                if line.strip().lower().startswith("$modelname"):
                    if donorCodeName in line:
                        line = line.replace(donorCodeName, targetCodeName)
                    elif f"survivor_{donorCodeName}" in line:
                        line = line.replace(f"survivor_{donorCodeName}", f"survivor_{targetCodeName}")

            # --- ОБЩИЙ БЛОК: ИНКЛУДЫ АНИМАЦИЙ (ДЛЯ ВСЕХ) ---
            if line.strip().lower().startswith("$include"):
                if f"{donorName} Mod.qci" in line:
                    line = line.replace(f"{donorName} Mod.qci", f"{survivor} Mod.qci")
                elif f"{donorName}.qci" in line:
                    line = line.replace(f"{donorName}.qci", f"{survivor}.qci")

            newLines.append(line)

        # Формируем имя нового файла (например, survivor_koleda_gambler.qc)
        # Для рук будет имя вроде v_arm_koleda_gambler_new.qc (в зависимости от твоего оригинального имени файла)
        baseNameLower = sourceQcPath.stem.lower()

        if donorCodeName in baseNameLower:
            newQcName = baseNameLower.replace(donorCodeName, targetCodeName) + ".qc"
        else:
            newQcName = f"{baseNameLower}_{targetCodeName}.qc"

        newQcPath = qcDir / (newQcName)

        with open(newQcPath, "w", encoding="utf-8") as f:
            f.writelines(newLines)

        print(f"[SUCCESS] QC files is generated for {survivor} -> {newQcName}")

    print("\n[SUMMARY] All 8 .qc files were placed near original.")

    backToModMenu()

def autoGenVMT():
    global folderName

    charNameRaw, replaceNameRaw = folderName.split('_', 1)
    charName = charNameRaw.replace(" ", "")
    replaceName = replaceNameRaw.replace(" ", "")

    print('''
        Material style:
        1 - Standard (PBR-like: Cloth, Metal, Detailed Skin)
        2 - Anime (Flat/Soft shading: Face, Anime Skin)
        3 - Info
        0 - Cancel
    ''')

    modRoot = f"{charName}_{replaceName}"
    styleChoice = input("Select material style: ")

    if styleChoice == "1":
        materialType = "std"
    elif styleChoice == "2":
        materialType = "anime"
    elif styleChoice == "3":
        clearConsole()
        print("Tip: For models like Girls' Frontline 2 (with normal maps and RMO masks),\nuse Standard style for clothes/body and Anime style for the face.\n\nAlso, I didn't attach EyeRefract shader template, becauseb you should\npick parameters for it on your own to make it work properly.")
        backToModMenu()
        return
    elif styleChoice == "0":
        clearConsole()
        return
    else:
        clearConsole()
        print("\nInvalid choice. Try again.")
        return

    clearConsole()
    print('''
        Material type:
        1 - Skin / Face
        2 - Cloth
        3 - Metal
        0 - Cancel
    ''')

    subtypeChoice = input("Select material type: ")
    subtypes = {"1": "skin", "2": "cloth", "3": "metal"}

    if subtypeChoice == "0":
        clearConsole()
        return
    elif subtypeChoice not in subtypes:
        clearConsole()
        print("\nInvalid choice. Try again.")
        return

    materialSubtype = subtypes[subtypeChoice]
    clearConsole()

    innerName = f"{charName}Materials" if replaceName.lower() == "everyone" else f"{charName}{replaceName}"
    targetFolder = MODS_PATH / modRoot / innerName / "materials" / "survivors" / charName
    targetFolder.mkdir(parents=True, exist_ok=True)

    materialPath = targetFolder / f"{materialSubtype}.vmt"
    texBase = f"survivors/{charName}/{materialSubtype}"

    if materialType == "anime":
        content = f'''Patch
{{
\tInclude "materials/models/survivors/survivors_it_shared.vmt"
\tInsert
\t{{
\t"$BaseTexture"\t\t\t\t\t\t"{texBase}_d"
\t"$BumpMap"\t\t\t\t\t\t\t"dev/flat_normal"
\t"$NoDecal"\t\t\t\t\t\t\t"1"

\t"$Phong"\t\t\t\t\t\t\t"1"
\t"$PhongBoost"\t\t\t\t\t\t"0"
\t"$PhongAlbedoTint"\t\t\t\t\t"1"
\t"$PhongFresnelRanges"\t\t\t\t"[.3 1 8]"
\t"$PhongExponent"\t\t\t\t\t"1"

\t"$HalfLambert"\t\t\t\t\t\t"1"
\t}}
}}'''
    else:
        envTint = "[.5 .5 .5]" if materialSubtype == "metal" else "[.2 .2 .2]"
        phongBoost = "5" if materialSubtype == "metal" else ("2.5" if materialSubtype == "cloth" else "1.5")

        content = f'''Patch
{{
\tInclude "materials/models/survivors/survivors_it_shared.vmt"
\tInsert
\t{{
\t"$BaseTexture"\t\t\t\t\t\t"{texBase}_d"
\t"$BumpMap"\t\t\t\t\t\t\t"{texBase}_n"
\t"$NoDecal"\t\t\t\t\t\t\t"1"

\t"$EnvMap"\t\t\t\t\t\t\t"env_cubemap"
\t"$EnvMapTint"\t\t\t\t\t\t"{envTint}"
\t"$NormalMapAlphaEnvMapMask"\t\t\t"1"

\t"$Phong"\t\t\t\t\t\t\t"1"
\t"$PhongBoost"\t\t\t\t\t\t"{phongBoost}"
\t"$PhongAlbedoTint"\t\t\t\t\t"1"
\t"$PhongTint"\t\t\t\t\t\t"[.85 .85 1]"
\t"$PhongFresnelRanges"\t\t\t\t"[.1 .65 30]"
\t"$PhongExponentTexture"\t\t\t\t"{texBase}_e"

\t"$RimLight"\t\t\t\t\t\t"1"
\t"$RimMask"\t\t\t\t\t\t\t"1"

\t"$HalfLambert"\t\t\t\t\t\t"1"
\t}}
}}'''

    materialPath.write_text(content, encoding="utf-8")
    print(f"[SUCCESS] {materialSubtype}.vmt saved to: {materialPath}")
    backToModMenu()

# Мини-скрипт. :3

def changeNames():
    global charName, replaceName, folderName, charNameDisplay

    charNameDisplay = input("\nEnter the character name you're porting: ")
    charName = charNameDisplay.replace(" ", "")
    replaceName = input("Enter the character name you're replacing: ").replace(" ", "")

    folderName = f"{charName}_{replaceName}"

    print(f"\n[SUCCESS] The mod name now is: {folderName}")
    if charNameDisplay != charName:
        print(f"\n[INFO] Character name you're porting has two different looks: {charNameDisplay}(Display Name) and {charName}(For scripts)")

    backToMenu()

# Меню связанные с модом

def modMenu():
    global folderName
    
    if not folderName:
        modSelector()

    while True:
        if not folderName:
            return
        
        print("""
        Mod Menu:
        1 - Pack to VPK
        2 - Modify .qc for "Everyone" type of mods
        3 - Compile all models in the folder
        4 - Generate .VMT example for a mod
        5 - Mod Select
        0 - Back to Main Menu
            """)

        print(f"Current project: {folderName}")

        menuChoice = input()

        if menuChoice == "1":
            clearConsole()
            compileVPK()
        elif menuChoice == "2":
            clearConsole()
            autoEditQC()
        elif menuChoice == "3":
            clearConsole()
            compileModels()
        elif menuChoice == "4":
            clearConsole()
            autoGenVMT()
        elif menuChoice == "5":
            clearConsole()
            modSelector()
        elif menuChoice == "0":
            clearConsole()
            print("Returning...")
            time.sleep(1)
            clearConsole()
            return
        else:
            clearConsole()
            print("\nYou've messed up something. Try again.")

def modSelector():
    global folderName
    global charName
    global replaceName

    if not MODS_PATH.exists():
        print("[ERROR] Source mods files folder can't be found.")
        return

    subDirs = [d.name for d in MODS_PATH.iterdir() if d.is_dir() and "_" in d.name]

    if not subDirs:
        print("\n[INFO] There's no mod in the folder yet.")
        backToMenu()
        return

    subDirs.sort()

    print("\nAvailable mods for work with:")
    for idx, folder in enumerate(subDirs, 1):
        charNameRaw, replaceNameRaw = folder.split('_', 1)

        charNameClean = charNameRaw.replace(" ", "")
        replaceNameClean = replaceNameRaw.replace(" ", "")

        if replaceNameClean.lower() == "everyone":
            print(f"{idx} - {charNameClean} replaces everyone")
        else:
            print(f"{idx} - {charNameClean} replaces {replaceNameClean}")

    rawChoice = input("\nSelect the mod number (Default - 1): ").strip()

    if rawChoice == "":
        choice = 0
    else:
        try:
            choice = int(rawChoice) - 1
            if choice < 0 or choice >= len(subDirs):
                print("[ERROR] Invalid number.")
                backToMenu()
                return
        except ValueError:
            print("[ERROR] You've entered NOT the number.")
            backToMenu()
            return

    folderName = subDirs[choice]
    charNameRaw, replaceNameRaw = folderName.split('_', 1)
    charName = charNameRaw.replace(" ", "")
    replaceName = replaceNameRaw.replace(" ", "")
    
    backToModMenu()

if __name__ == "__main__":
    main()