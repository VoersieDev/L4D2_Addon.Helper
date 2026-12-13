# Version: 1.3.0
import os
import shutil
import subprocess
import time
import json
from pathlib import Path
import datamodel
import sys
import urllib.request

"""
L4D2 Addon.Helper

© VoersieDEV
"""

VERSION = "1.3.0"
username = os.getenv("USERNAME", "User")  # DO NOT TOUCH THIS

SURVIVORS_DATA = {
    "Nick": {"world": "gambler", "view": "gambler_new", "lobby": "s_panel_lobby_gambler.vtf"},
    "Rochelle": {"world": "producer", "view": "producer_new", "lobby": "s_panel_lobby_producer.vtf"},
    "Coach": {"world": "coach", "view": "coach_new", "lobby": "s_panel_lobby_coach.vtf"},
    "Ellis": {"world": "mechanic", "view": "mechanic_new", "lobby": "s_panel_lobby_mechanic.vtf"},
    "Bill": {"world": "namvet", "view": "bill", "lobby": "select_bill.vtf"},
    "Zoey": {"world": "teenangst", "view": "zoey", "lobby": "select_zoey.vtf"},
    "Louis": {"world": "manager", "view": "louis", "lobby": "select_louis.vtf"},
    "Francis": {"world": "biker", "view": "francis", "lobby": "select_francis.vtf"},
}
HUD_SPECS = {
    "Incap": {"size": (256, 128)},
    "Lobby": {"size": (128, 128)},
    "Panel": {"size": (128, 128)},
}
VPK_PATH = Path()
L4D2ADDONS_PATH = Path()
L4D2_PATH = Path()
MODS_PATH = Path()
VTFCMD_PATH = None
AUTHOR = ""
COMPILER = ""
STUDIOMDL_PATH = Path()
BASE_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent

charName = None  # DO NOT TOUCH THIS
charNameDisplay = None  # THIS EITHER
replaceName = None  # NOT EVEN THIS
folderName = None  # AND THIS ALSO IS FORBIDDEN TO BE TOUCHED
materialSubpath = None # You'll guess. c:

# Helper functions under the hood

def parseVersion(v):
    base, *pre = v.lstrip("v").split("-", 1)
    nums = tuple(map(int, base.split(".")))
    return nums, (0 if pre else 1)
# noinspection PyTypeChecker
def checkUpdates():
    url = f"https://api.github.com/repos/VoersieDEV/L4D2_Addon.Helper/releases/latest"
    # noinspection PyBroadException
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "L4D2-Addon-Helper"})
        with urllib.request.urlopen(req, timeout=3) as response:
            data = json.loads(response.read().decode("utf-8"))
            latestVersion = data.get("tag_name", "").lstrip("v")
            if latestVersion:
                latestParsed = parseVersion(latestVersion)
                currentParsed = parseVersion(VERSION)

                if latestParsed > currentParsed:
                    print(f"[UPDATE] New version available: v{latestVersion} (Current: v{VERSION})")
                    print(f"[UPDATE] Download: {data.get('html_url')}\n")
                elif latestParsed < currentParsed:
                    print(f"[UPDATE] You have beta version. Better install stable: v{latestVersion} (Current: v{VERSION})")
                    print(f"[UPDATE] Download: {data.get('html_url')}\n")
                else:
                    print(f"[UPDATE] You are up-to-date! (Current version: v{VERSION})\n")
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
    global MODS_PATH, VPK_PATH, L4D2ADDONS_PATH, AUTHOR, COMPILER, STUDIOMDL_PATH, L4D2_PATH, VTFCMD_PATH
    # Could probably do without globals, but whatever. Will keep it as long as it works)

    fullPath = Path(configFile) if Path(
        configFile).is_absolute() else BASE_DIR / configFile  # Could probably shorten this, but whatever
    print(f"[INFO] Loading configuration from {fullPath}...")

    defaultConfig = {
        "modsPath": f"C:/Users/{username}/Documents/L4D2_Mods",
        "L4D2Path": "C:/Program Files (x86)/Steam/steamapps/common/Left 4 Dead 2",
        "Author": "default",
        "YourStudioMDL": "studiomdl.exe",
        "VTFCMDPath": ""
    }
    # I DIDN'T MAKE YOURSTUDIOMDL FOR NOTHING!!!! I PERSONALLY USE nekomdl.exe, THAT'S WHY I ADDED THIS UNIQUE SOLUTION
    try:
        configData = json.loads(fullPath.read_text(encoding="utf-8"))
        for key in defaultConfig:
            if key not in configData:
                raise KeyError(f"Missing required key: '{key}'")

        MODS_PATH = Path(configData["modsPath"])
        L4D2_PATH = Path(configData["L4D2Path"])
        rawVtfCmd = configData.get("VTFCMDPath", "").strip()
        VTFCMD_PATH = Path(rawVtfCmd) if rawVtfCmd else None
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

        print("""        ========================================        
              __ _     _                          
         /(_//  )_)   /_| _/_/     )__/_ /  _ _ 
        (__//(_//____(  |(/(/()/)./  /(-(/)(-/  
                                        /       """)

        print(f"""
        ========================================
        
         [ Project and Misc. ]
          1. View look-up
          2. Create folders
          3. Change character names
        
         [ Menus ]
          4. Mod workspace menu
          0. Quit
        
        ========================================""")

        if folderName:
            print(f"""
        Main Menu: {folderName}
        
        ========================================""")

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
            print("[WARNING] Invalid choice. Try again. :3c\n")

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

# Files management

def askMaterialSubpath(charClean):
    print("Enter the path where you wish your materials would be\n(e.g. Author228/Mario/Skin1 or VoersieDEV/GirlsFrontline2Exilium/Alva/SSR01)")

    materialSubpath = input("> ").strip().replace("\\", "/")

    if materialSubpath:
        materialSubpath = materialSubpath.replace("materials/", "").strip("/")

    if not materialSubpath:
        materialSubpath = f"survivors/{charClean}"

    return materialSubpath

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
    global charName, replaceName, charNameDisplay, folderName, materialSubpath
    while True:
        rawChar = input("\nEnter the character name you're porting: ").strip()
        rawReplace = input("Enter the character name you're replacing: ").strip()
        if rawChar and rawReplace:
            break
        print("[ERROR] Names cannot be empty. Try again.")

    materialSubpath = None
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
# noinspection PyTypeChecker,PyUnresolvedReferences
def createFolders():
    global materialSubpath
    ensureNames()
    rootPath = MODS_PATH / folderName

    if not materialSubpath:
        materialSubpath = askMaterialSubpath(charName)

    for baseSub in ("Decompiled/Viewmodel", "Decompiled/Worldmodel", "HUD", "Textures"):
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
        (pathMaterials / "materials" / materialSubpath).mkdir(parents=True, exist_ok=True)
        generateAddonInfo(pathMaterials, charNameDisplay, "Shared Materials")
        print(f"[SUCCESS] Created shared materials folder: {pathMaterials}")
    else:
        targetDir = rootPath / f"{charName}{replaceName}"
        createSurvivorBaseDirs(targetDir)
        (targetDir / "materials" / materialSubpath).mkdir(parents=True, exist_ok=True)
        generateAddonInfo(targetDir, charNameDisplay, f"as {replaceName}")

    print(f"\n[SUCCESS] Structure is completely ready in: {folderName}")
    pauseAndClear("menu")
# noinspection PyUnresolvedReferences
def clearAddons():
    deletedFiles = 0
    for file in L4D2ADDONS_PATH.glob("*.vpk"):
        if file.name.lower().startswith((charName.lower(), charNameDisplay.lower())):
            file.unlink()
            print(f"[SUCCESS] Deleted {file.name}!")
            deletedFiles += 1

    print(f"[INFO] No matching VPK files starting with {charName} were found.") if deletedFiles == 0 else print(f"[INFO] Files deleted: {deletedFiles}")

    pauseAndClear("mod menu")

# Compile
# noinspection PyTypeChecker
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
# noinspection PyTypeChecker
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
# noinspection PyTypeChecker
def compileModels():
    targetDecompiledFolder = MODS_PATH / folderName / "Decompiled"
    gameDir = L4D2_PATH / "left4dead2"
    qcFiles = list(targetDecompiledFolder.rglob("*.qc"))

    if not qcFiles:
        print(f"\n[ERROR] No .qc files found in {targetDecompiledFolder}")
        pauseAndClear("mod menu")
        return

    startTime = time.time()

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
        if (
                compiledFile.is_file()
                and compiledFile.suffix.lower() in validEXTs
                and compiledFile.stat().st_mtime >= startTime - 1  # запас 1 сек на погрешность ФС
        ):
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
# noinspection PyTypeChecker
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
            print("[ERROR] Invalid source master-.qc selection.")
            pauseAndClear("mod menu")
            return
    except ValueError:
        print("[ERROR] Invalid source master-.qc selection.")
        pauseAndClear("mod menu")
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
        pauseAndClear("mod menu")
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

def inspectDMX(dmxPath: Path) -> set[str]:
    dm = datamodel.load(str(dmxPath))
    materials = set()

    for elem in dm.elements:
        if elem.type == "DmeMaterial":
            rawName = elem.get("mtlName", "")
            if rawName:
                matName = Path(rawName.replace("\\", "/")).stem
                materials.add(matName)

    return materials

def inspectSMD(smdPath: Path) -> set[str]:
    materials = set()
    inTriangles = False
    lineIndex = 0

    with smdPath.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            stripped = line.strip()
            if not stripped:
                continue

            if stripped == "triangles":
                inTriangles = True
                continue
            elif stripped == "end" and inTriangles:
                break

            if inTriangles:
                # Каждая 4-я строка (индекс 0, 4, 8...) — это имя материала
                if lineIndex % 4 == 0:
                    # Убираем расширение .vmt/.bmp, если экспортер его добавил
                    matName = Path(stripped).stem
                    materials.add(matName)
                lineIndex += 1

    return materials

def modelMaterialsParser(dMList: list[Path], dMPath: Path) -> list[str]:
    if not dMList:
        print("[ERROR] No .smd or .dmx models found in Decompiled folder!")
        pauseAndClear("mod menu")
        return []

    print("\nDecompiled models available for parsing:")
    for idx, dMPathFull in enumerate(dMList, 1):
        relPath = dMPathFull.relative_to(dMPath)
        print(f"{idx} - {relPath}")

    try:
        dMChoice = int(input("\nSelect a decompiled model: ")) - 1
        if not (0 <= dMChoice < len(dMList)):
            raise IndexError
    except (ValueError, IndexError):
        print("[ERROR] Invalid decompiled model selection.")
        pauseAndClear("mod menu")
        return []

    sourceDMPath = dMList[dMChoice]

    if sourceDMPath.suffix.lower() == ".dmx":
        found = inspectDMX(sourceDMPath)
    else:
        found = inspectSMD(sourceDMPath)

    return sorted(found)

