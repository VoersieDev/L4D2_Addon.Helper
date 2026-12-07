# Version: 1.1.2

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

VERSION = "1.1.2"
username = os.getenv("USERNAME", "User")  # DO NOT TOUCH THIS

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
VPK_PATH = Path()
L4D2ADDONS_PATH = Path()
L4D2_PATH = Path()
MODS_PATH = Path()
AUTHOR = ""
COMPILER = ""
STUDIOMDL_PATH = Path()
BASE_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent

charName = None  # DO NOT TOUCH THIS
charNameDisplay = None  # THIS EITHER
replaceName = None  # NOT EVEN THIS
folderName = None  # AND THIS ALSO IS FORBIDDEN TO BE TOUCHED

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

def pauseAndClear(targetName="menu"):
    input("\nPress Enter to continue...")
    clearConsole()
    print(f"\nReturning to {targetName}...")
    time.sleep(0.7)
    clearConsole()

def getProjectInfo(targetFolderName=None):
    nameToParse = targetFolderName or folderName
    charRaw, replaceRaw = nameToParse.split("_", 1)
    charClean = charRaw.replace(" ", "")
    replaceClean = replaceRaw.replace(" ", "")
    isEveryone = replaceClean.lower() == "everyone"
    return charClean, replaceClean, isEveryone

# Config loading

def loadConfig(configFile="config.json"):
    global MODS_PATH, VPK_PATH, L4D2ADDONS_PATH, AUTHOR, COMPILER, STUDIOMDL_PATH, L4D2_PATH
    # Could probably do without globals, but whatever. Will keep it as long as it works)

    fullPath = Path(configFile) if Path(
        configFile).is_absolute() else BASE_DIR / configFile  # Could probably shorten this, but whatever
    print(f"[INFO] Loading configuration from {fullPath}...")

    defaultConfig = {
        "modsPath": f"C:/Users/{username}/Documents/L4D2_Mods",
        "L4D2Path": "C:/Program Files (x86)/Steam/steamapps/common/Left 4 Dead 2",
        "Author": "default",
        "YourStudioMDL": "studiomdl.exe"
    }
    # I DIDN'T MAKE YOURSTUDIOMDL FOR NOTHING!!!! I PERSONALLY USE nekomdl.exe, THAT'S WHY I ADDED THIS UNIQUE SOLUTION
    try:
        configData = json.loads(fullPath.read_text(encoding="utf-8"))
        for key in defaultConfig:
            if key not in configData:
                raise KeyError(f"Missing required key: '{key}'")

        MODS_PATH = Path(configData["modsPath"])
        L4D2_PATH = Path(configData["L4D2Path"])
        VPK_PATH = L4D2_PATH / "bin" / "vpk.exe"
        L4D2ADDONS_PATH = L4D2_PATH / "left4dead2" / "addons"
        AUTHOR = configData["Author"]
        COMPILER = configData["YourStudioMDL"]
        STUDIOMDL_PATH = L4D2_PATH / "bin" / COMPILER

        print("[SUCCESS] Configuration loaded successfully.")
        return True

    except FileNotFoundError:
        print(f"[WARNING] Configuration file not found: {fullPath}. Creating default config...")
        fullPath.write_text(json.dumps(defaultConfig, indent=4, ensure_ascii=False), encoding="utf-8")
        print("[INFO] Please configure config.json and RESTART the script.")
        return False

    except (json.JSONDecodeError, KeyError) as e:
        print(f"[ERROR] Configuration file error: {e}")
        return False

    except Exception as e:
        print(f"[ERROR] Unexpected error while loading configuration: {e}")
        return False

def validateEnvironment():
    if not loadConfig():
        print("[ERROR] Configuration file was not loaded. Read the error above.")
        sys.exit(1)

    if not MODS_PATH.exists():
        print("[INFO] Mods folder not found. Creating again...")
        MODS_PATH.mkdir(parents=True, exist_ok=True)

    checks = [
        (L4D2ADDONS_PATH, "Left 4 Dead 2 addons folder not found. Check 'L4D2Path' in config.json."),
        (VPK_PATH, "vpk.exe not found. Ensure L4D2 Authoring Tools are installed."),
        (STUDIOMDL_PATH, f"{COMPILER} not found at {STUDIOMDL_PATH}. Check 'YourStudioMDL' in config.json.")
    ]

    for pathObj, errMsg in checks:
        if not pathObj.exists():
            print(f"[ERROR] {errMsg}")
            sys.exit(1)

