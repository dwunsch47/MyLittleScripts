import json
from pathlib import Path

with open ("generic_games.json", "r", encoding="utf-8") as file:
	data = json.load(file)

for game in data:
    gamedir = Path(data[game]["Executable"]).parent
    engineVer = data[game]["EngineVersion"]
    modsdir = Path.resolve(gamedir.joinpath("../../Content/Paks/~mods"))
    if (modsdir.exists()):
        pakname = "~UltraPlus_UE" + str(engineVer) + "_Generic_P.pak"
        originalpakpath = modsdir.joinpath(pakname)
        newpakpath = Path.cwd().joinpath(pakname) 
        if (originalpakpath.is_symlink()):
            originalpakpath.unlink()
        newpakpath.copy(originalpakpath)
        print("File copied: " + str(originalpakpath)) 