def buildVmtText(texBase: str, matSubpath: str, style: str, subtype: str) -> str:
    if style == "anime":
        return f'''Patch
{{
\tInclude "materials/models/survivors/survivors_it_shared.vmt"
\tInsert
\t{{
\t"$BaseTexture"\t\t\t\t\t\t"{texBase}_d"
\t"$BumpMap"\t\t\t\t\t\t\t"dev/flat_normal"
\t"$LightWarpTexture"\t\t\t\t"{matSubpath}/shader"
\t"$NoDecal"\t\t\t\t\t\t\t"1"

\t"$Phong"\t\t\t\t\t\t\t"1"
\t"$PhongBoost"\t\t\t\t\t\t"0"
\t"$PhongAlbedoTint"\t\t\t\t\t"1"
\t"$PhongFresnelRanges"\t\t\t\t"[.3 1 8]"
\t"$PhongExponent"\t\t\t\t\t"1"

\t"$HalfLambert"\t\t\t\t\t\t"1"
\t}}
}}'''

    envTint = "[.5 .5 .5]" if subtype == "metal" else "[.2 .2 .2]"
    phongBoost = {"metal": "5", "cloth": "2.5", "skin": "1.5"}[subtype]
    return f'''Patch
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

def autoGenVMT():
    global materialSubpath
    charClean, replaceClean, isEveryone = getProjectInfo()

    if not materialSubpath:
        materialSubpath = askMaterialSubpath(charClean)

    innerName = f"{charClean}Materials" if isEveryone else f"{charClean}{replaceClean}"
    targetFolder = MODS_PATH / f"{charClean}_{replaceClean}" / innerName / "materials" / Path(materialSubpath)

    decompiledRoot = MODS_PATH / folderName / "Decompiled"
    decompiledModels = [
        p for p in decompiledRoot.rglob("*")
        if p.is_file() and p.suffix.lower() in (".smd", ".dmx")
    ]

    print('''
        Material style:
        1 - Standard (PBR-like: Cloth, Metal, Detailed Skin)
        2 - Anime (Flat/Soft shading: Face, Anime Skin)
        3 - Parse materials from SMD/DMX and create templates
        4 - Info
        0 - Cancel
    ''')
    styleChoice = input("Select material style: ").strip()
    clearConsole()

    if styleChoice == "3":
        materials = modelMaterialsParser(decompiledModels, decompiledRoot)
        if not materials:
            return

        print(f"\n[INFO] Found {len(materials)} material(s): {', '.join(materials)}")
        targetFolder.mkdir(parents=True, exist_ok=True)

        presets = {
            "1": ("std", "skin"),
            "2": ("std", "cloth"),
            "3": ("std", "metal"),
            "4": ("anime", "zaglushka"),
        }

        for matName in materials:
            print(f"\n--- Material: {matName} ---")
            print("1 - Standard: Skin | 2 - Standard: Cloth | 3 - Standard: Metal | 4 - Anime | 0 - Skip")
            presetChoice = input("Select preset (Default - Skip): ").strip()

            if presetChoice in presets:
                style, subtype = presets[presetChoice]
                texBase = f"{materialSubpath}/{matName}"
                materialPath = targetFolder / f"{matName}.vmt"
                materialPath.write_text(buildVmtText(texBase, materialSubpath, style, subtype), encoding="utf-8")
                print(f"[SUCCESS] Saved: {materialPath.name}")
            else:
                print(f"[SKIPPED] {matName}")

        pauseAndClear("mod menu")
        return

    # --- Стандартный одиночный режим (1 или 2) ---
    if styleChoice == "1":
        materialType = "std"
    elif styleChoice == "2":
        materialType = "anime"
    elif styleChoice == "4":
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
        pauseAndClear("mod menu")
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
        pauseAndClear("mod menu")
        return

    materialSubtype = subtypes[subtypeChoice]
    targetFolder.mkdir(parents=True, exist_ok=True)
    materialPath = targetFolder / f"{materialSubtype}.vmt"
    texBase = f"{materialSubpath}/{materialSubtype}"

    materialPath.write_text(buildVmtText(texBase, materialSubpath, materialType, materialSubtype), encoding="utf-8")
    print(f"[SUCCESS] {materialSubtype}.vmt saved to: {materialPath}")
    pauseAndClear("mod menu")
# noinspection PyUnresolvedReferences
def autoGenQC():
    global folderName, charName, replaceName, materialSubpath

    if not materialSubpath:
        materialSubpath = askMaterialSubpath(charName)

    print('''
        QC Style:
        1 - Standard (old, gold StudioMDL.exe) (Default)
        2 - NekoMDL
        3 - Info
        0 - Cancel
    ''')

    modRoot = f"{charName}_{replaceName}"

    styleChoice = input()

    if styleChoice.replace(" ", "") in ["1", ""]:
        QCType = "std"
    elif styleChoice == "2":
        QCType = "nekomdl"
    elif styleChoice == "3":
        clearConsole()
        print("Tip: For anime models use NekoMDL. For viewmodels it's UNNECESSARY! Just use standard.")
        pauseAndClear("mod menu")
        return
    elif styleChoice == "0":
        clearConsole()
        return
    else:
        print("\nInvalid choice. Try again.")
        pauseAndClear("mod menu")
        return

    print('''
        QC Style:
        1 - Worldmodel (Default)
        2 - Viewmodel
        0 - Cancel
    ''')

    styleChoice = input().strip()

    if styleChoice.replace(" ", "") in ["1", ""]:
        isViewmodel = False
    elif styleChoice == "2":
        isViewmodel = True
    elif styleChoice == "0":
        clearConsole()
        return
    else:
        print("\nInvalid choice. Try again.")
        pauseAndClear("mod menu")
        return

    modeKey = "view" if isViewmodel else "world"
    activeMapping = {survivor: codes[modeKey] for survivor, codes in SURVIVORS_DATA.items()}

    print("\nWhose BASE set of animations will be used in this .qc file as donor?")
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
        pauseAndClear("mod menu")
        return

    targetFolder = MODS_PATH / modRoot / "Decompiled"

    commonBonesAndStuff = '''$UnlockDefineBones
$DefineBone "ValveBiped.Bip01_Pelvis" "" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Thigh" "ValveBiped.Bip01_Pelvis" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Calf" "ValveBiped.Bip01_L_Thigh" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Foot" "ValveBiped.Bip01_L_Calf" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Toe0" "ValveBiped.Bip01_L_Foot" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Thigh" "ValveBiped.Bip01_Pelvis" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Calf" "ValveBiped.Bip01_R_Thigh" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Foot" "ValveBiped.Bip01_R_Calf" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Toe0" "ValveBiped.Bip01_R_Foot" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine" "ValveBiped.Bip01_Pelvis" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine1" "ValveBiped.Bip01_Spine" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine2" "ValveBiped.Bip01_Spine1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine4" "ValveBiped.Bip01_Spine2" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Neck1" "ValveBiped.Bip01_Spine4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Head1" "ValveBiped.Bip01_Neck1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Clavicle" "ValveBiped.Bip01_Spine4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_UpperArm" "ValveBiped.Bip01_L_Clavicle" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Forearm" "ValveBiped.Bip01_L_UpperArm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Hand" "ValveBiped.Bip01_L_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger4" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger41" "ValveBiped.Bip01_L_Finger4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger42" "ValveBiped.Bip01_L_Finger41" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger3" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger31" "ValveBiped.Bip01_L_Finger3" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger32" "ValveBiped.Bip01_L_Finger31" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger2" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger21" "ValveBiped.Bip01_L_Finger2" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger22" "ValveBiped.Bip01_L_Finger21" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger1" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger11" "ValveBiped.Bip01_L_Finger1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger12" "ValveBiped.Bip01_L_Finger11" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger0" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger01" "ValveBiped.Bip01_L_Finger0" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger02" "ValveBiped.Bip01_L_Finger01" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Clavicle" "ValveBiped.Bip01_Spine4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_UpperArm" "ValveBiped.Bip01_R_Clavicle" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Forearm" "ValveBiped.Bip01_R_UpperArm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Hand" "ValveBiped.Bip01_R_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger4" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger41" "ValveBiped.Bip01_R_Finger4" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger42" "ValveBiped.Bip01_R_Finger41" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger3" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger31" "ValveBiped.Bip01_R_Finger3" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger32" "ValveBiped.Bip01_R_Finger31" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger2" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger21" "ValveBiped.Bip01_R_Finger2" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger22" "ValveBiped.Bip01_R_Finger21" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger1" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger11" "ValveBiped.Bip01_R_Finger1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger12" "ValveBiped.Bip01_R_Finger11" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger0" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger01" "ValveBiped.Bip01_R_Finger0" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger02" "ValveBiped.Bip01_R_Finger01" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_bandage_armL" "ValveBiped.Bip01_L_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_bandage_legL" "ValveBiped.Bip01_L_Thigh" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_bandage_legR" "ValveBiped.Bip01_R_Thigh" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_armL_T" "ValveBiped.Bip01_L_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.attachment_armR_T" "ValveBiped.Bip01_R_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone" "ValveBiped.Bip01_R_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_Clip" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.L_weapon_bone" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.forward" "ValveBiped.Bip01_Head1" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_extra" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_Clip2" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_Clip2_Bullets" "ValveBiped.weapon_bone_Clip2" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bolt_l" "ValveBiped.Bip01_L_Hand" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone_Clip_Bullets" "ValveBiped.weapon_bone_Clip" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bolt" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bolt_opposite" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_charger" "ValveBiped.weapon_bone" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Ulna" "ValveBiped.Bip01_L_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Ulna" "ValveBiped.Bip01_R_Forearm" 1 1 4 5 1 4 0 0 0 0 0 0

