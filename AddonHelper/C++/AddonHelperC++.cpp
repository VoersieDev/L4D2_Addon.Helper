#include <iostream>
#include <limits>
#include <string>
#include <filesystem>
#include <fstream>
#include <format>
#include <cstdlib>
#include <chrono>
#include <thread>
#include <map>
#include <set>
#include <algorithm>
#include <cctype>
#include <array>
#include <unordered_map>
#include "json.hpp"

using namespace std::chrono_literals;
using json = nlohmann::json;
namespace fs = std::filesystem;
struct ModState
{
    bool isEveryone = false;
    bool coolWorkFurther = false;
    std::string charName = "";
    std::string replaceName = "";
    std::string folderName = "";
    std::string materialsRelative = "";

    fs::path MODS_PATH;
    fs::path L4D2_PATH;
    fs::path L4D2ADDONS_PATH;
    fs::path VPK_PATH;
    fs::path STUDIOMDL_PATH;
    fs::path VTFCMD_PATH;
    std::string AUTHOR = "default";
    std::string COMPILER = "studiomdl.exe";
};
struct SurvivorInfo
{
    std::string world;
    std::string view;
    std::string lobby;
};
std::unordered_map<std::string, SurvivorInfo> SURVIVORS_DATA = {
    {"Nick", {"gambler", "gambler_new", "s_panel_lobby_gambler.vtf"}},
    {"Rochelle", {"producer", "producer_new", "s_panel_lobby_producer.vtf"}},
    {"Coach", {"coach", "coach_new", "s_panel_lobby_coach.vtf"}},
    {"Ellis", {"mechanic", "mechanic_new", "s_panel_lobby_mechanic.vtf"}},
    {"Bill", {"namvet", "bill", "select_bill.vtf"}},
    {"Zoey", {"teenangst", "zoey", "select_zoey.vtf"}},
    {"Louis", {"manager", "louis", "select_louis.vtf"}},
    {"Francis", {"biker", "francis", "select_francis.vtf"}}
};
std::unordered_map<std::string, std::pair<int, int>> HUD_SPECS = {
    {"Incap", {256, 128}},
    {"Lobby", {256, 256}},
    {"Panel", {128, 128}}
};


/* Буду СТАРАТЬСЯ(ключевое слово, lol) поддерживать порядок объявлений функций как тут. 
То есть, в самом файле lookUp не будет раньше clearConsole */
std::string toLower(std::string str);
void clearConsole();
void backToMenu(bool menuType);
void voersieInputEmpty(std::string_view prompt, std::string& parameter);
void voersieCreateFolder(fs::path parameter);
void ensureNames(ModState& state);
void generateAddonInfo(const fs::path& targetDir, ModState& state);
void askMaterialSubpath(ModState& state);
void lookUp();
void createFolders(ModState& state);
void changeNames(ModState& state, bool ensureOrNot);
// Функции второго меню
void modMenu(ModState& state);
void modSelector(ModState& state);

