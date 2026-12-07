import json, os

with open ("generic_games.json", "r", encoding="utf-8") as file:
	data = json.load(file)

for game in data:
    gamedir = os.path.dirname(data[game]["Executable"])
    engineVer = data[game]["EngineVersion"]
    modsdir = os.path.abspath(os.path.join(gamedir, "../../Content/Paks/~mods"))
    pakname = "~UltraPlus_UE" + str(engineVer) + "_Generic_P.pak"
    originalpakpath = os.path.join(modsdir, pakname)
    newpakpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), pakname)
    if (os.path.exists(modsdir)):
        if (os.path.exists(originalpakpath) and os.path.islink(originalpakpath)):
            print(originalpakpath + " already is a link, doing nothing")
            continue
        if (os.path.lexists(originalpakpath)):
            os.remove(originalpakpath)

        os.symlink(newpakpath, originalpakpath)
    print(os.path.islink(originalpakpath))

            