$Attachment "eyes" "ValveBiped.Bip01_Head1" 2.65 -1.23 0.00 rotate 0 -90 -90
$Attachment "mouth" "ValveBiped.Bip01_Head1" 0.8 -5.8 -0.15 rotate 0 -80 -90
$Attachment "legR" "ValveBiped.Bip01_R_Thigh" 0 0 0 rotate 0 0 0
$Attachment "legR_B" "ValveBiped.attachment_bandage_legR" 0 0 0 rotate -90 -90 0
$Attachment "molotov" "ValveBiped.Bip01_Pelvis" 6.25 3.04 -2.85 rotate 26.07 5.23 -89.64
$Attachment "pills" "ValveBiped.Bip01_Pelvis" -5.11 -0.49 3.22 rotate -0.71 177.48 91.57
$Attachment "grenade" "ValveBiped.Bip01_Pelvis" 5.55 4.03 2.44 rotate 0 0 -90
$attachment "pistol" "ValveBiped.Bip01_R_Thigh" -3.47 2.15 -5.69 rotate -3.66 -0.47 88.48
$Attachment "primary" "ValveBiped.Bip01_Spine4" 4.21 -2.88 -2.7 rotate -15.77 -173.22 167.93
$Attachment "medkit" "ValveBiped.Bip01_Spine4" -0.85 -5.42 -2.32 rotate 5.03 88.01 0
$Attachment "R_shoulderBladeAim" "ValveBiped.Bip01_Spine" 0 0 0 rotate 0 0 0
$Attachment "L_shoulderBladeAim" "ValveBiped.Bip01_Spine" 0 0 0 rotate 0 0 0
$Attachment "melee" "ValveBiped.Bip01_Spine4" 2.64 -4.1 4.45 rotate 24 175 97
$Attachment "lfoot" "ValveBiped.Bip01_L_Foot" 0 5 0 rotate 0 0 0
$Attachment "rfoot" "ValveBiped.Bip01_R_Foot" 0 5 0 rotate 0 0 0
$Attachment "muzzle_flash" "ValveBiped.Bip01_L_Hand" 0 0 0 rotate 0 0 0
$Attachment "survivor_neck" "ValveBiped.Bip01_Neck1" 0 0 0 rotate 0 0 0
$Attachment "forward" "ValveBiped.forward" 0 0 0 rotate 0 0 0
$Attachment "bleedout" "ValveBiped.Bip01_Pelvis" 9.5 10 5 rotate 0 0 0
$Attachment "survivor_light" "ValveBiped.Bip01_Spine2" 6 24 0 rotate 0 0 0
$Attachment "legL_B" "ValveBiped.attachment_bandage_legL" 0 0 0 rotate -90 -90 0
$Attachment "armL_B" "ValveBiped.attachment_bandage_armL" 0 0 0 rotate -90 -90 0
$Attachment "armL_T" "ValveBiped.attachment_armL_T" 0 0 0 rotate -90 -90 0
$Attachment "armR_T" "ValveBiped.attachment_armR_T" 0 0 0 rotate -90 -90 0
$Attachment "armL" "ValveBiped.Bip01_L_Forearm" 0 0 0 rotate 0 0 0
$Attachment "legL" "ValveBiped.Bip01_L_Calf" 0 0 0 rotate 0 0 0
$Attachment "thighL" "ValveBiped.Bip01_L_Thigh" 0 0 0 rotate 0 0 0
$Attachment "spine" "ValveBiped.Bip01_Spine" 0 0 0 rotate -90 -90 0

$CBox 0 0 0 0 0 0
$BBox -13 -13 0 13 13 72

$HBoxSet "L4D"
$HBox 3 "ValveBiped.Bip01_Pelvis" -6 -4.5 -4.5 6 4.5 4.5
$HBox 6 "ValveBiped.Bip01_L_Thigh" 5 -3.4 -2.85 19 2.6 2.15
$HBox 6 "ValveBiped.Bip01_L_Calf" 0.5 -1.5 -2 19.5 2.5 2
$HBox 6 "ValveBiped.Bip01_L_Toe0" -3.5 -0.5 -1.35 1.5 1.5 2.45
$HBox 7 "ValveBiped.Bip01_R_Thigh" 5 -3.4 -2.85 19 2.6 2.15
$HBox 7 "ValveBiped.Bip01_R_Calf" 0.5 -1.5 -2 19.5 2.5 2
$HBox 7 "ValveBiped.Bip01_R_Toe0" -3.5 -0.5 -1.35 1.5 1.5 2.45
$HBox 3 "ValveBiped.Bip01_Spine1" -5 -3 -5.5 5 5 5.5
$HBox 2 "ValveBiped.Bip01_Spine2" -2.5 -3.25 -5.75 11.5 5.25 5.75
$HBox 1 "ValveBiped.Bip01_Neck1" 0 -2 -2 4 2 2
$HBox 1 "ValveBiped.Bip01_Head1" -0.8 -3.8 -3.05 7.2 4.2 2.45
$HBox 4 "ValveBiped.Bip01_L_UpperArm" 0 -1.9 -1.8 11 1.7 1.8
$HBox 4 "ValveBiped.Bip01_L_Forearm" 0.5 -1.5 -1.5 11.5 1.5 1.5
$HBox 4 "ValveBiped.Bip01_L_Hand" 1.06 -1.29 -2.15 5.56 0.41 1.05
$HBox 5 "ValveBiped.Bip01_R_UpperArm" 0 -1.9 -1.8 11 1.7 1.8
$HBox 5 "ValveBiped.Bip01_R_Forearm" 0.5 -1.5 -1.5 11.5 1.5 1.5
$HBox 5 "ValveBiped.Bip01_R_Hand" 1.06 -1.29 -2.15 5.56 0.41 1.05
$SkipBoneInBBox

$BoneMerge "ValveBiped.Bip01_Pelvis"
$BoneMerge "ValveBiped.Bip01_Spine"
$BoneMerge "ValveBiped.Bip01_Spine1"
$BoneMerge "ValveBiped.Bip01_Spine2"
$BoneMerge "ValveBiped.Bip01_Spine4"
$BoneMerge "ValveBiped.Bip01_L_Clavicle"
$BoneMerge "ValveBiped.Bip01_L_UpperArm"
$BoneMerge "ValveBiped.Bip01_L_Forearm"
$BoneMerge "ValveBiped.Bip01_L_Hand"
$BoneMerge "ValveBiped.Bip01_L_Finger4"
$BoneMerge "ValveBiped.Bip01_L_Finger41"
$BoneMerge "ValveBiped.Bip01_L_Finger42"
$BoneMerge "ValveBiped.Bip01_L_Finger3"
$BoneMerge "ValveBiped.Bip01_L_Finger31"
$BoneMerge "ValveBiped.Bip01_L_Finger32"
$BoneMerge "ValveBiped.Bip01_L_Finger2"
$BoneMerge "ValveBiped.Bip01_L_Finger21"
$BoneMerge "ValveBiped.Bip01_L_Finger22"
$BoneMerge "ValveBiped.Bip01_L_Finger1"
$BoneMerge "ValveBiped.Bip01_L_Finger11"
$BoneMerge "ValveBiped.Bip01_L_Finger12"
$BoneMerge "ValveBiped.Bip01_L_Finger0"
$BoneMerge "ValveBiped.Bip01_L_Finger01"
$BoneMerge "ValveBiped.Bip01_L_Finger02"
$BoneMerge "ValveBiped.Bip01_R_Clavicle"
$BoneMerge "ValveBiped.Bip01_R_UpperArm"
$BoneMerge "ValveBiped.Bip01_R_Forearm"
$BoneMerge "ValveBiped.Bip01_R_Hand"
$BoneMerge "ValveBiped.Bip01_R_Finger4"
$BoneMerge "ValveBiped.Bip01_R_Finger41"
$BoneMerge "ValveBiped.Bip01_R_Finger42"
$BoneMerge "ValveBiped.Bip01_R_Finger3"
$BoneMerge "ValveBiped.Bip01_R_Finger31"
$BoneMerge "ValveBiped.Bip01_R_Finger32"
$BoneMerge "ValveBiped.Bip01_R_Finger2"
$BoneMerge "ValveBiped.Bip01_R_Finger21"
$BoneMerge "ValveBiped.Bip01_R_Finger22"
$BoneMerge "ValveBiped.Bip01_R_Finger1"
$BoneMerge "ValveBiped.Bip01_R_Finger11"
$BoneMerge "ValveBiped.Bip01_R_Finger12"
$BoneMerge "ValveBiped.Bip01_R_Finger0"
$BoneMerge "ValveBiped.Bip01_R_Finger01"
$BoneMerge "ValveBiped.Bip01_R_Finger02"
$BoneMerge "ValveBiped.weapon_bone"
$BoneMerge "ValveBiped.weapon_bone_Clip"
$BoneMerge "ValveBiped.L_weapon_bone"
$BoneMerge "ValveBiped.weapon_bone_extra"
$BoneMerge "ValveBiped.weapon_bone_Clip2"
$BoneMerge "ValveBiped.weapon_bone_Clip2_Bullets"
$BoneMerge "ValveBiped.weapon_bolt_l"
$BoneMerge "ValveBiped.weapon_bone_Clip_Bullets"
$BoneMerge "ValveBiped.weapon_bolt"
$BoneMerge "ValveBiped.weapon_bolt_opposite"
$BoneMerge "ValveBiped.weapon_charger"
$BoneMerge "ValveBiped.Bip01_L_Ulna"
$BoneMerge "ValveBiped.Bip01_R_Ulna"'''
    viewmodelBonesAndStuff = '''$CBox 0 0 0 0 0 0

$BBox -5.364 -19.399 0 3.309 19.248 61.535

