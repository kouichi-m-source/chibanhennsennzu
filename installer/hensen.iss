; 地番変遷図 インストーラー(Inno Setup)。ユーザー単位(管理者権限なし)でインストールする。
; .chiban は転記表アプリと共有する拡張子。既定のアプリは決めず、「プログラムから開く」で選ぶ運用。
#define AppName "地番変遷図作成"
#define AppExe "地番変遷図作成.exe"
#define ProgId "ChibanHensen.File"
#define AppVer GetEnv("APP_VERSION")
#if AppVer == ""
  #undef AppVer
  #define AppVer "0.1.0"
#endif

[Setup]
AppId={{6C1F6B3E-5B7A-4F43-9A1E-7C0B8E2D4A11}
AppName={#AppName}
AppVersion={#AppVer}
DefaultDirName={autopf}\ChibanHensen
DefaultGroupName={#AppName}
PrivilegesRequired=lowest
ChangesAssociations=yes
OutputDir=..\dist-installer
OutputBaseFilename=地番変遷図作成_セットアップ_{#AppVer}
SetupIconFile=..\assets\hensen-app.ico
UninstallDisplayIcon={app}\{#AppExe}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "japanese"; MessagesFile: "compiler:Languages\Japanese.isl"

[Files]
Source: "..\dist\{#AppExe}"; DestDir: "{app}"; Flags: ignoreversion
; 拡張子のアイコンは、転記表アプリのインストーラーと同じ場所・同じファイルを共有する(どちらを消しても残る)
Source: "..\assets\chiban-file.ico"; DestDir: "{userappdata}\ChibanCommon"; Flags: ignoreversion uninsneveruninstall

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[InstallDelete]
; 旧名(ChibanHensen.exe)でインストール済みの場合の掃除
Type: files; Name: "{app}\ChibanHensen.exe"

[Tasks]
Name: "desktopicon"; Description: "デスクトップにアイコンを作る"; Flags: unchecked

[Registry]
; 拡張子 .chiban のアイコン(既定のアプリは設定しない)
Root: HKCU; Subkey: "Software\Classes\.chiban"; ValueType: none; Flags: uninsdeletekeyifempty
Root: HKCU; Subkey: "Software\Classes\.chiban\DefaultIcon"; ValueType: string; ValueData: "{userappdata}\ChibanCommon\chiban-file.ico"
; 「プログラムから開く」の候補に出す
Root: HKCU; Subkey: "Software\Classes\.chiban\OpenWithProgids"; ValueType: string; ValueName: "{#ProgId}"; ValueData: ""; Flags: uninsdeletevalue
Root: HKCU; Subkey: "Software\Classes\{#ProgId}"; ValueType: string; ValueData: "地番データ(地番変遷図で開く)"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\Classes\{#ProgId}\DefaultIcon"; ValueType: string; ValueData: "{userappdata}\ChibanCommon\chiban-file.ico"
Root: HKCU; Subkey: "Software\Classes\{#ProgId}\shell\open"; ValueType: string; ValueName: "FriendlyAppName"; ValueData: "{#AppName}"
Root: HKCU; Subkey: "Software\Classes\{#ProgId}\shell\open\command"; ValueType: string; ValueData: """{app}\{#AppExe}"" ""%1"""

[Run]
Filename: "{app}\{#AppExe}"; Description: "地番変遷図を起動する"; Flags: nowait postinstall skipifsilent
