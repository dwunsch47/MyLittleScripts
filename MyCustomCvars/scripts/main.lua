--- All credits go to Ultra+ and UE4SS teams
local UEHelpers = require('UEHelpers')
local ksl = UEHelpers.GetKismetSystemLibrary()
local engine = UEHelpers.GetEngine()
local initialized = false
local commandDelay = 10000

function ExecCmd()
	ExecuteInGameThreadWithDelay(commandDelay, function()
		readFileAndApplyCvar()
	end)
end

function readFileAndApplyCvar()
	local file = io.open("ue4ss/Mods/MyCustomCvars/scripts/mycvars.ini", r)
	if not file then
		print("COULD NOT LOAD mycvars.ini\n")
		return
	end
	print("mycvars.ini is loaded\n")

	for line in file:lines() do
		line = line:gsub(' ', '')
		line = line:gsub(";.*", '')
		if line ~= '' then
			 line = line:gsub('=', ' ')
			 print(string.format('applying my cvar %s\n', line))
			 ksl:ExecuteConsoleCommand(engine, line, nil)
		 end
	 end
 end

function Init()
	if initialized then
		return
	end	
	initialized = true
	ExecCmd()
end

NotifyOnNewObject("/Script/Engine.Level", function()
    Init()
end)