$UnlockDefineBones
$DefineBone "ValveBiped.Bip01_R_Finger0" "" -15.945313 -1.421875 38.125 58.986463 -124.868412 55.085766 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger01" "ValveBiped.Bip01_R_Finger0" 1.836302 0 0 10.778428 -10.615991 -0.000001 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger02" "ValveBiped.Bip01_R_Finger01" 1.223951 -0.000002 -0.000002 2.328853 11.249058 0 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger31" "" -18.0625 0.145142 34.5625 63.481315 -11.33855 -99.791714 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger32" "ValveBiped.Bip01_R_Finger31" 0.966137 -0.000003 0 -0.559037 -13.904482 -0.138371 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_UpperArm" "" 6.441406 2.738281 57.9375 60.999265 -8.793928 -7.705422 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Forearm" "ValveBiped.Bip01_L_UpperArm" 10.907391 0 0.000004 -0.000002 -7.202481 0 0 0 0 0 0 0
$definebone "ValveBiped.Bip01_L_Driven_ulna" "ValveBiped.Bip01_L_Forearm" 6.868282 -0.000037 0 5.999909 6.999761 78.895781 0 0 0 0 0 0
$definebone "ValveBiped.Bip01_L_Forearm_driven" "ValveBiped.Bip01_L_Forearm" 3.35841 -0.030857 0.000027 5.999945 6.999816 78.518366 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Hand" "ValveBiped.Bip01_L_Forearm" 10.424316 -0.000008 -0.000031 6.507308 7.122667 78.669798 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger4" "ValveBiped.Bip01_L_Hand" 2.997271 0.005411 -1.47747 8.213343 -12.990148 11.74243 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger41" "ValveBiped.Bip01_L_Finger4" 1.510384 0.000002 0 0.955229 -34.3746 0.653403 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger42" "ValveBiped.Bip01_L_Finger41" 0.808659 0.000004 0 -10.048544 -17.354288 -3.12107 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger3" "ValveBiped.Bip01_L_Hand" 3.305796 0.20311 -0.546731 5.954116 -16.778199 11.337861 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger31" "ValveBiped.Bip01_L_Finger3" 1.807182 0.000002 0 -5.063461 -30.512972 -2.977602 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger32" "ValveBiped.Bip01_L_Finger31" 0.966148 0.000004 0 0.559031 -13.904465 0.138376 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger2" "ValveBiped.Bip01_L_Hand" 3.571514 0.109303 0.40958 3.893588 -14.791073 10.7303 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger21" "ValveBiped.Bip01_L_Finger2" 2.150652 -0.000004 0 -3.09266 -37.967167 -2.410837 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger22" "ValveBiped.Bip01_L_Finger21" 1.152748 0.000002 0 0.688629 -8.970352 0.10869 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger1" "ValveBiped.Bip01_L_Hand" 3.684097 -0.158705 1.419181 1.961116 -11.693714 10.35272 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger11" "ValveBiped.Bip01_L_Finger1" 1.701017 0 0 3.669043 -38.756242 2.94082 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger12" "ValveBiped.Bip01_L_Finger11" 0.994701 0 0 2.209314 -1.896549 0.073162 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger0" "ValveBiped.Bip01_L_Hand" 1.068073 -1.287201 0.981902 -19.741829 -7.111201 97.051428 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger01" "ValveBiped.Bip01_L_Finger0" 1.836304 0 0.000004 -10.778413 -10.615988 0.000006 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Finger02" "ValveBiped.Bip01_L_Finger01" 1.223942 -0.000001 -0.000002 -2.328828 11.249045 0.00001 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger12" "" -17.859375 -1.956055 33.625 59.904058 5.999097 -91.055895 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Hand" "" -16.578125 -0.139404 39.4375 67.417765 -168.733949 111.051882 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger4" "ValveBiped.Bip01_R_Hand" 2.997301 0.000061 1.477481 -8.213409 -12.989928 -11.535186 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger41" "ValveBiped.Bip01_R_Finger4" 1.51038 -0.000004 0 -0.955239 -34.3746 -0.653402 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger42" "ValveBiped.Bip01_R_Finger41" 0.808651 -0.000001 0 10.048538 -17.354261 3.121073 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger3" "ValveBiped.Bip01_R_Hand" 3.305811 0.201136 0.547462 -5.954235 -16.777979 -11.130624 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger2" "ValveBiped.Bip01_R_Hand" 3.571526 0.110785 -0.409181 -3.893707 -14.790904 -10.523115 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger21" "ValveBiped.Bip01_R_Finger2" 2.150654 0 0 3.092654 -37.967167 2.410832 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger22" "ValveBiped.Bip01_R_Finger21" 1.152756 -0.000002 0 -0.688642 -8.970351 -0.108693 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger1" "ValveBiped.Bip01_R_Hand" 3.68412 -0.153564 -1.419746 -1.961176 -11.693496 -10.145478 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Finger11" "ValveBiped.Bip01_R_Finger1" 1.701017 0 0 -3.669052 -38.756245 -2.940825 0 0 0 0 0 0
$DefineBone "ValveBiped.Camera" "" 0 0.000018 56.084805 0 0 89.999975 0 0 0 0 0 0
$DefineBone "ValveBiped.attach_camera" "ValveBiped.Camera" 0 0 0 -90.000003 0.000003 0 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01" "" 0 0.516602 38.875 0.000172 -0.000172 89.99975 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine" "ValveBiped.Bip01" 0 4.043964 -0.017929 4.766608 89.999982 89.999982 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine1" "ValveBiped.Bip01_Spine" 3.995838 0 0 0 -9.852981 0 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine2" "ValveBiped.Bip01_Spine1" 3.698242 -0.000001 0 0 -0.906991 0 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_Spine4" "ValveBiped.Bip01_Spine2" 5.700882 0 0 0 28.37167 0 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_L_Clavicle" "ValveBiped.Bip01_Spine4" 4.065392 1.458945 1.5 -63.875287 -147.035791 50.277504 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Clavicle" "ValveBiped.Bip01_Spine4" 4.065388 1.458945 -1.5 63.875294 -147.03575 -54.583279 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_UpperArm" "ValveBiped.Bip01_R_Clavicle" 5.507359 -0.000004 -0.000004 22.698474 -42.953704 82.694985 0 0 0 0 0 0
$DefineBone "ValveBiped.Bip01_R_Forearm" "ValveBiped.Bip01_R_UpperArm" 10.907383 -0.000001 -0.000011 0.000027 -7.202486 0.000006 0 0 0 0 0 0
$definebone "ValveBiped.Bip01_R_Driven_ulna" "ValveBiped.Bip01_R_Forearm" 6.694321 -0.000066 0.000004 -6.014838 7.005303 -79.112059 0 0 0 0 0 0
$definebone "ValveBiped.Bip01_R_Forearm_driven" "ValveBiped.Bip01_R_Forearm" 3.201679 -0.000032 0.000004 -6.000135 6.999249 -78.603497 0 0 0 0 0 0
$DefineBone "ValveBiped.weapon_bone" "ValveBiped.Bip01" 8.329032 7.655514 0 -89.999982 -89.745988 0 0 0 0 0 0 0
$DefineBone "ValveBiped.attach_shell_eject" "ValveBiped.weapon_bone" 0 3.003862 1.610718 0 90.000003 -90.000003 0 0 0 0 0 0
$DefineBone "ValveBiped.attach_muzzle" "ValveBiped.weapon_bone" 0 0.099716 8.360889 -90.000003 0 0 0 0 0 0 0 0
$DefineBone "ValveBiped.ValveBiped" "" 0 0 0 0 0 89.999975 0 0 0 0 0 0

$BoneMerge "ValveBiped.Bip01_R_Finger0"
$BoneMerge "ValveBiped.Bip01_R_Finger01"
$BoneMerge "ValveBiped.Bip01_R_Finger02"
$BoneMerge "ValveBiped.Bip01_R_Finger31"
$BoneMerge "ValveBiped.Bip01_R_Finger32"
$BoneMerge "ValveBiped.Bip01_L_UpperArm"
$BoneMerge "ValveBiped.Bip01_L_Forearm"
$BoneMerge "ValveBiped.Bip01_L_Hand"
$BoneMerge "ValveBiped.Bip01_L_Finger4"
$BoneMerge "ValveBiped.Bip01_L_Finger41"
$BoneMerge "ValveBiped.Bip01_L_Finger42"
$BoneMerge "ValveBiped.Bip01_L_Finger3"
$BoneMerge "ValveBiped.Bip01_L_Finger31"
$BoneMerge "ValveBiped.Bip01_L_Finger32"
$BoneMerge "ValveBiped.Bip01_L_Finger2"
$BoneMerge "ValveBiped.Bip01_L_Finger21"
$BoneMerge "ValveBiped.Bip01_L_Finger22"
$BoneMerge "ValveBiped.Bip01_L_Finger1"
$BoneMerge "ValveBiped.Bip01_L_Finger11"
$BoneMerge "ValveBiped.Bip01_L_Finger12"
$BoneMerge "ValveBiped.Bip01_L_Finger0"
$BoneMerge "ValveBiped.Bip01_L_Finger01"
$BoneMerge "ValveBiped.Bip01_L_Finger02"
$BoneMerge "ValveBiped.Bip01_R_Finger12"
$BoneMerge "ValveBiped.Bip01_R_Hand"
$BoneMerge "ValveBiped.Bip01_R_Finger4"
$BoneMerge "ValveBiped.Bip01_R_Finger41"
$BoneMerge "ValveBiped.Bip01_R_Finger42"
$BoneMerge "ValveBiped.Bip01_R_Finger3"
$BoneMerge "ValveBiped.Bip01_R_Finger2"
$BoneMerge "ValveBiped.Bip01_R_Finger21"
$BoneMerge "ValveBiped.Bip01_R_Finger22"
$BoneMerge "ValveBiped.Bip01_R_Finger1"
$BoneMerge "ValveBiped.Bip01_R_Finger11"
$BoneMerge "ValveBiped.Bip01"
$BoneMerge "ValveBiped.Bip01_Spine"
$BoneMerge "ValveBiped.Bip01_Spine1"
$BoneMerge "ValveBiped.Bip01_Spine2"
$BoneMerge "ValveBiped.Bip01_Spine4"
$BoneMerge "ValveBiped.Bip01_L_Clavicle"
$BoneMerge "ValveBiped.Bip01_R_Clavicle"
$BoneMerge "ValveBiped.Bip01_R_UpperArm"
$BoneMerge "ValveBiped.Bip01_R_Forearm"
$BoneMerge "ValveBiped.weapon_bone"'''

    nickBones = '''\tforceboneposrot "ValveBiped.Bip01_Pelvis" 0.000000 0.516773 38.317692
\tforceboneposrot "ValveBiped.Bip01_L_Thigh" 3.625659 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Calf" 18.345819 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Foot" 16.751528 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Toe0" 5.943489 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Thigh" -3.625659 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Calf" 18.345812 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Foot" 16.751524 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Toe0" 5.943490 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine" 0.000000 4.043964 -0.017929
\tforceboneposrot "ValveBiped.Bip01_Spine1" 3.995838 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine2" 3.698242 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine4" 5.700890 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Neck1" 5.352852 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Head1" 4.461819 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Clavicle" 4.065388 1.458945 1.500000
\tforceboneposrot "ValveBiped.Bip01_L_UpperArm" 5.507357 0.000004 -0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Forearm" 10.907398 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Hand" 10.424324 -0.000008 -0.000027
\tforceboneposrot "ValveBiped.Bip01_L_Finger4" 2.997274 0.005409 -1.477472
\tforceboneposrot "ValveBiped.Bip01_L_Finger41" 1.510382 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger42" 0.808655 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger3" 3.305792 0.203112 -0.546730
\tforceboneposrot "ValveBiped.Bip01_L_Finger31" 1.807182 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger32" 0.966137 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger2" 3.571512 0.109303 0.409580
\tforceboneposrot "ValveBiped.Bip01_L_Finger21" 2.150654 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger22" 1.152748 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger1" 3.684092 -0.158705 1.419183
\tforceboneposrot "ValveBiped.Bip01_L_Finger11" 1.701014 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger12" 0.994705 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger0" 1.068069 -1.287201 0.981905
\tforceboneposrot "ValveBiped.Bip01_L_Finger01" 1.836304 -0.000002 -0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Finger02" 1.223948 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Clavicle" 4.065392 1.458946 -1.500000
\tforceboneposrot "ValveBiped.Bip01_R_UpperArm" 5.507360 0.000008 -0.000001
\tforceboneposrot "ValveBiped.Bip01_R_Forearm" 10.907398 0.000000 0.000004
\tforceboneposrot "ValveBiped.Bip01_R_Hand" 10.424301 -0.000005 0.000019
\tforceboneposrot "ValveBiped.Bip01_R_Finger4" 2.997293 0.000065 1.477481
\tforceboneposrot "ValveBiped.Bip01_R_Finger41" 1.510378 -0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger42" 0.808655 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger3" 3.305817 0.201134 0.547461
\tforceboneposrot "ValveBiped.Bip01_R_Finger31" 1.807175 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger32" 0.966141 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger2" 3.571524 0.110786 -0.409182
\tforceboneposrot "ValveBiped.Bip01_R_Finger21" 2.150656 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger22" 1.152752 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger1" 3.684113 -0.153563 -1.419748
\tforceboneposrot "ValveBiped.Bip01_R_Finger11" 1.701017 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger12" 0.994705 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger0" 1.068094 -1.283653 -0.986553
\tforceboneposrot "ValveBiped.Bip01_R_Finger01" 1.836306 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger02" 1.223946 0.000000 0.000002
\tforceboneposrot "ValveBiped.L_weapon_bone" 3.348999 -1.370998 0.725000
\tforceboneposrot "ValveBiped.weapon_bone" 2.856895 -1.536198 -0.973800
\tforceboneposrot "ValveBiped.weapon_bolt_l" 0.000000 0.000000 0.000001'''
    rochelleBones= '''\tforceboneposrot "ValveBiped.Bip01_Pelvis" 0.000000 0.458894 34.026112
