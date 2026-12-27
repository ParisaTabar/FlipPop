; FlipPop Installer Script (Inno Setup 7.1.1 - 100% ASCII)

#define MyAppName "FlipPop"
#define MyAppVersion "1.4.0"
#define MyAppPublisher "Parisa Tabar"
#define MyAppURL "https://github.com/ParisaTabar/FlipPop"
#define MyAppExeName "FlipPop.exe"

[Setup]
AppId={{8D6B4F7A-9C2E-4E15-9A3B-52F1C8E09B41}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL=https://github.com/ParisaTabar
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}/releases
VersionInfoVersion={#MyAppVersion}.0
VersionInfoProductName={#MyAppName}
VersionInfoProductVersion={#MyAppVersion}
VersionInfoDescription={#MyAppName} Smart Floating Flashcards Setup
AppMutex=Global\FlipPop_SingleInstance_Mutex_v1
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
DisableDirPage=auto
SetupIconFile=logo.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
UninstallDisplayName={#MyAppName}
OutputDir=installer
OutputBaseFilename=FlipPop_Setup
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
DisableWelcomePage=no
WizardImageFile=setup_banner.bmp
WizardSmallImageFile=setup_small.bmp
WizardImageStretch=yes
PrivilegesRequired=lowest
CloseApplications=force
CloseApplicationsFilter={#MyAppExeName}
RestartApplications=no
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a FlipPop shortcut on the Desktop"; GroupDescription: "Shortcuts:"
Name: "autostart"; Description: "Start FlipPop automatically with Windows"; GroupDescription: "Startup:"

[InstallDelete]
; Clean previous bundled binaries on upgrade to avoid stale DLLs (preserves user DB in LocalAppData)
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\FlipPop\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; IconFilename: "{app}\{#MyAppExeName}"
Name: "{group}\Uninstall {#MyAppName}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; IconFilename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "{#MyAppName}"; ValueData: """{app}\{#MyAppExeName}"" --silent"; Flags: uninsdeletevalue; Tasks: autostart

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Open FlipPop now"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{localappdata}\FlipPop\audio_cache"
Type: files; Name: "{localappdata}\FlipPop\flippop_icon.ico"
Type: filesandordirs; Name: "{app}"

[Code]
procedure StopAllFlipPopProcesses();
var
  ResultCode: Integer;
begin
  { Attempt graceful close first so SQLite WAL flushes cleanly }
  Exec('taskkill.exe', '/IM FlipPop.exe', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);
  Sleep(250);

  { Force-close packaged FlipPop.exe and any child WebView2 processes }
  Exec('taskkill.exe', '/F /IM FlipPop.exe /T', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);

  { Also stop any lingering python.exe / pythonw.exe running FlipPop.py }
  Exec(
    'powershell.exe',
    '-NoProfile -WindowStyle Hidden -Command "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match ''FlipPop\.py'' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"',
    '',
    SW_HIDE,
    ewWaitUntilTerminated,
    ResultCode
  );

  { Wait briefly so Windows releases SQLite WAL and EXE file locks }
  Sleep(450);
end;

procedure RemoveFlipPopAutostart();
begin
  RegDeleteValue(HKEY_CURRENT_USER, 'Software\Microsoft\Windows\CurrentVersion\Run', 'FlipPop');
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
begin
  StopAllFlipPopProcesses();
  Result := '';
end;

function InitializeUninstall(): Boolean;
begin
  Result := True;
  if not UninstallSilent() then
  begin
    if MsgBox(
      'This will stop the FlipPop background scheduler, disable Windows autostart, and remove FlipPop from your computer.' + #13#10 + #13#10 +
      'Do you want to continue?',
      mbConfirmation,
      MB_YESNO
    ) <> IDYES then
    begin
      Result := False;
      Exit;
    end;
  end;

  RemoveFlipPopAutostart();
  StopAllFlipPopProcesses();
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  DataDir: String;
begin
  if CurUninstallStep = usPostUninstall then
  begin
    RemoveFlipPopAutostart();
    DataDir := ExpandConstant('{localappdata}\FlipPop');
    if DirExists(DataDir) then
    begin
      if UninstallSilent() or (MsgBox(
        'Do you also want to delete all saved flashcards, FSRS-6 review history, decks, and settings in:' + #13#10 + DataDir,
        mbConfirmation,
        MB_YESNO
      ) = IDYES) then
      begin
        DelTree(DataDir, True, True, True);
      end;
    end;
  end;
end;