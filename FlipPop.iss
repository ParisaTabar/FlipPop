[Setup]
AppId={{8D6B4F7A-9C2E-4E15-9A3B-52F1C8E09B41}
AppName=FlipPop
AppVersion=1.1.0
AppVerName=FlipPop 1.1.0
AppPublisher=Parisa Tabar
AppPublisherURL=https://github.com/ParisaTabar
AppSupportURL=https://github.com/ParisaTabar/FlipPop
AppUpdatesURL=https://github.com/ParisaTabar/FlipPop/releases
DefaultDirName={autopf}\FlipPop
DefaultGroupName=FlipPop
DisableProgramGroupPage=yes
DisableDirPage=auto
SetupIconFile=C:\FlipPop\logo.ico
UninstallDisplayIcon={app}\FlipPop.exe
UninstallDisplayName=FlipPop
OutputDir=C:\FlipPop\installer
OutputBaseFilename=FlipPop_Setup
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
DisableWelcomePage=no
WizardImageFile=C:\FlipPop\setup_banner.bmp
WizardSmallImageFile=C:\FlipPop\setup_small.bmp
WizardImageStretch=yes
PrivilegesRequired=lowest
CloseApplications=force
CloseApplicationsFilter=FlipPop.exe
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a FlipPop shortcut on the Desktop"; GroupDescription: "Shortcuts:"
Name: "autostart"; Description: "Start FlipPop automatically with Windows"; GroupDescription: "Startup:"

[Files]
Source: "C:\FlipPop\dist\FlipPop\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\FlipPop"; Filename: "{app}\FlipPop.exe"; IconFilename: "{app}\FlipPop.exe"
Name: "{group}\Uninstall FlipPop"; Filename: "{uninstallexe}"
Name: "{autodesktop}\FlipPop"; Filename: "{app}\FlipPop.exe"; IconFilename: "{app}\FlipPop.exe"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "FlipPop"; ValueData: """{app}\FlipPop.exe"" --silent"; Flags: uninsdeletevalue; Tasks: autostart

[Run]
Filename: "{app}\FlipPop.exe"; Description: "Open FlipPop now"; Flags: nowait postinstall skipifsilent