\tforceboneposrot "ValveBiped.Bip01_Spine" 0.000000 3.591042 -0.015921
\tforceboneposrot "ValveBiped.Bip01_Spine1" 3.548302 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine2" 3.284046 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine4" 5.062389 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Clavicle" 3.610073 1.295546 -1.332000
\tforceboneposrot "ValveBiped.Bip01_R_UpperArm" 4.890536 0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Forearm" 9.685764 0.000000 -0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Clavicle" 3.610065 1.295545 1.332000
\tforceboneposrot "ValveBiped.Bip01_L_UpperArm" 4.890535 0.000000 -0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Forearm" 9.685764 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Hand" 9.256790 -0.000007 -0.000023
\tforceboneposrot "ValveBiped.Bip01_R_Thigh" -3.219585 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Hand" 9.256779 -0.000004 0.000011
\tforceboneposrot "ValveBiped.Bip01_Neck1" 4.753334 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Head1" 3.962090 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Calf" 16.291077 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Foot" 14.875347 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Toe0" 5.277816 0.000000 0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Thigh" 3.219585 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Calf" 16.291080 0.000000 0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Foot" 14.875350 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Toe0" 5.277817 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger4" 2.455612 0.198486 -1.226977
\tforceboneposrot "ValveBiped.Bip01_L_Finger41" 0.755693 0.036289 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger42" 0.634964 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger3" 2.779602 0.099575 -0.525724
\tforceboneposrot "ValveBiped.Bip01_L_Finger31" 1.077122 0.070127 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger32" 0.857929 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger2" 2.876083 -0.049513 0.167981
\tforceboneposrot "ValveBiped.Bip01_L_Finger21" 1.317135 0.047211 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger22" 0.969334 0.107525 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger1" 3.014177 -0.369715 0.949191
\tforceboneposrot "ValveBiped.Bip01_L_Finger11" 1.162794 -0.053291 0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Finger12" 0.883299 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger0" 0.402613 -0.924072 0.564376
\tforceboneposrot "ValveBiped.Bip01_L_Finger01" 1.742439 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger02" 1.154530 -0.111144 0.000002
\tforceboneposrot "ValveBiped.Bip01_R_Finger4" 2.455626 0.194050 1.226927
\tforceboneposrot "ValveBiped.Bip01_R_Finger41" 0.784121 0.142658 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger42" 0.634964 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger3" 2.779613 0.097673 0.526402
\tforceboneposrot "ValveBiped.Bip01_R_Finger31" 1.077118 0.070127 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger32" 0.857933 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger2" 2.876099 -0.048904 -0.167490
\tforceboneposrot "ValveBiped.Bip01_R_Finger21" 1.317139 0.047207 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger22" 0.969334 0.107526 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger1" 3.014193 -0.366280 -0.949474
\tforceboneposrot "ValveBiped.Bip01_R_Finger11" 1.162792 -0.053288 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger12" 0.883297 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger0" 0.403433 -0.924879 -0.583237
\tforceboneposrot "ValveBiped.Bip01_R_Finger01" 1.790764 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger02" 1.154530 -0.076985 0.000000
\tforceboneposrot "ValveBiped.L_weapon_bone" 3.348999 -1.370998 0.725000
\tforceboneposrot "ValveBiped.weapon_bone" 2.856897 -1.536200 -0.973800
\tforceboneposrot "ValveBiped.weapon_bolt_l" 0.000000 -0.000002 0.000000'''
    coachBones = '''\tforceboneposrot "ValveBiped.Bip01_Pelvis" 0.000000 0.542612 40.233574
\tforceboneposrot "ValveBiped.Bip01_Spine" 0.000000 4.246162 -0.018825
\tforceboneposrot "ValveBiped.Bip01_Spine1" 4.195629 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine2" 3.883152 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine4" 5.985943 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Clavicle" 4.268658 1.531896 -1.575000
\tforceboneposrot "ValveBiped.Bip01_R_UpperArm" 5.782729 0.000000 0.000001
\tforceboneposrot "ValveBiped.Bip01_R_Forearm" 11.452759 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Clavicle" 4.268658 1.531894 1.575000
\tforceboneposrot "ValveBiped.Bip01_L_UpperArm" 5.782726 0.000004 0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Forearm" 11.452763 0.000001 0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Hand" 10.945534 -0.000007 -0.000034
\tforceboneposrot "ValveBiped.Bip01_R_Hand" 10.945518 -0.000005 0.000015
\tforceboneposrot "ValveBiped.Bip01_R_Thigh" -3.806942 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Neck1" 5.620499 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_Head1" 4.684906 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Calf" 19.263098 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Foot" 17.589096 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Toe0" 6.240662 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Thigh" 3.806942 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger4" 3.147137 0.005680 -1.551346
\tforceboneposrot "ValveBiped.Bip01_L_Finger41" 1.585903 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger42" 0.849087 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger3" 3.471079 0.213264 -0.574066
\tforceboneposrot "ValveBiped.Bip01_L_Finger31" 1.897533 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger32" 1.014454 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger2" 3.750082 0.114767 0.430058
\tforceboneposrot "ValveBiped.Bip01_L_Finger21" 2.258186 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger22" 1.210384 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger1" 3.868294 -0.166636 1.490141
\tforceboneposrot "ValveBiped.Bip01_L_Finger11" 1.786068 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger12" 1.044434 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger0" 1.121473 -1.351564 1.030998
\tforceboneposrot "ValveBiped.Bip01_L_Finger01" 1.928116 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger02" 1.285145 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Calf" 19.263105 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Foot" 17.589100 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Toe0" 6.240662 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger4" 3.147156 0.000065 1.551354
\tforceboneposrot "ValveBiped.Bip01_R_Finger41" 1.585903 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger42" 0.849087 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger3" 3.471100 0.211189 0.574833
\tforceboneposrot "ValveBiped.Bip01_R_Finger31" 1.897533 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger32" 1.014446 0.000003 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger2" 3.750099 0.116322 -0.429641
\tforceboneposrot "ValveBiped.Bip01_R_Finger21" 2.258183 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger22" 1.210392 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger1" 3.868322 -0.161243 -1.490733
\tforceboneposrot "ValveBiped.Bip01_R_Finger11" 1.786068 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger12" 1.044445 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger0" 1.121502 -1.347836 -1.035880
\tforceboneposrot "ValveBiped.Bip01_R_Finger01" 1.928122 0.000000 -0.000002
\tforceboneposrot "ValveBiped.Bip01_R_Finger02" 1.285141 0.000000 -0.000002
\tforceboneposrot "ValveBiped.L_weapon_bone" 3.348999 -1.371000 0.725000
\tforceboneposrot "ValveBiped.weapon_bone" 2.856895 -1.536201 -0.973800
\tforceboneposrot "ValveBiped.weapon_bolt_l" -0.000002 0.000000 0.000001'''
    ellisBones = '''\tforceboneposrot "ValveBiped.Bip01_Pelvis" 0.000000 0.493518 36.593395
\tforceboneposrot "ValveBiped.Bip01_Spine" 0.000000 3.861988 -0.017122
\tforceboneposrot "ValveBiped.Bip01_Spine1" 3.816021 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine2" 3.531826 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine4" 5.444355 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Clavicle" 3.882442 1.393292 1.432500
\tforceboneposrot "ValveBiped.Bip01_L_UpperArm" 5.259529 0.000000 0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Forearm" 10.416563 0.000000 0.000004
\tforceboneposrot "ValveBiped.Bip01_R_Clavicle" 3.882442 1.393294 -1.432500
\tforceboneposrot "ValveBiped.Bip01_R_UpperArm" 5.259525 0.000004 0.000001
\tforceboneposrot "ValveBiped.Bip01_R_Forearm" 10.416565 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Hand" 9.955210 -0.000003 0.000015
\tforceboneposrot "ValveBiped.Bip01_R_Thigh" -3.462504 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Neck1" 5.111973 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Head1" 4.261036 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Hand" 9.955227 -0.000006 -0.000027
\tforceboneposrot "ValveBiped.Bip01_L_Thigh" 3.462504 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Calf" 17.520250 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Calf" 17.520247 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Foot" 15.997702 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger3" 3.157032 0.193977 -0.522126
\tforceboneposrot "ValveBiped.Bip01_L_Finger31" 1.725855 -0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger2" 3.410793 0.104385 0.391149
\tforceboneposrot "ValveBiped.Bip01_R_Finger0" 1.020031 -1.225887 -0.942158
\tforceboneposrot "ValveBiped.Bip01_L_Finger4" 2.862398 0.005165 -1.410984
\tforceboneposrot "ValveBiped.Bip01_L_Finger41" 1.442411 -0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger1" 3.518329 -0.146660 -1.355857
\tforceboneposrot "ValveBiped.Bip01_R_Finger2" 3.410807 0.105797 -0.390768
\tforceboneposrot "ValveBiped.Bip01_L_Finger0" 1.020010 -1.229275 0.937716
\tforceboneposrot "ValveBiped.Bip01_R_Finger3" 3.157049 0.192078 0.522824
\tforceboneposrot "ValveBiped.Bip01_R_Finger31" 1.725857 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Foot" 15.997698 0.000000 -0.000001
\tforceboneposrot "ValveBiped.Bip01_R_Toe0" 5.676029 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Toe0" 5.676031 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger1" 3.518309 -0.151562 1.355319
\tforceboneposrot "ValveBiped.Bip01_R_Finger4" 2.862411 0.000065 1.410994
\tforceboneposrot "ValveBiped.Bip01_R_Finger41" 1.442413 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger42" 0.772266 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger32" 0.922668 -0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger42" 0.772266 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger32" 0.922665 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger11" 1.624466 0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger21" 2.053873 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger01" 1.753672 -0.000001 -0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Finger11" 1.624472 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger01" 1.753671 -0.000002 0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Finger21" 2.053879 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger22" 1.100880 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger02" 1.168861 0.000001 -0.000004
\tforceboneposrot "ValveBiped.Bip01_R_Finger12" 0.949944 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger22" 1.100868 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger02" 1.168865 0.000000 0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Finger12" 0.949947 0.000004 0.000000
\tforceboneposrot "ValveBiped.L_weapon_bone" 3.349000 -1.371002 0.724999
\tforceboneposrot "ValveBiped.weapon_bone" 2.856895 -1.536201 -0.973799
\tforceboneposrot "ValveBiped.forward" 2.000000 -3.000000 0.000000
\tforceboneposrot "ValveBiped.weapon_bolt_l" -0.000002 0.000000 0.000000'''
    billBones = '''\tforceboneposrot "ValveBiped.Bip01_Pelvis" 0.000000 0.516773 38.317692
