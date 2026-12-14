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
#include <algorithm>
#include <cctype>
#include <array>

using namespace std::chrono_literals;
namespace fs = std::filesystem;
struct ModState {
    std::string charName = "";
    std::string replaceName = "";
    std::string folderName = "";
    std::string materialsRelative = "";
    fs::path MODS_PATH = "C:\\Users\\Voersie\\Documents\\L4D2_Mods";
    std::string AUTHOR = "VoersieDEV";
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
void changeNames(ModState& state, bool ensureOrNot);
void createFolders(ModState& state);
void loadConfig();

int main()
{
    clearConsole();
    ModState state;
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
        Main Menu: {folderName}
        
        ========================================)", state.folderName);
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
std::string toLower(std::string str) {
    std::transform(str.begin(), str.end(), str.begin(), [](unsigned char c) {
        return std::tolower(c);
    });
    return str;
}
void clearConsole() {
    system("cls");
}
void backToMenu(bool menuType) {
    std::string enter;
    std::cout << "\n\nPress Enter to continue";
    std::getline(std::cin, enter);
    clearConsole();
    if (menuType == true) {
        std::cout << "\nReturn to menu...\n";
    } else {
        std::cout << "\nReturn to mod menu...\n";
    }
    std::this_thread::sleep_for(1s);
    clearConsole();
}
void voersieInputEmpty(std::string_view prompt, std::string& parameter) {
    std::cout << prompt;
    std::getline(std::cin, parameter);
    std::erase(parameter, ' ');
}
void voersieCreateFolder(fs::path parameter) {
    fs::create_directories(parameter);
    if (fs::exists(parameter)) {
        std::cout << "[DEBUG] Folder " << parameter << " was created.\n";
    } else {
        std::cout << "[DEBUG] Folder " << parameter << " wasn't created for some reason. Yo, Voersie, check the code\n";
    }
}
// Второстепенные для главных функций
void ensureNames(ModState& state) {
    if (state.charName.empty() || state.replaceName.empty() || state.folderName.empty()) {
        changeNames(state, true);
    }
}
void generateAddonInfo(const fs::path& targetDir, ModState& state) {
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
void askMaterialSubpath(ModState& state) {
    voersieInputEmpty("\n\nEnter the path where you wish your materials would be\n(e.g. Author228/Mario/Skin1 or VoersieDEV/GirlsFrontline2Exilium/Alva/SSR01)\n\n> ", state.materialsRelative);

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

void createFolders(ModState& state) {
    ensureNames(state);

    if (state.materialsRelative.empty()) {
        askMaterialSubpath(state);
    }

    if (state.materialsRelative.empty()) {
        std::cout << "CyKa TbI KoH4eHHaJI.\n";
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

    std::cout << "\n\n[SUCCESS] Sturcture is completely ready in " << state.folderName;

    backToMenu(true);
}

void changeNames(ModState& state, bool ensureOrNot) {
    /* Как раз использование того самого укоротителя, 
    Чтобы по триллиарду раз не прописывать одно и то же 
    В виде длинной строки. Использование: ("Строка выводящая: ", Что_Меняем).*/
    voersieInputEmpty("Enter the character name you're porting: ", state.charName);
    voersieInputEmpty("Enter the character name you're replacing: ", state.replaceName);

    state.folderName = state.charName + "_" + state.replaceName;
    std::cout << "\n[SUCCESS] The mod name now is: " << state.folderName;

    if (ensureOrNot == true) {
        backToMenu(true);
    }
}

void modMenu (ModState& state) {
    if (state.folderName.empty()) {
        modSelector();
    }
    if (state.folderName.empty()) {
        return;
    }

    std::string innerName = state.charName + state.replaceName;
    if (toLower(state.replaceName) == "everyone") {
        bool isEveryone = true;
    } else {
        bool isEveryone = false;
    }
    
}

void modSelector() {

}