# Menu

def main():
    clearConsole()
    validateEnvironment()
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

        if folderName:
            print(f"        Current project: {folderName}\n")

        menuChoice = input("> ").strip()
        clearConsole()

        actions = {
            "1": lookUp,
            "2": createFolders,
            "3": changeNames,
            "4": modMenu
        }

        if menuChoice in actions:
            actions[menuChoice]()
        elif menuChoice == "0":
            clearConsole()
            print("Bye-bye!")
            time.sleep(0.7)
            clearConsole()
            break
        else:
            clearConsole()
            print("\n[WARNING] You messed something up. Try again.")

# Look-up

def lookUp():
    print("""
        Survivor names look-up sheet:
    
        L4D2:
    
        Nick = Gambler
        Rochelle = Producer
        Coach = Coach
        Ellis = Mechanic
    
        L4D1:
    
        Bill = Namvet
        Zoey = Teenangst
        Louis = Manager
        Francis = Biker
    
        To create a mod replacing everyone, type "Everyone"
    """)

    pauseAndClear("menu")

# Folder creation

def generateAddonInfo(targetDir, displayCharName, targetSurvivor):
    addonInfoPath = Path(targetDir) / "addoninfo.txt"
    desc = f"Shared materials for {charName}. Created by {AUTHOR}" if targetSurvivor == "Shared Materials" else f"{charName} replaces {targetSurvivor.replace('as ', '')}. Created by {AUTHOR}"

    content = f'''"AddonInfo"
{{
    addonSteamAppID         550
    addontitle "{displayCharName} {targetSurvivor}" 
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

def inputCharacterNames():
    global charName, replaceName, charNameDisplay, folderName
    while True:
        rawChar = input("\nEnter the character name you're porting: ").strip()
        rawReplace = input("Enter the character name you're replacing: ").strip()
        if rawChar and rawReplace:
            break
        print("[ERROR] Names cannot be empty. Try again.")

    charNameDisplay = rawChar
    charName = rawChar.replace(" ", "")
    replaceName = rawReplace.replace(" ", "")
    folderName = f"{charName}_{replaceName}"

    if charNameDisplay != charName:
        print(f"\n[INFO] Display Name: '{charNameDisplay}' | Script Name: '{charName}'")

def ensureNames():
    if not charName or not replaceName:
        inputCharacterNames()
    else:
        print(f"Using current names: {charNameDisplay} -> {replaceName}\n")

def createSurvivorBaseDirs(baseTargetDir):
    for subPath in ("materials/vgui", "models/survivors", "models/weapons/arms"):
        (baseTargetDir / subPath).mkdir(parents=True, exist_ok=True)

def createFolders():
    ensureNames()
    rootPath = MODS_PATH / folderName

    for baseSub in ("Decompiled/Viewmodel", "Decompiled/Worldmodel", "HUD"):
        createdPath = rootPath / baseSub
        createdPath.mkdir(parents=True, exist_ok=True)
        print(f"[SUCCESS] Created folder {createdPath}")

    if replaceName.lower() == "everyone":
        print("\n[MULTI-CREATION MODE] Deploying structure for 8 survivors...")

        for survivor in SURVIVORS_DATA:
            targetDir = rootPath / f"{charName}{survivor}"
            createSurvivorBaseDirs(targetDir)
            generateAddonInfo(targetDir, charNameDisplay, f"as {survivor}")

        pathMaterials = rootPath / f"{charName}Materials"
        (pathMaterials / "materials" / "survivors" / charName).mkdir(parents=True, exist_ok=True)
        generateAddonInfo(pathMaterials, charNameDisplay, "Shared Materials")
        print(f"[SUCCESS] Created shared materials folder: {pathMaterials}")
    else:
        targetDir = rootPath / f"{charName}{replaceName}"
        createSurvivorBaseDirs(targetDir)
        (targetDir / "materials" / "survivors" / charName).mkdir(parents=True, exist_ok=True)
        generateAddonInfo(targetDir, charNameDisplay, f"as {replaceName}")

    print(f"\n[SUCCESS] Structure is completely ready in: {folderName}")
    pauseAndClear("menu")

# Compile

def buildSingleVPK(targetFolder):
    targetProjectPath = MODS_PATH / folderName / targetFolder
    if not targetProjectPath.is_dir():
        print(f"[ERROR] Folder for compilation {targetProjectPath} not found!")
        return False

    print(f"\n[INFO] Running vpk.exe for folder: {targetFolder}...")
    try:
        subprocess.run([VPK_PATH, targetProjectPath], check=True)
        expectedVPKName = f"{targetFolder}.vpk"
        createdVPKPath = MODS_PATH / folderName / expectedVPKName
        finalVPKPath = L4D2ADDONS_PATH / expectedVPKName

        if createdVPKPath.exists():
            if finalVPKPath.exists():
                finalVPKPath.unlink()
            shutil.move(createdVPKPath, finalVPKPath)
            print(f"[SUCCESS] {expectedVPKName} successfully built and moved to {finalVPKPath}!")
            return True

        print(f"[ERROR] Created VPK not found for {targetFolder}")
        return False

    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Unable to compile {targetFolder}. Build failed using vpk.exe: {e}")
        return False
    except FileNotFoundError:
        print(f"[ERROR] Unable to compile {targetFolder}. vpk.exe not found at path: {VPK_PATH}")
        return False

def compileVPK():
    charClean, replaceClean, isEveryone = getProjectInfo()
    clearConsole()

    if isEveryone:
        print(f"\n[MULTI-BUILD MODE] Detected mass mod for character: {charClean}")
        suffixes = list(SURVIVORS_DATA.keys()) + ["Materials"]
        targetsToCompile = [
            f"{charClean}{suffix}"
            for suffix in suffixes
            if (MODS_PATH / folderName / f"{charClean}{suffix}").is_dir()
        ]
        if not targetsToCompile:
            print(f"[ERROR] No folders like {charClean}Nick, {charClean}Louis, etc. found inside.")
            pauseAndClear("mod menu")
            return

        print(f"[INFO] Found folders to pack ({len(targetsToCompile)}): {', '.join(targetsToCompile)}")

        compiledCount = sum(1 for target in targetsToCompile if buildSingleVPK(target))
        print(f"\n[SUMMARY] Successfully compiled mods: {compiledCount} out of {len(targetsToCompile)}")
    else:
        if not buildSingleVPK(f"{charClean}{replaceClean}"):
            pauseAndClear("mod menu")
            return

    answer = input("\nOpen the folder with ready VPKs? (Y/n): ").strip().lower()
    if answer in ["y", ""]:
        os.startfile(L4D2ADDONS_PATH)

    pauseAndClear("mod menu")

def compileModels():
    targetDecompiledFolder = MODS_PATH / folderName / "Decompiled"
    gameDir = L4D2_PATH / "left4dead2"
    qcFiles = list(targetDecompiledFolder.rglob("*.qc"))

    if not qcFiles:
        print(f"\n[ERROR] No .qc files found in {targetDecompiledFolder}")
        pauseAndClear("mod menu")
        return

    for qcFile in qcFiles:
        try:
            subprocess.run([STUDIOMDL_PATH, "-game", gameDir, "-nop4", str(qcFile)], check=True)
        except subprocess.CalledProcessError as e:
            print(f"\n[ERROR] Unable to compile {qcFile}. Error during compile via {COMPILER}: {e}")
            pauseAndClear("mod menu")
            return
        except FileNotFoundError:
            print(f"\n[ERROR] Unable to compile {qcFile}. {COMPILER} can't be found at: {STUDIOMDL_PATH}")
            pauseAndClear("mod menu")
            return

    activeMapping = {}
    for survivor, codes in SURVIVORS_DATA.items():
        activeMapping[f"survivor_{codes['world']}"] = survivor
        activeMapping[f"v_arms_{codes['view']}"] = survivor

    charClean, _, _ = getProjectInfo()
    modelsDir = gameDir / "models"
    validEXTs = (".mdl", ".vvd", ".vtx", ".phy")

    if not modelsDir.exists():
        print(f"\n[ERROR] Folder {modelsDir} was not found.")
        pauseAndClear("mod menu")
        return

    for compiledFile in modelsDir.rglob("*"):
        if compiledFile.is_file() and compiledFile.suffix.lower() in validEXTs:
            match = next(((code, survivor) for code, survivor in activeMapping.items() if code in compiledFile.name.lower()),
                         None)
            if match:
                codeName, survivor = match
                subFolder = Path("weapons/arms") if codeName.startswith("v_arms_") else Path("survivors")
                targetDir = MODS_PATH / folderName / f"{charClean}{survivor}" / "models" / subFolder
                targetDir.mkdir(parents=True, exist_ok=True)
                shutil.move(compiledFile, targetDir / compiledFile.name)
                print(f"[MOVED] {compiledFile.name} -> {charClean}{survivor}/models/{subFolder}")

    pauseAndClear("mod menu")

# Автогены файлов

def autoEditQC():
    decompiledPath = MODS_PATH / folderName / "Decompiled"

    if not decompiledPath.exists():
        print(f"[ERROR] Folder Decompiled is not found in {folderName}!")
        pauseAndClear("mod menu")
        return

    qcFiles = list(decompiledPath.rglob("*.qc"))

    if not qcFiles:
        print("[ERROR] No .qc files were found in Decompiled folder!")
        pauseAndClear("mod menu")
        return

    print("\n.qc files available for adaptation:")
    for idx, qcPath in enumerate(qcFiles, 1):
        relPath = Path(qcPath).relative_to(decompiledPath)
        print(f"{idx} - {relPath}")

    try:
        qcChoice = int(input("\nSelect a source master-.qc: ")) - 1
        if not (0 <= qcChoice < len(qcFiles)):
            return
    except ValueError:
        return

    sourceQcPath = qcFiles[qcChoice]
    qcDir = sourceQcPath.parent
    isViewmodel = "viewmodel" in str(qcDir).lower()
    modeKey = "view" if isViewmodel else "world"

    activeMapping = {survivor: codes[modeKey] for survivor, codes in SURVIVORS_DATA.items()}
    survivorList = list(activeMapping.keys())

    print("\nWhose BASE set of animations are used in this master-.qc file as donor?")
    for idx, s in enumerate(survivorList, 1):
        print(f"{idx} - {s}")

    try:
        donorIdx = int(input("Select a survivor-donor: ")) - 1
        if not (0 <= donorIdx < len(survivorList)):
            raise IndexError
        donorName = survivorList[donorIdx]
        donorCodeName = activeMapping[donorName]
    except (ValueError, IndexError):
        print("[ERROR] Invalid donor selection.")
        return

    qcLines = sourceQcPath.read_text(encoding="utf-8", errors="ignore").splitlines(keepends=True)
    print(f"\n[INFO] Generating files for {'Viewmodel (Arms)' if isViewmodel else 'Worldmodel (Third-person)'}...")

    for survivor, targetCodeName in activeMapping.items():
        if survivor == donorName:
            continue

        newLines = []
        for line in qcLines:
            strippedLower = line.strip().lower()
            if isViewmodel:
                if f"v_arms_{donorCodeName}" in line:
                    line = line.replace(f"v_arms_{donorCodeName}", f"v_arms_{targetCodeName}")
                elif f"v_arms_{donorName.lower()}" in line.lower():
                    idx = line.lower().find(f"v_arms_{donorName.lower()}")
                    oldPart = line[idx: idx + len(f"v_arms_{donorName}")]
                    line = line.replace(oldPart, f"v_arms_{targetCodeName}")
            else:
                if strippedLower.startswith("$modelname"):
                    if f"survivor_{donorCodeName}" in line:
                        line = line.replace(f"survivor_{donorCodeName}", f"survivor_{targetCodeName}")
                    elif donorCodeName in line:
                        line = line.replace(donorCodeName, targetCodeName)

            if strippedLower.startswith("$include"):
                if f"{donorName} Mod.qci" in line:
                    line = line.replace(f"{donorName} Mod.qci", f"{survivor} Mod.qci")
                elif f"{donorName}.qci" in line:
                    line = line.replace(f"{donorName}.qci", f"{survivor}.qci")
            newLines.append(line)

        baseNameLower = sourceQcPath.stem.lower()
        newQcName = (
            baseNameLower.replace(donorCodeName, targetCodeName) + ".qc"
            if donorCodeName in baseNameLower
            else f"{baseNameLower}_{targetCodeName}.qc"
        )
        (qcDir / newQcName).write_text("".join(newLines), encoding="utf-8")

        print(f"[SUCCESS] QC file generated for {survivor} -> {newQcName}")

    print("\n[SUMMARY] All 8 .qc files were placed in original folder.")
    pauseAndClear("mod menu")

def autoGenVMT():
    charClean, replaceClean, isEveryone = getProjectInfo()

    print('''
        Material style:
        1 - Standard (PBR-like: Cloth, Metal, Detailed Skin)
        2 - Anime (Flat/Soft shading: Face, Anime Skin)
        3 - Info
        0 - Cancel
    ''')
    styleChoice = input("Select material style: ").strip()
    clearConsole()

    if styleChoice == "1":
        materialType = "std"
    elif styleChoice == "2":
        materialType = "anime"
    elif styleChoice == "3":
        print(
            "\tTip: For models like Girls' Frontline 2 (with normal maps and RMO masks),\n"
            "\tuse Standard style for clothes/body and Anime style for the face.\n\n"
            "\tAlso, I didn't attach EyeRefract shader template, because you should\n"
            "\tpick parameters for it on your own to make it work properly."
        )
        pauseAndClear("mod menu")
        return
    elif styleChoice == "0":
        return
    else:
        print("\nInvalid choice. Try again.")
        return

    print('''
        Material type:
        1 - Skin / Face
        2 - Cloth
        3 - Metal
        0 - Cancel
    ''')
    subtypeChoice = input("Select material type: ").strip()
    subtypes = {"1": "skin", "2": "cloth", "3": "metal"}
    clearConsole()

    if subtypeChoice == "0":
        return
    if subtypeChoice not in subtypes:
        print("\nInvalid choice. Try again.")
        return

    materialSubtype = subtypes[subtypeChoice]
    innerName = f"{charClean}Materials" if isEveryone else f"{charClean}{replaceClean}"
    targetFolder = MODS_PATH / f"{charClean}_{replaceClean}" / innerName / "materials" / "survivors" / charClean
    targetFolder.mkdir(parents=True, exist_ok=True)
    materialPath = targetFolder / f"{materialSubtype}.vmt"
    texBase = f"survivors/{charClean}/{materialSubtype}"

    if materialType == "anime":
        content = f'''Patch
{{
\tInclude "materials/models/survivors/survivors_it_shared.vmt"
\tInsert
\t{{
\t"$BaseTexture"\t\t\t\t\t\t"{texBase}_d"
\t"$BumpMap"\t\t\t\t\t\t\t"dev/flat_normal"
\t"$LightWarpTexture"\t\t\t\t"survivrs/{charClean}/shader"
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
        phongBoost = {"metal": "5", "cloth": "2.5", "skin": "1.5"}[materialSubtype]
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
    pauseAndClear("mod menu")

# Мини-скрипт. :3

def changeNames():
    inputCharacterNames()
    print(f"\n[SUCCESS] The mod name now is: {folderName}")
    pauseAndClear("menu")

# Меню связанные с модом

def modMenu():
    if not folderName:
        modSelector()
    while folderName:
        print("""
        Mod Menu:
        1 - Pack to VPK
        2 - Modify .qc for "Everyone" type of mods
        3 - Compile all models in the folder
        4 - Generate .VMT example for a mod
        5 - Mod Select
        0 - Back to Main Menu
        """)

        print(f"    Current project: {folderName}")
        menuChoice = input().strip()
        clearConsole()

        if menuChoice == "1":
            compileVPK()
        elif menuChoice == "2":
            autoEditQC()
        elif menuChoice == "3":
            compileModels()
        elif menuChoice == "4":
            autoGenVMT()
        elif menuChoice == "5":
            modSelector()
        elif menuChoice == "0":
            print("Returning...")
            time.sleep(1)
            clearConsole()
            return
        else:
            print("\nYou've messed up something. Try again.")

def modSelector():
    global folderName, charName, replaceName, charNameDisplay

    if not MODS_PATH.exists():
        print("[ERROR] Source mods files folder can't be found.")
        return

    subDirs = sorted(d.name for d in MODS_PATH.iterdir() if d.is_dir() and "_" in d.name)

    if not subDirs:
        print("\n[INFO] There's no mod in the folder yet.")
        pauseAndClear("menu")
        return

    print("\nAvailable mods for work with:")

    for idx, folder in enumerate(subDirs, 1):
        charClean, replaceClean, isEveryone = getProjectInfo(folder)

        targetLabel = "everyone" if isEveryone else replaceClean
        print(f"{idx} - {charClean} replaces {targetLabel}")

    rawChoice = input("\nSelect the mod number (Default - 1): ").strip()

    if rawChoice == "":
        choice = 0
    else:
        try:
            choice = int(rawChoice) - 1
            if not (0 <= choice < len(subDirs)):
                print("[ERROR] Invalid number.")
                pauseAndClear("menu")
                return
        except ValueError:
            print("[ERROR] You've entered NOT the number.")
            pauseAndClear("menu")
            return

    folderName = subDirs[choice]
    charName, replaceName, _ = getProjectInfo(folderName)
    charNameDisplay = charName
    pauseAndClear("mod menu")

if __name__ == "__main__":
    main()