\tforceboneposrot "ValveBiped.Bip01_L_Thigh" 3.625659 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Calf" 18.345819 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Foot" 16.751528 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Toe0" 5.943489 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Thigh" -3.625659 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Calf" 18.345812 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Foot" 16.751524 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Toe0" 5.943490 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine" 0.000000 4.043964 -0.017929
\tforceboneposrot "ValveBiped.Bip01_Spine1" 3.995838 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine2" 3.698242 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine4" 5.700890 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Neck1" 5.352852 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Head1" 4.461819 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Clavicle" 4.065388 1.458945 1.500000
\tforceboneposrot "ValveBiped.Bip01_L_UpperArm" 5.507357 0.000004 -0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Forearm" 10.907398 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Hand" 10.424324 -0.000008 -0.000027
\tforceboneposrot "ValveBiped.Bip01_L_Finger4" 2.997274 0.005409 -1.477472
\tforceboneposrot "ValveBiped.Bip01_L_Finger41" 1.510382 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger42" 0.808655 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger3" 3.305792 0.203112 -0.546730
\tforceboneposrot "ValveBiped.Bip01_L_Finger31" 1.807182 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger32" 0.966137 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger2" 3.571512 0.109303 0.409580
\tforceboneposrot "ValveBiped.Bip01_L_Finger21" 2.150654 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger22" 1.152748 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger1" 3.684092 -0.158705 1.419183
\tforceboneposrot "ValveBiped.Bip01_L_Finger11" 1.701014 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger12" 0.994705 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger0" 1.068069 -1.287201 0.981905
\tforceboneposrot "ValveBiped.Bip01_L_Finger01" 1.836304 -0.000002 -0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Finger02" 1.223948 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Clavicle" 4.065392 1.458946 -1.500000
\tforceboneposrot "ValveBiped.Bip01_R_UpperArm" 5.507360 0.000008 -0.000001
\tforceboneposrot "ValveBiped.Bip01_R_Forearm" 10.907398 0.000000 0.000004
\tforceboneposrot "ValveBiped.Bip01_R_Hand" 10.424301 -0.000005 0.000019
\tforceboneposrot "ValveBiped.Bip01_R_Finger4" 2.997293 0.000065 1.477481
\tforceboneposrot "ValveBiped.Bip01_R_Finger41" 1.510378 -0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger42" 0.808655 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger3" 3.305817 0.201134 0.547461
\tforceboneposrot "ValveBiped.Bip01_R_Finger31" 1.807175 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger32" 0.966141 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger2" 3.571524 0.110786 -0.409182
\tforceboneposrot "ValveBiped.Bip01_R_Finger21" 2.150656 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger22" 1.152752 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger1" 3.684113 -0.153563 -1.419748
\tforceboneposrot "ValveBiped.Bip01_R_Finger11" 1.701017 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger12" 0.994705 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger0" 1.068094 -1.283653 -0.986553
\tforceboneposrot "ValveBiped.Bip01_R_Finger01" 1.836306 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger02" 1.223946 0.000000 0.000002
\tforceboneposrot "ValveBiped.L_weapon_bone" 2.856897 -1.536201 -0.973800
\tforceboneposrot "ValveBiped.weapon_bone" 2.856895 -1.536198 -0.973800
\tforceboneposrot "ValveBiped.weapon_bolt_l" 0.000000 0.000000 0.000001'''
    zoeyBones = '''\tforceboneposrot "ValveBiped.Bip01_Pelvis" pos -1.442119 0 35.350025
\tforceboneposrot "ValveBiped.Bip01_L_Thigh" pos 3.455587 0 0
\tforceboneposrot "ValveBiped.Bip01_L_Calf" pos 16.572346 0 0
\tforceboneposrot "ValveBiped.Bip01_L_Foot" pos 16.265829 0 0
\tforceboneposrot "ValveBiped.Bip01_L_Toe0" pos 5.046457 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Thigh" pos -3.455587 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Calf" pos 16.572346 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Foot" pos 16.265831 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Toe0" pos 5.046457 0 0
\tforceboneposrot "ValveBiped.Bip01_Spine" pos 0 3.703728 0.293189
\tforceboneposrot "ValveBiped.Bip01_Spine1" pos 3.307846 0 0
\tforceboneposrot "ValveBiped.Bip01_Spine2" pos 3.297962 0 0
\tforceboneposrot "ValveBiped.Bip01_Spine4" pos 6.040985 0 0
\tforceboneposrot "ValveBiped.Bip01_Neck1" pos 5.065758 0 0
\tforceboneposrot "ValveBiped.Bip01_Head1" pos 3.993755 0 0
\tforceboneposrot "ValveBiped.Bip01_L_Clavicle" pos 3.815876 1.385489 1.5
\tforceboneposrot "ValveBiped.Bip01_L_UpperArm" pos 4.327093 0.000004 0
\tforceboneposrot "ValveBiped.Bip01_L_Forearm" pos 11.105114 0 0
\tforceboneposrot "ValveBiped.Bip01_L_Hand" pos 9.862099 -0.000011 -0.000031
\tforceboneposrot "ValveBiped.Bip01_L_Finger4" pos 2.641094 0.214619 -1.073586
\tforceboneposrot "ValveBiped.Bip01_L_Finger41" pos 1.361605 -0.000002 0
\tforceboneposrot "ValveBiped.Bip01_L_Finger42" pos 0.779602 0.000002 0
\tforceboneposrot "ValveBiped.Bip01_L_Finger3" pos 2.908712 0.221762 -0.431868
\tforceboneposrot "ValveBiped.Bip01_L_Finger31" pos 1.597527 0.000001 0
\tforceboneposrot "ValveBiped.Bip01_L_Finger32" pos 0.91268 0.000001 0
\tforceboneposrot "ValveBiped.Bip01_L_Finger2" pos 3.26545 0.050007 0.415744
\tforceboneposrot "ValveBiped.Bip01_L_Finger21" pos 1.86047 0 0
\tforceboneposrot "ValveBiped.Bip01_L_Finger22" pos 1.061481 -0.000001 0
\tforceboneposrot "ValveBiped.Bip01_L_Finger1" pos 3.340382 -0.242393 1.285012
\tforceboneposrot "ValveBiped.Bip01_L_Finger11" pos 1.550753 0.000001 0
\tforceboneposrot "ValveBiped.Bip01_L_Finger12" pos 0.904888 0.000001 0
\tforceboneposrot "ValveBiped.Bip01_L_Finger0" pos 1.219385 -1.06386 0.837143
\tforceboneposrot "ValveBiped.Bip01_L_Finger01" pos 1.496971 -0.000002 -0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Finger02" pos 1.100086 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Clavicle" pos 3.815876 1.385489 -1.5
\tforceboneposrot "ValveBiped.Bip01_R_UpperArm" pos 4.327089 -0.000004 0
\tforceboneposrot "ValveBiped.Bip01_R_Forearm" pos 11.105106 0 0.000004
\tforceboneposrot "ValveBiped.Bip01_R_Hand" pos 9.86208 -0.000007 0.000017
\tforceboneposrot "ValveBiped.Bip01_R_Finger4" pos 2.641111 0.211586 1.074188
\tforceboneposrot "ValveBiped.Bip01_R_Finger41" pos 1.361601 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger42" pos 0.779604 0.000001 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger3" pos 2.90873 0.220541 0.432493
\tforceboneposrot "ValveBiped.Bip01_R_Finger31" pos 1.597527 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger32" pos 0.912678 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger2" pos 3.265471 0.051184 -0.4156
\tforceboneposrot "ValveBiped.Bip01_R_Finger21" pos 1.86047 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger22" pos 1.061485 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger1" pos 3.340403 -0.238762 -1.285691
\tforceboneposrot "ValveBiped.Bip01_R_Finger11" pos 1.550755 0 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger12" pos 0.904886 0.000001 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger0" pos 1.21941 -1.061498 -0.840143
\tforceboneposrot "ValveBiped.Bip01_R_Finger01" pos 1.496971 0.000002 0
\tforceboneposrot "ValveBiped.Bip01_R_Finger02" pos 1.100088 0 0
\tforceboneposrot "ValveBiped.weapon_bone" pos 2.2 0.636175 3.77378
\tforceboneposrot "ValveBiped.L_weapon_bone" pos 2.856899 -1.536201 -0.9738
\tforceboneposrot "ValveBiped.weapon_bolt_l" pos 0 -0.000002 0'''
    louisBones = '''\tforceboneposrot "ValveBiped.Bip01_Pelvis" 0.000000 0.542624 40.233574
\tforceboneposrot "ValveBiped.Bip01_L_Thigh" 3.806942 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Calf" 19.263102 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Foot" 17.589098 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Toe0" 6.240661 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Thigh" -3.806942 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Calf" 19.263102 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Foot" 17.589098 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Toe0" 6.240660 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine" 0.000000 4.246162 -0.018825
\tforceboneposrot "ValveBiped.Bip01_Spine1" 4.195629 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine2" 3.883152 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine4" 5.985935 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Neck1" 5.620495 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_Head1" 4.684906 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Clavicle" 4.268654 1.531893 1.575000
\tforceboneposrot "ValveBiped.Bip01_L_UpperArm" 5.782731 0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Forearm" 11.452770 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Hand" 10.945538 -0.000009 -0.000034
\tforceboneposrot "ValveBiped.Bip01_L_Finger4" 3.147137 0.005678 -1.551345
\tforceboneposrot "ValveBiped.Bip01_L_Finger41" 1.585899 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger42" 0.849091 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger3" 3.471081 0.213266 -0.574066
\tforceboneposrot "ValveBiped.Bip01_L_Finger31" 1.897533 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger32" 1.014450 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger2" 3.750084 0.114767 0.430059
\tforceboneposrot "ValveBiped.Bip01_L_Finger21" 2.258194 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger22" 1.210384 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger1" 3.868298 -0.166639 1.490142
\tforceboneposrot "ValveBiped.Bip01_L_Finger11" 1.786068 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger12" 1.044441 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger0" 1.121475 -1.351564 1.030999
\tforceboneposrot "ValveBiped.Bip01_L_Finger01" 1.928118 0.000000 0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Finger02" 1.285141 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Clavicle" 4.268654 1.531894 -1.575000
\tforceboneposrot "ValveBiped.Bip01_R_UpperArm" 5.782726 0.000000 0.000001
\tforceboneposrot "ValveBiped.Bip01_R_Forearm" 11.452770 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Hand" 10.945513 -0.000004 0.000015
\tforceboneposrot "ValveBiped.Bip01_R_Finger4" 3.147154 0.000071 1.551354
\tforceboneposrot "ValveBiped.Bip01_R_Finger41" 1.585907 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger42" 0.849087 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger3" 3.471100 0.211191 0.574833
\tforceboneposrot "ValveBiped.Bip01_R_Finger31" 1.897533 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger32" 1.014446 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger2" 3.750103 0.116323 -0.429640
\tforceboneposrot "ValveBiped.Bip01_R_Finger21" 2.258190 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger22" 1.210388 -0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger1" 3.868322 -0.161243 -1.490733
\tforceboneposrot "ValveBiped.Bip01_R_Finger11" 1.786064 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger12" 1.044445 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger0" 1.121500 -1.347836 -1.035881
\tforceboneposrot "ValveBiped.Bip01_R_Finger01" 1.928120 0.000000 -0.000002
\tforceboneposrot "ValveBiped.Bip01_R_Finger02" 1.285141 0.000000 0.000000
\tforceboneposrot "ValveBiped.L_weapon_bone" 3.349003 -1.371000 0.725001
\tforceboneposrot "ValveBiped.weapon_bone" 2.856899 -1.536200 -0.973800
\tforceboneposrot "ValveBiped.weapon_bolt_l" 0.000000 0.000000 0.000001'''
    francisBones = '''\tforceboneposrot "ValveBiped.Bip01_Pelvis" 0.000000 0.542612 40.233574