bool loadConfig(ModState& state, const fs::path& configFile="config.json")
{
    std::cout << "[INFO] Loading configuration from " << configFile << "...\n";

    json defaultConfig = {
        {"modsPath", "C:/Users/{username}/Documents/L4D2_Mods"},
        {"L4D2Path", "C:/Program Files (x86)/Steam/steamapps/common/Left 4 Dead 2"},
        {"Author", "default"},
        {"YourStudioMDL", "studiomdl.exe"},
        {"VTFCMDPath", ""}
    };

    if (!fs::exists(configFile)) {
        std::cout << "[WARNING] Configuration file not found: " << configFile << " Creating default config...\n";
        std::ofstream file(configFile);
        if ((file.is_open())) {
            file << defaultConfig.dump(4);
            std::cout << "[INFO] Please configure " << configFile << " and RESTART the script.\n";
        } else {
            std::cout << "[ERROR] Failed to create default config.json file.\n";
        }
        return false;
    }

    try {
        std::ifstream config(configFile);
        json configData = json::parse(config);

        for (auto& [key, val] : defaultConfig.items()) {
            if (!configData.contains(key)) {
                std::cout << "[ERROR] Missing required key in config.json: '" << key << "'\n";
                return false;
            }
        }

        state.MODS_PATH = configData["modsPath"].get<std::string>();
        state.L4D2_PATH = configData["L4D2Path"].get<std::string>();
        state.VTFCMD_PATH = configData["VTFCMDPath"].get<std::string>();
        state.VPK_PATH = state.MODS_PATH / "bin" / "vpk.exe";
        state.L4D2ADDONS_PATH = state.L4D2_PATH / "left4dead2" / "addons";
        state.AUTHOR = configData["Author"].get<std::string>();
        state.COMPILER = configData["YourStudioMDL"].get<std::string>();
        state.STUDIOMDL_PATH = state.L4D2_PATH / "bin" / state.COMPILER;
        std::cout << "[SUCCESS] Configuration loaded successfully.\n";
        return true;
    } catch (const json::parse_error& e) {
        std::cout << "[ERROR] JSON syntax error: " << e.what() << "\n";
        return false;
    } catch (const std::exception& e) {
        std::cout << "[ERROR] Unexpected configuration error: " << e.what() << "\n";
        return false;
    }
}

int main()
{
    clearConsole();
    ModState state;
    loadConfig(state, "config.json");
    if (!loadConfig) {
        std::cout << "[ERROR] Configuration file was not loaded. Read the error above.\n";
        return 1;
    }

    while(true) { // Попытка сделать While True:

        // Типа логотип

        std::cout << R"(        ========================================        
              __ _     _                          
         /(_//  )_)   /_| _/_/     )__/_ /  _ _ 
        (__//(_//____(  |(/(/()/)./  /(-(/)(-/  
                                        /       )";

        // Само меню. Я ебал, почему C++ длиннее. 💀

        std::cout << R"(
        ========================================
        
         [ Project and Misc. ]
          1. View look-up
          2. Create folders
          3. Change character names
        
         [ Menus ]
          4. Mod workspace menu
          0. Quit
        
        ========================================)";

        /*  Баловство с проверками и условиями. Вполне могло сработать,
            Правда тогда я написал folderName == "" {} else { вывод }, что было неправильно */

        if (!state.folderName.empty()) {
            std::cout << std::format(R"(

        Main Menu: {}
        
        ========================================
        
> )", state.folderName);
        } else {
            std::cout << "\n\n> ";
        }

        std::string menuChoice;
        std::getline(std::cin, menuChoice);

        // Надо укоротить через что-то на вроде матрицы или словаря

        if (menuChoice == "1") {
            clearConsole();
            lookUp();
        } else if (menuChoice == "0") {
            clearConsole();
            std::cout << "Bye-bye!";
            std::this_thread::sleep_for(1s);
            clearConsole();
            return 0;
        } else if (menuChoice == "2") {
            clearConsole();
            createFolders(state);
        } else if (menuChoice == "3") {
            clearConsole();
            changeNames(state, false);
        } else if (menuChoice == "4") {
            clearConsole();
            modMenu(state);
        } else {
            clearConsole();
            std::cout << "Something is wrong. Try again.";
            backToMenu(true);
        }
    }
}

