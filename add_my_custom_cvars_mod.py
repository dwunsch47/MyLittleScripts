import json
from pathlib import Path

with open ("install_registry.json", "r", encoding="utf-8") as fileToParse:
	data = json.load(fileToParse)
fileToParse.close()

installations = data["Installations"]
modDirName = "MyCustomCvars"

def addModToggle(path):
    modsFile = path.joinpath("mods.txt")
    with open (modsFile, "r") as file:
        lines = file.readlines()
    for line in lines:
        index = line.find(modDirName)
        if (index != -1):
            print("Found mod config at \"" + str(modsFile) + "\" with this value: \"" + line + '\"')
            file.close()
            return
    file.close()
    file = open(modsFile, "a")
    file.write(modDirName + " : 1")
    file.close()



baseModPath = Path.resolve(Path.cwd().joinpath(modDirName))
print("Mod files are located: " + str(baseModPath))

for game in installations:
    installedFiles = installations[game]["InstalledFiles"] 
    for filePath in installedFiles:
        dwmapiPath = Path(filePath)
        if (dwmapiPath.name == "dwmapi.dll"):
            ue4ssModsPath = Path.resolve(dwmapiPath.parent.joinpath("ue4ss/Mods")) 
            if (ue4ssModsPath.exists()):
                destPath = ue4ssModsPath.joinpath(modDirName)
                isDestPathACorrectSymlink = Path.resolve(destPath) == baseModPath
                if (destPath.is_symlink() and isDestPathACorrectSymlink):
                    print(str(destPath) + " is already a correct symlink, skipping")
                else:
                    if (destPath.is_symlink()):
                        print("Symlink detected, unlinking: " + str(destPath))
                        destPath.unlink()
                    elif (destPath.is_dir(follow_symlinks=True)):
                        print("For now, please remove dir with mod: " + str(destPath))
                    destPath.symlink_to(baseModPath)
                    print("Created symlink: " + str(destPath))
                addModToggle(ue4ssModsPath)
                break