\tforceboneposrot "ValveBiped.Bip01_L_Thigh" 3.806942 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Calf" 19.263105 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Foot" 17.589100 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Toe0" 6.240662 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Thigh" -3.806942 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Calf" 19.263098 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Foot" 17.589096 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Toe0" 6.240662 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine" 0.000000 4.246162 -0.018825
\tforceboneposrot "ValveBiped.Bip01_Spine1" 4.195629 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine2" 3.883152 0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_Spine4" 5.985943 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_Neck1" 5.620499 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_Head1" 4.684906 0.000002 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Clavicle" 4.268658 1.531894 1.575000
\tforceboneposrot "ValveBiped.Bip01_L_UpperArm" 5.782729 -0.000008 0.000001
\tforceboneposrot "ValveBiped.Bip01_L_Forearm" 11.452765 0.000001 -0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Hand" 10.945532 -0.000006 -0.000031
\tforceboneposrot "ValveBiped.Bip01_L_Finger4" 3.147137 0.005676 -1.551344
\tforceboneposrot "ValveBiped.Bip01_L_Finger41" 1.585899 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger42" 0.849079 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger3" 3.471083 0.213272 -0.574067
\tforceboneposrot "ValveBiped.Bip01_L_Finger31" 1.897537 -0.000008 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger32" 1.014450 0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger2" 3.750084 0.114773 0.430058
\tforceboneposrot "ValveBiped.Bip01_L_Finger21" 2.258194 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger22" 1.210388 0.000008 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger1" 3.868299 -0.166634 1.490139
\tforceboneposrot "ValveBiped.Bip01_L_Finger11" 1.786062 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger12" 1.044445 -0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_L_Finger0" 1.121477 -1.351563 1.030997
\tforceboneposrot "ValveBiped.Bip01_L_Finger01" 1.928114 0.000000 -0.000004
\tforceboneposrot "ValveBiped.Bip01_L_Finger02" 1.285139 0.000000 0.000008
\tforceboneposrot "ValveBiped.Bip01_R_Clavicle" 4.268658 1.531896 -1.575000
\tforceboneposrot "ValveBiped.Bip01_R_UpperArm" 5.782726 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Forearm" 11.452768 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Hand" 10.945511 -0.000005 0.000015
\tforceboneposrot "ValveBiped.Bip01_R_Finger4" 3.147156 0.000069 1.551353
\tforceboneposrot "ValveBiped.Bip01_R_Finger41" 1.585901 -0.000008 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger42" 0.849083 0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger3" 3.471104 0.211185 0.574834
\tforceboneposrot "ValveBiped.Bip01_R_Finger31" 1.897535 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger32" 1.014454 0.000000 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger2" 3.750103 0.116325 -0.429640
\tforceboneposrot "ValveBiped.Bip01_R_Finger21" 2.258196 0.000008 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger22" 1.210384 0.000004 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger1" 3.868322 -0.161243 -1.490732
\tforceboneposrot "ValveBiped.Bip01_R_Finger11" 1.786062 -0.000008 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger12" 1.044445 0.000004 -0.000001
\tforceboneposrot "ValveBiped.Bip01_R_Finger0" 1.121500 -1.347832 -1.035882
\tforceboneposrot "ValveBiped.Bip01_R_Finger01" 1.928120 -0.000001 0.000000
\tforceboneposrot "ValveBiped.Bip01_R_Finger02" 1.285143 0.000000 0.000000
\tforceboneposrot "ValveBiped.weapon_bone" 2.856899 -1.536194 -0.973800
\tforceboneposrot "ValveBiped.L_weapon_bone" 3.349001 -1.370995 0.724999
\tforceboneposrot "ValveBiped.weapon_bolt_l" 0.000000 0.000000 0.000000'''

    nekoMDLProportionTrickSets = [nickBones, rochelleBones, coachBones, ellisBones, billBones, zoeyBones, louisBones, francisBones]
    # nekoMDLProportionTrickSets = [nickBones, rochelleBones, coachBones, ellisBones, zoeyBones, zoeyBones, zoeyBones, zoeyBones] # Почти все кости. Мне самому бы это уже надо, я Альву поскорее хочу портировать из GF2 в L4D2, а не сделав все кости, не могу воспользоваться программой, а значит даже уже сделанными костями Зой не могу воспользоваться. :3
    proportionTrick = nekoMDLProportionTrickSets[donorIdx]

    nekoMDLWorldTemplate = f'''// Generated by L4D2 Addon.Helper (NekoMDL Template)

$modelname "!/survivor_{charName}.mdl" // Comment this and uncomment modelname below when you'll finish testing the model in HLMV
//$modelname "survivors/survivor_{donorCodeName}.mdl"

$scale 1.00\t// This is for changing the size of your model in-game. Works only for NekoMDL as tested by me.
$Root "ValveBiped.Bip01_Pelvis"

$NekoModel "{charName}" {{
\t
\tstudio "{charName}_reference.dmx" // Change it in case you named .dmx different
\t
\teyeball righteye "ValveBiped.Bip01_Head1" -1.36981 -3.08 61.067 "eye_r" 1 4 "iris_unused" 1
\teyeball lefteye "ValveBiped.Bip01_Head1" 1.36981 -3.08 61.067 "eye_l" 1 -4 "iris_unused" 1
\t
\tmouth 0 "mouth" "ValveBiped.Bip01_Head1" 0 1 0
\t
\t$include "QCIs/bodyrules.qci" // Check if this file and folder does exist.
\t
\tflexpair browsad
\tflexpair browup
\tflexpair browangry
\tflexpair mouthA
\tflexpair mouthE
\tflexpair mouthO
\tflexpair mouthsmile
\tflexpair mouthsad
\tflex mouthsurprised
\tflex mouthbite
\tflexpair eyeblink
\t
\t$include "QCIs/facerules.qci" // Check if this file and folder does exist.
}}
$ProceduralBones "survivor_{charName.lower()}.vrd" // Change in case you named .vrd differently, or if you have one at all 
$scale 1.0
$Animation a_reference "{charName}_reference.dmx" {{ // Again, change it in case you named .dmx different
{proportionTrick}
}}

{commonBonesAndStuff}

$CDMaterials ""
$CDMaterials "{materialSubpath}/"

$PoseParameter "body_pitch" -90 90 loop 360
$PoseParameter "body_yaw" -90 90 loop 360
$PoseParameter "head_pitch" -90 90 loop 360
$PoseParameter "head_yaw" -90 90 loop 360

$IKChain "rhand" "ValveBiped.Bip01_R_Hand" knee 0.707 0.707 0
$IKChain "lhand" "ValveBiped.Bip01_L_Hand" knee 0.707 0.707 0
$IKChain "rfoot" "ValveBiped.Bip01_R_Foot" knee 0.707 -0.707 0
$IKChain "lfoot" "ValveBiped.Bip01_L_Foot" knee 0.707 -0.707 0
$IKChain "ikclip" "ValveBiped.weapon_bone_Clip" knee 0.707 -0.707 0

$IKAutoPlayLock "rfoot" 1 0.1
$IKAutoPlayLock "lfoot" 1 0.1

$include "QCIs/{donorName} Mod.qci" // In my example it is "...Declaresequences/Zoey's anims/Zoey Mod.qci", but I've simplified it for you

$Sequence proportions "{charName}_reference.dmx" subtract "a_reference" 0 autoplay delta // CHANGE THE NAME OF .dmx IF YOU NAMED IT DIFFERENTLY

$SurfaceProp "flesh"

$Contents "solid"

$IllumPosition 0 -0.861 33.401

$EyePosition 0 0 60

$MaxEyeDeflection 30

$ForcePhonemeCrossFade

$AmbientBoost

$MostlyOpaque

// Add your $jigglebone blocks below'''
    studioMDLWorldTemplate =f'''// Generated by L4D2 Addon.Helper (Standard StudioMDL Template)

$modelname "!/survivor_{charName}.mdl" // Comment this and uncomment modelname below when you'll finish testing the model in HLMV
//$modelname "survivors/survivor_{donorCodeName}.mdl"

$Model "{charName}" "{charName}_reference.dmx" {{ // Change it in case you named .dmx different
	
\teyeball righteye "ValveBiped.Bip01_Head1" -1.36981 -3.08 61.067 "eye_r" 1 4 "iris_unused" 1
\teyeball lefteye "ValveBiped.Bip01_Head1" 1.36981 -3.08 61.067 "eye_l" 1 -4 "iris_unused" 1

\tmouth 0 "mouth" "ValveBiped.Bip01_Head1" 0 1 0

\tflexpair browsad
\tflexpair browup
\tflexpair browangry
\tflexpair mouthA
\tflexpair mouthE
\tflexpair mouthO
\tflexpair mouthsmile
\tflexpair mouthsad
\tflex mouthsurprised
\tflex mouthbite
\tflexpair eyeblink

\tnoautodmxrules	
\t$include "QCIs/facerules.qci" // Check if this file and folder does exist.
\t$include "QCIs/bodyrules.qci" // Check if this file and folder does exist.
}}

$SurfaceProp "flesh"

$Contents "solid"

$IllumPosition 0 -0.861 33.401

$EyePosition 0 0 60

$MaxEyeDeflection 30

$ForcePhonemeCrossFade

$AmbientBoost

$MostlyOpaque

$CDMaterials ""
$CDMaterials "{materialSubpath}/"

{commonBonesAndStuff}

$ProceduralBones "survivor_{charName.lower()}.vrd" // Change in case you named .vrd differently, or if you have one at all 

// Add your $jigglebone blocks below

$PoseParameter "body_pitch" -90 90 loop 360
$PoseParameter "body_yaw" -90 90 loop 360
$PoseParameter "head_pitch" -90 90 loop 360
$PoseParameter "head_yaw" -90 90 loop 360

$IKChain "rhand" "ValveBiped.Bip01_R_Hand" knee 0.707 0.707 0
$IKChain "lhand" "ValveBiped.Bip01_L_Hand" knee 0.707 0.707 0
$IKChain "rfoot" "ValveBiped.Bip01_R_Foot" knee 0.707 -0.707 0
$IKChain "lfoot" "ValveBiped.Bip01_L_Foot" knee 0.707 -0.707 0
$IKChain "ikclip" "ValveBiped.weapon_bone_Clip" knee 0.707 -0.707 0

$IKAutoPlayLock "rfoot" 1 0.1
$IKAutoPlayLock "lfoot" 1 0.1

$include "QCIs/{donorName} Mod.qci" // In my example it is "...Declaresequences/Zoey's anims/Zoey Mod.qci", but I've simplified it for you

$sequence "proportions" {{ // In case of StudioMDL, you prepare proportion trick animation in Blender manually.
\t"anims/proportion_trick.dmx"
\tfps 30 loop
\tsubtract "proportions" 1
\tsnap
\tautoplay
\thidden
\trealtime
\tdelta
}}'''
    ViewTemplate = f'''// Generated by L4D2 Addon.Helper (Shared Viewmodel Template)

$ModelName "!/v_arms_{charName}.mdl"
//$ModelName "weapons/arms/v_arms_{donorCodeName}.mdl"

$BodyGroup "arms"
{{
\tstudio "v_arms_{charName}.dmx" // Change it in case you named .dmx different
}}

$SurfaceProp "default"

$Contents "solid"

$IllumPosition -0.075 1.027 30.768

$CDMaterials ""
$CDMaterials "{materialSubpath}/"

{viewmodelBonesAndStuff}

// Add your $jigglebone blocks below

$Sequence "idle" {{
\t"v_arms_{charName}.dmx" // Change it in case you named .dmx different
\tfadein 0.2
\tfadeout 0.2
\tfps 30
}}'''

    templates = {
        ("std", False): studioMDLWorldTemplate,
        ("nekomdl", False): nekoMDLWorldTemplate,
        ("std", True): ViewTemplate,
        ("nekomdl", True): ViewTemplate,
    }

    selectedTemplate = templates[(QCType, isViewmodel)]
    subDir = "Viewmodel" if isViewmodel else "Worldmodel"
    fileName = f"v_arms_{charName.lower()}_{donorCodeName}.qc" if isViewmodel else f"survivor_{charName.lower()}_{donorCodeName}.qc"

    outputPath = targetFolder / subDir / fileName
    outputPath.parent.mkdir(parents=True, exist_ok=True)
    outputPath.write_text(selectedTemplate, encoding="utf-8")
    QCIsPath = targetFolder / subDir / "QCIs"
    if not isViewmodel:
        QCIsPath.mkdir(parents=True, exist_ok=True)
    else:
        pass


    print(f"\n[SUCCESS] Template QC saved to: {outputPath}")
    pauseAndClear("mod menu")