// Все-все-все вспомогательные укоротители и функции. Даже мой собственный input, который сделан В ДУХЕ Python. :3
/* Поделил их на главные и второстепенные. 
Главные используются везде где только можно и нельзя. 
Второстепенные - только в определённом кругу функций. */
std::string toLower(std::string str)
{
    std::transform(str.begin(), str.end(), str.begin(), [](unsigned char c) {
        return std::tolower(c);
    });
    return str;
}
void clearConsole()
{
    #ifdef _WIN32
        system("cls");
    #else
        system("clear");
    #endif
}
void backToMenu(bool menuType)
{
    std::string enter;
    std::cout << "\n\nPress Enter to continue";
    std::getline(std::cin, enter);
    clearConsole();
    if (menuType == true) {
        std::cout << "Return to menu...\n";
    } else {
        std::cout << "Return to mod menu...\n";
    }
    std::this_thread::sleep_for(1s);
    clearConsole();
}
void voersieInputEmpty(std::string_view prompt, std::string& parameter)
{
    std::cout << prompt;
    std::getline(std::cin, parameter);
    std::erase(parameter, ' ');
}
void voersieCreateFolder(fs::path parameter)
{
    fs::create_directories(parameter);
    if (fs::exists(parameter)) {
        std::cout << "[DEBUG] Folder " << parameter << " was created.\n";
    } else {
        std::cout << "[DEBUG] Folder " << parameter << " wasn't created for some reason. Yo, Voersie, check the code\n";
    }
}
// Второстепенные для главных функций
void ensureNames(ModState& state)
{
    if (state.charName.empty() || state.replaceName.empty() || state.folderName.empty()) {
        changeNames(state, true);
    }
}
void generateAddonInfo(const fs::path& targetDir, ModState& state)
{
    fs::path path = targetDir / "addoninfo.txt";

    std::string content = std::format(R"("Addoninfo"
{{
    addonSteamAppID         550
    addontitle "{} as {}" 
    addonversion 1.0
    addontagline "survivors"
    addonauthorSteamID ""
    addonDescription "{} replaces {}. Created by {}"
    addonauthor "{}"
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
}})", state.charName, state.replaceName, state.charName, state.replaceName, state.AUTHOR, state.AUTHOR);

    std::ofstream file(path); // Обозначение и создание самого файла
    if (file.is_open()) { // Если можно записать - пишем
        file << content;
        std::cout << R"([SUCCESS] File "addoninfo.txt" was created)" << "\n";
    } else { // Тут и так понятно
        std::cout << R"([ERROR] File "addoninfo.txt" wasn't created)" << "\n";
    }
    backToMenu(true);
}
void askMaterialSubpath(ModState& state)
{
    voersieInputEmpty("Enter the path where you wish your materials would be\n(e.g. Author228/Mario/Skin1 or VoersieDEV/GirlsFrontline2Exilium/Alva/SSR01)\n\n> ", state.materialsRelative);

    if (!state.materialsRelative.empty()) {
        std::replace(state.materialsRelative.begin(), state.materialsRelative.end(), '\\', '/');

        while (!state.materialsRelative.empty() && state.materialsRelative.front() == '/') {
            state.materialsRelative.erase(0, 1);
        }
        std::string prefix = "materials/";
        if (toLower(state.materialsRelative).starts_with(prefix)) {
            state.materialsRelative.erase(0, prefix.length());
        }
        while (!state.materialsRelative.empty() && state.materialsRelative.front() == '/') {
            state.materialsRelative.erase(0, 1);
        }
        while (!state.materialsRelative.empty() && state.materialsRelative.back() == '/') {
            state.materialsRelative.pop_back();
        }
    } else {
        state.materialsRelative = "survivors/" + toLower(state.charName);
    }
}
// Функции главного меню
void lookUp()
{
    std::cout << R"(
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
    
    To create a mod replacing everyone, type "Everyone")";

    backToMenu(true);
}