def runVtfCmd(
    pngPath: Path,
    outDir: Path,
    fmt: str,
    clampSize: int | None = None,
    exactSize: tuple[int, int] | None = None,
    isNormal: bool = False,
    isNoMip: bool = False,
    isSrgb: bool = False,
):
    cmd = [
        str(VTFCMD_PATH),
        "-file", str(pngPath),
        "-output", str(outDir),
        "-format", fmt,
        "-alphaformat", fmt,
        "-silent",
    ]
    if isSrgb:
        cmd.append("-srgb")
    if exactSize:
        w, h = exactSize
        cmd.extend(["-resize", "-rmethod", "BIGGEST", "-rwidth", str(w), "-rheight", str(h)])
    elif clampSize:
        cmd.extend(["-resize", "-rclampwidth", str(clampSize), "-rclampheight", str(clampSize)])
    if isNormal:
        cmd.extend(["-flag", "NORMAL"])
    if isNoMip:
        cmd.extend(["-nomipmaps", "-flag", "NOMIP", "-flag", "NOLOD", "-flag", "CLAMPS", "-flag", "CLAMPT"])

    subprocess.run(cmd, check=True)

def PNGVTF():
    global materialSubpath
    if not VTFCMD_PATH or not VTFCMD_PATH.exists():
        print("[ERROR] VTFCMDPath is not configured or VTFCmd.exe not found. Check config.json.")
        pauseAndClear("mod menu")
        return

    charClean, replaceClean, isEveryone = getProjectInfo()
    srcDir = MODS_PATH / folderName / "Textures"
    if not srcDir.exists():
        print(f"[ERROR] Folder 'Textures' not found in {folderName}.")
        pauseAndClear("mod menu")
        return

    pngFiles = [p for p in srcDir.iterdir() if p.is_file() and p.suffix.lower() == ".png"]
    if not pngFiles:
        print("[INFO] No .png files found in Textures folder.")
        pauseAndClear("mod menu")
        return

    if not materialSubpath:
        materialSubpath = askMaterialSubpath(charClean)

    innerName = f"{charClean}Materials" if isEveryone else f"{charClean}{replaceClean}"
    targetFolder = MODS_PATH / f"{charClean}_{replaceClean}" / innerName / "materials" / Path(materialSubpath)
    targetFolder.mkdir(parents=True, exist_ok=True)

    diffuseCount = sum(1 for p in pngFiles if p.stem.lower().endswith("_d"))
    isHeavy = diffuseCount >= 6

    baseSize = 1024 if isHeavy else 2048
    expSize = 512 if isHeavy else 1024
    normFmt = "DXT5" if isHeavy else "RGBA8888"

    print(f"[INFO] Detected {diffuseCount} material(s) -> {'Heavy (6+)' if isHeavy else 'Light (<=5)'} preset (Base: {baseSize}px, Normals: {normFmt})\n")

    for png in pngFiles:
        stemLower = png.stem.lower()
        try:
            if stemLower == "shader":
                runVtfCmd(png, targetFolder, fmt="RGB888", isNoMip=True, isSrgb=True)
            elif stemLower.endswith("_n"):
                runVtfCmd(png, targetFolder, fmt=normFmt, clampSize=baseSize, isNormal=True)
            elif stemLower.endswith("_e"):
                runVtfCmd(png, targetFolder, fmt="DXT5", clampSize=expSize)
            else:
                runVtfCmd(png, targetFolder, fmt="DXT5", clampSize=baseSize, isSrgb=True)
            print(f"[SUCCESS] Converted: {png.stem}.vtf")
        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Failed to convert {png.name}: {e}")

    pauseAndClear("mod menu")

HUD_SPECS = {
    "Incap": {"size": (256, 128)},
    "Lobby": {"size": (128, 128)},
    "Panel": {"size": (128, 128)},
}

def getHudOutName(baseName: str, codes: dict) -> str:
    if baseName == "Lobby":
        return codes["lobby"]
    if baseName == "Incap":
        return f"s_panel_{codes['world']}_incap.vtf"
    return f"s_panel_{codes['world']}.vtf"

def findHudFile(hudDir: Path, stemName: str, ext: str):
    for file in hudDir.iterdir():
        if file.is_file() and file.stem.lower() == stemName.lower() and file.suffix.lower() == ext:
            return file
    return None

def HUDVTF():
    charClean, replaceClean, isEveryone = getProjectInfo()
    hudDir = MODS_PATH / folderName / "HUD"

    if not hudDir.exists():
        print(f"[ERROR] HUD folder not found in {folderName}.")
        pauseAndClear("mod menu")
        return

    if isEveryone:
        targets = list(SURVIVORS_DATA.items())
    else:
        match = next(
            ((name, codes) for name, codes in SURVIVORS_DATA.items() if name.lower() == replaceClean.lower()),
            None,
        )
        if not match:
            print(f"[ERROR] Unknown survivor: {replaceClean}")
            pauseAndClear("mod menu")
            return
        targets = [match]

    for baseName, spec in HUD_SPECS.items():
        vtfFile = findHudFile(hudDir, baseName, ".vtf")
        pngFile = findHudFile(hudDir, baseName, ".png")

        if not vtfFile and pngFile:
            if not VTFCMD_PATH or not VTFCMD_PATH.exists():
                print(f"[WARNING] Found {pngFile.name}, but VTFCmd.exe is not configured.")
                continue
            try:
                runVtfCmd(pngFile, hudDir, fmt="DXT5", exactSize=spec["size"], isNoMip=True, isSrgb=True)
            except subprocess.CalledProcessError as e:
                print(f"[ERROR] Failed to convert {pngFile.name}: {e}")
                continue

            vtfFile = findHudFile(hudDir, baseName, ".vtf")

        if not vtfFile:
            print(f"[WARNING] {baseName}.vtf / {baseName}.png not found, skipping.")
            continue

        for survivorName, codes in targets:
            vguiDir = MODS_PATH / folderName / f"{charClean}{survivorName}" / "materials" / "vgui"
            vguiDir.mkdir(parents=True, exist_ok=True)
            outName = getHudOutName(baseName, codes)
            shutil.copy2(vtfFile, vguiDir / outName)
            print(f"[SUCCESS] {vtfFile.name} -> {charClean}{survivorName}/materials/vgui/{outName}")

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
    if not folderName:
        return

    _, _, isEveryone = getProjectInfo()

    innerName = f"{charName}{replaceName}"
    if isEveryone == True:
        innerFolder = MODS_PATH / folderName / "HUD"
    else: innerFolder = MODS_PATH / folderName / innerName

    if not innerFolder.exists():
        print(f"Have you created folders for {folderName}?")
        pauseAndClear("menu")
        return

    while folderName:
        print(f"""        ========================================
        
         Mod Workspace: {folderName}
        
        ========================================
        
         [ QC & Models ]
          1. Generate QC template
          2. Modify QC for "Everyone"
          3. Compile all models
        
         [ Materials & HUD ]
          4. Generate VMT materials
          5. Convert images to textures (PNG -> VTF)
          6. Convert & sort HUD icons (PNG -> VTF)
        
         [ Packaging & Game ]
          7. Compile to VPK (and install)
          8. Clean project VPKs from addons
        
         [ Project ]
          9. Mod Selector
          0. Back to Main Menu
          
        ========================================""")

        menuChoice = input("> ").strip()
        clearConsole()

        actions = {
            "1": autoGenQC,
            "2": autoEditQC,
            "3": compileModels,
            "4": autoGenVMT,
            "5": PNGVTF,
            "6": HUDVTF,
            "7": compileVPK,
            "8": clearAddons,
            "9": modSelector
        }

        if menuChoice in actions:
            actions[menuChoice]()
        elif menuChoice == "0":
            print("Returning...")
            time.sleep(1)
            clearConsole()
            return
        else:
            print("[WARNING] Invalid choice. Try again. :3c\n")

def modSelector():
    global folderName, charName, replaceName, charNameDisplay, materialSubpath

    if not MODS_PATH.exists():
        print("[ERROR] Source mods files folder can't be found.")
        return

    validTargets = {s.lower() for s in SURVIVORS_DATA} | {"everyone"}
    subDirs = sorted(
        d.name for d in MODS_PATH.iterdir()
        if d.is_dir() and "_" in d.name and d.name.split("_", 1)[1].replace(" ", "").lower() in validTargets
    )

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
    materialSubpath = None

    addonInfoFiles = list((MODS_PATH / folderName).rglob("addoninfo.txt"))
    if addonInfoFiles:
        text = addonInfoFiles[0].read_text(encoding="utf-8", errors="ignore")
        for line in text.splitlines():
            if "addontitle" in line.lower():
                parts = line.split('"')
                if len(parts) >= 4:
                    fullTitle = parts[3].strip()
                    # Отрезаем " as Nick" или " Shared Materials"
                    for suffix in [" Shared Materials"] + [f" as {s}" for s in SURVIVORS_DATA]:
                        if fullTitle.endswith(suffix):
                            charNameDisplay = fullTitle[:-len(suffix)].strip()
                            break
                break

    pauseAndClear("mod menu")

if __name__ == "__main__":
    main()