void createFolders(ModState& state)
{
    ensureNames(state);

    if (state.materialsRelative.empty()) {
        askMaterialSubpath(state);
    }

    if (state.materialsRelative.empty()) {
        std::cout << "Materials subpath name resulted in being empty.\n\ns";
        return;
    }

    std::string modRoot = state.charName + "_" + state.replaceName;
    fs::path projectRoot = state.MODS_PATH / modRoot;

    fs::path pathDecompiledViewmodel = projectRoot / "Decompiled" / "Viewmodel";
    fs::path pathDecompiledWorldmodel = projectRoot / "Decompiled" / "Worldmodel";
    fs::path pathRawTextures = projectRoot / "Raw Textures (PNG, etc...)";
    fs::path pathRawHUD = projectRoot / "HUD";

    voersieCreateFolder(pathDecompiledViewmodel);
    voersieCreateFolder(pathDecompiledWorldmodel);
    voersieCreateFolder(pathRawHUD);
    voersieCreateFolder(pathRawTextures);
    
    if (toLower(state.replaceName) == "everyone") {
        std::array survivors = {"Bill", "Zoey", "Louis", "Francis", "Nick", "Rochelle", "Coach", "Ellis"};

        std::cout << "\n[MULTI-CREATION MODE] Deploying structure for 8 survivors...\n";
        for (int i{0}; i < 8; ++i) { // Оставил такой перебор, ибо он мне выглядит понятнее
            std::string innerName = state.charName + survivors[i]; // Проверка №2 на мою теорию arrayев.
            fs::path pathCompileTarget = projectRoot / innerName;

            std::cout << "Currently working on: " << innerName << "\n\n";

            fs::path pathMaterials = pathCompileTarget / "materials" / state.materialsRelative;
            fs::path pathVGUI = pathCompileTarget / "materials" / "vgui";
            fs::path pathMain = pathCompileTarget / "models" / "survivors";
            fs::path pathArms = pathCompileTarget / "models" / "weapons" / "arms";

            voersieCreateFolder(pathMaterials);
            voersieCreateFolder(pathVGUI);
            voersieCreateFolder(pathMain);
            voersieCreateFolder(pathArms);
        }
    } else {
        std::string innerName = state.charName + state.replaceName; // Проверка №2 на мою теорию arrayев.
        fs::path pathCompileTarget = projectRoot / innerName;

        std::cout << "Currently working on: " << innerName << "\n\n";

        fs::path pathMaterials = pathCompileTarget / "materials" / state.materialsRelative;
        fs::path pathVGUI = pathCompileTarget / "materials" / "vgui";
        fs::path pathMain = pathCompileTarget / "models" / "survivors";
        fs::path pathArms = pathCompileTarget / "models" / "weapons" / "arms";

        voersieCreateFolder(pathMaterials);
        voersieCreateFolder(pathVGUI);
        voersieCreateFolder(pathMain);
        voersieCreateFolder(pathArms);
    }

    std::cout << "\n[SUCCESS] Sturcture is completely ready in " << state.folderName;

    backToMenu(true);
}

void changeNames(ModState& state, bool ensureOrNot)
{
    /* Как раз использование того самого укоротителя, 
    Чтобы по триллиарду раз не прописывать одно и то же 
    В виде длинной строки. Использование: ("Строка выводящая: ", Что_Меняем).*/
    voersieInputEmpty("Enter the character name you're porting: ", state.charName);
    voersieInputEmpty("Enter the character name you're replacing: ", state.replaceName);

    state.folderName = state.charName + "_" + state.replaceName;
    clearConsole();
    std::cout << "[SUCCESS] The mod name now is: " << state.folderName << "\n";

    if (ensureOrNot == true) {
        backToMenu(true);
    }
}
// Функции второго меню
void modMenu(ModState& state)
{
    fs::path innerFolder = "Placeholder";

    if (state.folderName.empty()) {
        modSelector(state);
    }
    if (state.folderName.empty()) {
        std::cout << "\nMod wasn't selected\n";
        return;
    }

    std::string innerName = state.charName + state.replaceName;
    if (toLower(state.replaceName) == "everyone") {
        state.isEveryone = true;
    } else {
        state.isEveryone = false;
    }
    
    if (state.isEveryone) {
        innerFolder = state.MODS_PATH / state.folderName / "HUD";
    } else {
        innerFolder = state.MODS_PATH / state.folderName / innerName;
    }

    if (!fs::exists(innerFolder)) {
        std::cout << "Have you created folders for " << state.folderName;
        backToMenu(true);
        return;
    }

    if (!state.folderName.empty()) {
        state.coolWorkFurther = true;
    }

    while (state.coolWorkFurther == true) {
        std::cout << std::format(R"(        ========================================
        
         Mod Workspace: {}
        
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
          
        ========================================)", state.folderName);
        
        std::cout << "\n\n> ";
        std::string menuChoice;
        std::getline(std::cin, menuChoice);
        clearConsole();

        if (menuChoice == "1") {
            std::cout << "No use yet";
            backToMenu(false);
            continue;
        } else if (menuChoice == "0") {
            std::cout << "Returning...";
            std::this_thread::sleep_for(1s);
            clearConsole();
            return;
        } else if (menuChoice == "9") {
            clearConsole();
            modSelector(state);
            continue;
        } else {
            clearConsole();
            std::cout << "No use yet";
            backToMenu(false);
            continue;
        }
    }
}

void modSelector(ModState& state)
{
    if (!fs::exists(state.MODS_PATH)) {
        std::cout << "\n[ERROR] Source mods files folder can't be found";
        return;
    }

    std::set<std::string> validTargets = {"bill", "zoey", "louis", "francis", 
        "nick", "rochelle", "coach", "ellis", 
        "everyone"};
    
    // if d.is_dir() and "_" in d.name and d.name.split("_", 1)[1].replace(" ", "").lower() in validTargets
    // Кринж ебаный
    std::vector<std::string> subDirs;

    for (const auto& entry : fs::directory_iterator(state.MODS_PATH)) {
        if (!entry.is_directory()) {
            continue;
        }

        std::string dirName = entry.path().filename().string();
        size_t underscorePos = dirName.find("_");
        if (underscorePos == std::string::npos) {
            continue;
        }

        std::string targetDir = dirName.substr(underscorePos + 1);

        std::erase(targetDir, ' ');

        if (validTargets.contains(toLower(targetDir))){
            subDirs.push_back(dirName);
        }
    }

    std::sort(subDirs.begin(), subDirs.end());

    if (subDirs.empty()) {
        std::cout << "\n[INFO] There's no mod in the folder yet";
        backToMenu(true);
        return;
    }

    std::cout << "\nAvailable mods for work with:\n";

    for (size_t i = 0; i < subDirs.size(); ++i) {
        size_t underscorePos = subDirs[i].find('_');
        std::string cName = subDirs[i].substr(0, underscorePos);
        std::string rName = subDirs[i].substr(underscorePos + 1);
        std::string targetLabel = (toLower(rName) == "everyone") ? "everyone" : rName;

        std::cout << (i + 1) << " - " << cName << " replaces " << targetLabel << "\n";
    }

    std::string rawChoice;
    std::cout << "\nSelect the mod number (Default - 1): ";
    std::getline(std::cin, rawChoice);
    std::erase(rawChoice, ' ');

    size_t choice = 0;
    if (!rawChoice.empty()) {
        try {
            int parsed = std::stoi(rawChoice);
            if (parsed < 1 || parsed > static_cast<int>(subDirs.size())) {
                std::cout << "[ERROR] Invalid number.\n";
                backToMenu(true);
                return;
            }
            choice = static_cast<size_t>(parsed - 1);
        } catch (const std::exception&) {
            std::cout << "[ERROR] You've entered NOT the number.\n";
            backToMenu(true);
            return;
        }
    }

    state.folderName = subDirs[choice];
    size_t pos = state.folderName.find('_');
    state.charName = state.folderName.substr(0, pos);
    state.replaceName = state.folderName.substr(pos + 1);
    state.materialsRelative = "";

    backToMenu(false);
}

std::set<std::string> inspectSMD(const fs::path& smdPath) {
    std::set<std::string> materials = {};
    std::string matName;
    bool inTriangles = false;
    int lineIndex = 0;

    std::ifstream smdFile(smdPath);
    std::string line;
    while (std::getline(smdFile, line)) {
        while (!line.empty() && std::isspace(static_cast<unsigned char>(line.front()))) line.erase(0, 1);
        while (!line.empty() && std::isspace(static_cast<unsigned char>(line.back()))) line.pop_back();

        if (line.empty()) {
            continue;
        }

        if (line == "triangles") {
            inTriangles = true;
            continue;
        } else if (line == "end" && inTriangles == true) {
            break;
        }

        if (inTriangles == true) {
            if (lineIndex % 4 == 0) {
                matName = fs::path(line).stem().string();
                materials.insert(matName);
            }
            lineIndex += 1;
        }
    }

    return materials;
}