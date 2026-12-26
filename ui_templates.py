DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
__FONT_FACE__
:root {
  --glass: rgba(255, 255, 255, 0.85);
  --border: rgba(186, 164, 232, 0.35);
  --text: #2e2445;
  --muted: #6f628c;
  --lav: #8b6ce8;
  --lav-soft: #efe8ff;
  --pink-soft: #ffe8f2;
  --mint-soft: #e3f9f0;
  --mint-txt: #1e7355;
  --font-main: 'YekanBakhFA', 'Inter', 'Segoe UI', 'Yekan Bakh', 'Yekan Bakh NoEn', sans-serif;
  --font-fa: 'YekanBakhFull', 'YekanBakhFA', 'Yekan Bakh', 'Yekan Bakh NoEn', Tahoma, sans-serif;
  --font-code: 'YekanBakhFA', 'Cascadia Code', Consolas, monospace;
}
* { box-sizing: border-box; margin: 0; padding: 0; user-select: none; font-synthesis: weight; }
body {
  font-family: var(--font-main);
  color: var(--text);
  background: radial-gradient(circle at 10% 10%, #fce8f4 0%, transparent 45%),
              radial-gradient(circle at 90% 15%, #e5e9ff 0%, transparent 45%),
              radial-gradient(circle at 50% 95%, #e3f9f2 0%, transparent 50%),
              #faf8ff;
  min-height: 100vh;
  padding: 18px 20px 14px;
  overflow-x: hidden;
  font-size: 13.5px;
}
body.rtl { direction: rtl; font-family: var(--font-fa); font-size: 14px; }
input, select, option, button, textarea { font-family: inherit; }
input, select, textarea { user-select: text; }

.app-shell { width: 100%; max-width: 920px; margin: 0 auto; }

.topbar { display: flex; align-items: center; justify-content: space-between; margin-bottom: 13px; gap: 10px; }
.brand { display: flex; align-items: center; gap: 12px; }
.brand-badge {
  width: 48px; height: 48px; border-radius: 15px;
  background: linear-gradient(135deg, #5e42c6 0%, #9b6cf3 52%, #f472b6 100%);
  display: grid; place-items: center; color: #fff; font-weight: 800; font-size: 20px;
  box-shadow: 0 8px 20px rgba(124, 77, 232, 0.34), inset 0 1px 1px rgba(255,255,255,0.45);
  overflow: hidden; flex-shrink: 0; padding: 5px;
}
.brand-badge img {
  width: 100%; height: 100%; object-fit: contain;
  filter: drop-shadow(0 2px 5px rgba(34, 16, 74, 0.25));
}
.brand h1 { font-size: 20px; font-weight: 800; letter-spacing: -0.3px; }
.brand p { font-size: 12px; font-weight: 600; color: var(--muted); }

.lang-pills {
  display: inline-flex; gap: 3px; padding: 3px; border-radius: 11px;
  background: rgba(255,255,255,0.82); border: 1px solid var(--border); direction: ltr;
}
.lang-pill {
  border: none; background: transparent; color: var(--muted);
  padding: 5px 10px; border-radius: 8px; font-size: 11.5px; font-weight: 800;
  cursor: pointer; transition: 0.18s;
}
.lang-pill.active {
  background: linear-gradient(135deg, #8b6ce8, #b07cf5);
  color: #fff; box-shadow: 0 3px 10px rgba(139, 108, 232, 0.25);
}

.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-bottom: 13px; }
.stat-card {
  background: var(--glass); backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.94);
  box-shadow: 0 8px 20px rgba(122, 97, 178, 0.08);
  border-radius: 16px; padding: 10px 12px; text-align: center;
}
.stat-num { font-size: 22px; font-weight: 800; color: #5b3ec4; }
.stat-lbl { font-size: 12px; font-weight: 700; color: var(--muted); margin-top: 2px; }

.tabs {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; padding: 5px; border-radius: 14px;
  background: rgba(255,255,255,0.78); border: 1px solid var(--border); margin-bottom: 13px;
}
.tab {
  border: none; background: transparent; color: var(--muted);
  padding: 8px 6px; border-radius: 10px; font-weight: 800; font-size: 12.5px;
  cursor: pointer; transition: 0.2s; white-space: nowrap;
}
.tab.active {
  background: linear-gradient(135deg, #8b6ce8, #b07cf5);
  color: #fff; box-shadow: 0 4px 12px rgba(139, 108, 232, 0.28);
}

.panel { display: none; }
.panel.active { display: block; animation: fadeUp 0.22s ease; }
@keyframes fadeUp { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }

.glass-box {
  background: var(--glass); backdrop-filter: blur(14px);
  border: 1px solid rgba(255,255,255,0.94);
  border-radius: 20px; padding: 15px 17px;
  box-shadow: 0 10px 26px rgba(120, 96, 175, 0.08);
  margin-bottom: 12px;
}
.row { display: flex; gap: 9px; align-items: center; }
.field { margin-bottom: 9px; }
.field label {
  display: flex; justify-content: space-between; align-items: center;
  font-size: 12px; font-weight: 700; color: var(--muted); margin-bottom: 4px;
}
input[type="text"], input[type="number"], select, textarea {
  width: 100%; padding: 9px 12px; border-radius: 12px;
  border: 1px solid rgba(169, 146, 219, 0.44); background: rgba(255,255,255,0.95);
  color: var(--text); font-size: 13.5px; outline: none; transition: 0.2s;
}
textarea { resize: vertical; min-height: 92px; line-height: 1.5; font-family: var(--font-code); font-size: 12px; }
input:focus, select:focus, textarea:focus { border-color: var(--lav); box-shadow: 0 0 0 3px rgba(139, 108, 232, 0.14); }

.btn {
  border: none; border-radius: 12px; padding: 9px 14px; font-size: 13px;
  font-weight: 800; cursor: pointer; transition: all 0.18s;
  display: inline-flex; align-items: center; justify-content: center; gap: 6px;
}
.btn:active { transform: scale(0.97); }
.btn-primary {
  background: linear-gradient(135deg, #8b6ce8, #c07ef2); color: #fff;
  box-shadow: 0 5px 15px rgba(139, 108, 232, 0.26);
}
.btn-primary:hover { filter: brightness(1.04); }
.btn-mint { background: var(--mint-soft); color: var(--mint-txt); }
.btn-pink { background: var(--pink-soft); color: #a13d6c; }
.btn-soft { background: var(--lav-soft); color: #5b3ec4; }
.btn-mini { padding: 5px 10px; font-size: 11.5px; border-radius: 9px; }
.btn-danger { background: #ffe4e8; color: #b5344f; }

.footer-dock {
  background: rgba(255, 255, 255, 0.7);
  border: 1px solid rgba(186, 164, 232, 0.3);
  border-radius: 17px; padding: 8px;
  display: grid; grid-template-columns: 1fr 1fr; gap: 9px;
}
.btn-launch {
  background: linear-gradient(135deg, #0ea5e9, #14b8a6);
  color: #ffffff; box-shadow: 0 6px 16px rgba(14, 165, 233, 0.28);
}
.btn-launch:hover { filter: brightness(1.05); }
.btn-amber {
  background: linear-gradient(135deg, #fff3d6, #ffe8be);
  color: #8c520a; border: 1px solid #f7d794;
}

.deck-list { max-height: 220px; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; margin-bottom: 12px; }
.card-list { max-height: calc(100vh - 365px); min-height: 230px; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; }
@media (min-width: 760px) { .card-list { display: grid; grid-template-columns: repeat(2, 1fr); } }

.deck-item {
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 10px 12px; border-radius: 14px; background: rgba(255,255,255,0.94);
  border: 1px solid rgba(186, 164, 232, 0.32);
}
.deck-item.disabled { opacity: 0.54; }
.deck-order {
  width: 26px; height: 26px; border-radius: 8px; background: var(--lav-soft); color: #5b3ec4;
  display: grid; place-items: center; font-size: 12px; font-weight: 800; flex-shrink: 0;
}
.deck-name { font-size: 14px; font-weight: 800; color: #362856; }
.deck-meta { font-size: 11.5px; font-weight: 600; color: var(--muted); margin-top: 2px; }
.deck-hint { font-size: 12px; font-weight: 600; color: var(--muted); margin-bottom: 10px; line-height: 1.55; }

.paste-box {
  border-top: 1px dashed rgba(169, 146, 219, 0.55);
  padding-top: 12px; margin-top: 4px;
}
.paste-panel {
  margin-top: 10px; padding: 12px; border-radius: 15px;
  background: #f8f4ff; border: 1px solid #e4d6ff; display: none;
}
.paste-panel.open { display: block; animation: fadeUp 0.2s ease; }

.word-item {
  display: flex; align-items: center; justify-content: space-between; gap: 8px;
  padding: 10px 12px; border-radius: 14px; background: rgba(255,255,255,0.92);
  border: 1px solid rgba(186, 164, 232, 0.28);
}
.word-front { font-weight: 800; font-size: 13.5px; color: #362856; }
.word-back { font-size: 13.5px; font-weight: 700; color: #8c416b; margin-top: 2px; }
.word-extra { font-size: 11.5px; color: var(--muted); margin-top: 2px; }
.word-tag {
  display: inline-block; margin-top: 4px; font-size: 10.5px; font-weight: 700;
  background: var(--lav-soft); color: #5b3ec4; padding: 2px 8px; border-radius: 999px;
}

.setting-row {
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 9px 0; border-bottom: 1px solid rgba(186, 164, 232, 0.2);
  font-size: 13px; font-weight: 700;
}
.setting-row:last-child { border-bottom: none; }
.setting-sub { font-size: 11.5px; font-weight: 500; color: var(--muted); margin-top: 2px; }

.switch { position: relative; width: 44px; height: 24px; display: inline-block; flex-shrink: 0; }
.switch input { opacity: 0; width: 0; height: 0; }
.slider { position: absolute; cursor: pointer; inset: 0; background: #ddd6ee; border-radius: 999px; transition: 0.22s; }
.slider:before {
  content: ""; position: absolute; height: 18px; width: 18px; left: 3px; bottom: 3px;
  background: white; border-radius: 50%; transition: 0.22s; box-shadow: 0 2px 5px rgba(0,0,0,0.15);
}
input:checked + .slider { background: linear-gradient(135deg, #8b6ce8, #c07ef2); }
input:checked + .slider:before { transform: translateX(20px); }

.credit { margin-top: 11px; text-align: center; font-size: 11.5px; font-weight: 600; color: var(--muted); }
.credit a { color: #6b46c1; font-weight: 800; text-decoration: none; cursor: pointer; }
.credit a:hover { text-decoration: underline; }

.modal-bg {
  position: fixed; inset: 0; background: rgba(38, 28, 64, 0.44);
  backdrop-filter: blur(5px); display: none; align-items: center; justify-content: center;
  padding: 16px; z-index: 50;
}
.modal-bg.open { display: flex; animation: fadeUp 0.2s ease; }
.modal-card {
  width: 100%; max-width: 580px; max-height: 92vh; overflow-y: auto;
  background: rgba(255, 252, 255, 0.97); border: 1.5px solid #fff;
  border-radius: 22px; padding: 16px 18px;
  box-shadow: 0 18px 42px rgba(60, 40, 110, 0.26);
}
.modal-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.modal-head h3 { font-size: 15px; font-weight: 800; color: #3d2c63; }
.fmt-box {
  background: #f8f4ff; border: 1px solid #e5d8ff; border-radius: 13px;
  padding: 10px 12px; margin-bottom: 9px;
}
.fmt-title { display: flex; justify-content: space-between; align-items: center; font-size: 12.5px; font-weight: 800; color: #54389c; margin-bottom: 5px; gap: 8px; }
.fmt-code {
  font-family: var(--font-code); font-size: 12px; color: #3a2d57;
  background: #fff; padding: 7px 9px; border-radius: 9px; direction: ltr; text-align: left;
  overflow-x: auto; white-space: nowrap;
}

.toast {
  position: fixed; bottom: 16px; left: 50%; transform: translateX(-50%) translateY(20px);
  background: #362856; color: #fff; padding: 8px 16px; border-radius: 999px;
  font-size: 12.5px; font-weight: 700; opacity: 0; pointer-events: none; transition: 0.25s; z-index: 100;
}
.toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
</style>
</head>
<body>
<div class="app-shell">
  <div class="topbar">
    <div class="brand">
      <div class="brand-badge">__LOGO_HTML__</div>
      <div>
        <h1>FlipPop</h1>
        <p id="subTitle">Smart Floating Flashcards</p>
      </div>
    </div>
    <div class="lang-pills">
      <button class="lang-pill active" id="lp-en" onclick="setLangQuick('en')">EN</button>
      <button class="lang-pill" id="lp-de" onclick="setLangQuick('de')">DE</button>
      <button class="lang-pill" id="lp-fa" onclick="setLangQuick('fa')">FA</button>
    </div>
  </div>

  <div class="stats">
    <div class="stat-card"><div class="stat-num" id="stTotal">0</div><div class="stat-lbl" data-i18n="total">Total Cards</div></div>
    <div class="stat-card"><div class="stat-num" id="stDue">0</div><div class="stat-lbl" data-i18n="due">Due Now</div></div>
    <div class="stat-card"><div class="stat-num" id="stMastered">0</div><div class="stat-lbl" data-i18n="mastered">Mastered</div></div>
  </div>

  <div class="tabs">
    <button class="tab active" onclick="switchTab('add')" data-i18n="tabAdd">Add &amp; Import</button>
    <button class="tab" onclick="switchTab('decks')" data-i18n="tabDecks">Levels &amp; Files</button>
    <button class="tab" onclick="switchTab('list')" data-i18n="tabList">My Cards</button>
    <button class="tab" onclick="switchTab('settings')" data-i18n="tabSettings">Settings</button>
  </div>

  <!-- TAB 1: ADD & IMPORT -->
  <div id="tab-add" class="panel active">
    <div class="glass-box">
      <div class="row" style="margin-bottom:9px;">
        <div style="flex:1">
          <label style="font-size:11.5px;font-weight:700;color:var(--muted)" data-i18n="wordLang">Word Language</label>
          <select id="frontLang" onchange="syncLangPair('front')">
            <option value="en">English (EN)</option>
            <option value="de">Deutsch (DE)</option>
            <option value="fa">فارسی (FA)</option>
          </select>
        </div>
        <div style="flex:1">
          <label style="font-size:11.5px;font-weight:700;color:var(--muted)" data-i18n="meaningLang">Meaning Language</label>
          <select id="backLang" onchange="syncLangPair('back')">
            <option value="fa">فارسی (FA)</option>
            <option value="en">English (EN)</option>
            <option value="de">Deutsch (DE)</option>
          </select>
        </div>
      </div>

      <div class="row">
        <div class="field" style="flex:1">
          <label>
            <span data-i18n="wordLbl">Word / Phrase</span>
            <button class="btn btn-pink btn-mini" onclick="previewVoice()">🔊 <span data-i18n="listen">Listen</span></button>
          </label>
          <input id="inpFront" type="text" />
        </div>
        <div class="field" style="width:160px;">
          <label><span data-i18n="deckLbl">Level / Deck</span></label>
          <input id="inpDeck" type="text" placeholder="e.g. A1, Manual" />
        </div>
      </div>

      <div class="field">
        <label>
          <span data-i18n="meaningLbl">Translation</span>
          <button class="btn btn-soft btn-mini" onclick="autoTranslate()">🌐 <span data-i18n="translate">Auto Translate</span></button>
        </label>
        <input id="inpBack" type="text" />
      </div>

      <div class="row">
        <div class="field" style="flex:1">
          <label><span data-i18n="extraLbl">2nd Language (Optional)</span></label>
          <input id="inpExtra" type="text" />
        </div>
        <div class="field" style="flex:1">
          <label><span data-i18n="synLbl">Synonyms (Optional)</span></label>
          <input id="inpSyn" type="text" />
        </div>
      </div>

      <div class="field">
        <label><span data-i18n="exLbl">Example / Note (Optional)</span></label>
        <input id="inpExample" type="text" />
      </div>

      <div class="row" style="margin-top:6px;">
        <button class="btn btn-primary" style="flex:1" onclick="saveManualWord()">➕ <span data-i18n="saveCard">Save Card</span></button>
        <button class="btn btn-mint" onclick="openImportModal()">📂 <span data-i18n="importTxt">Import .txt</span></button>
      </div>
    </div>
  </div>

  <!-- TAB 2: DECKS / LEVELS -->
  <div id="tab-decks" class="panel">
    <div class="glass-box">
      <div class="deck-hint" data-i18n="decksHint">
        Each imported .txt file or subfolder becomes a separate Level/Deck. Toggle active levels and use ▲ ▼ to set review priority order:
      </div>
      <div class="deck-list" id="deckList"></div>

      <!-- Bottom Add File + Paste Prompt-Output Creator -->
      <div class="paste-box">
        <div class="row">
          <button class="btn btn-mint" style="flex:1" onclick="openImportModal()">📂 <span data-i18n="addTxtFile">Add .txt File</span></button>
          <button class="btn btn-primary" style="flex:1" onclick="togglePastePanel()">📝 <span data-i18n="pasteCreateBtn">Create Level from Text</span></button>
        </div>

        <div class="paste-panel" id="pastePanel">
          <div class="row" style="margin-bottom:8px;">
            <div style="flex:1">
              <label style="font-size:11.5px;font-weight:700;color:var(--muted)" data-i18n="newFileName">Level / File Name</label>
              <input id="pasteDeckName" type="text" placeholder="e.g. A2_Lesson1" />
            </div>
            <button class="btn btn-soft btn-mini" style="margin-top:18px;" onclick="copyPrompt('pro')">📋 <span data-i18n="copyP">Copy AI Prompt</span></button>
          </div>
          <div class="field">
            <label><span data-i18n="pasteAreaLbl">Paste vocabulary lines (AI output or semicolon list):</span></label>
            <textarea id="pasteContent" placeholder="die Wohnung (-en);آپارتمان;apartment"></textarea>
          </div>
          <button class="btn btn-launch" style="width:100%" onclick="savePastedDeck()">💾 <span data-i18n="saveAsTxtBtn">Save as .txt File &amp; Add Level</span></button>
        </div>
      </div>
    </div>
  </div>

  <!-- TAB 3: CARD LIST -->
  <div id="tab-list" class="panel">
    <div class="glass-box">
      <div class="row" style="margin-bottom:9px;">
        <input id="inpSearch" type="text" style="flex:1" placeholder="Search cards..." oninput="loadCards()" />
        <select id="filterDeck" style="width:175px;" onchange="loadCards()">
          <option value="">All Levels</option>
        </select>
      </div>
      <div class="card-list" id="cardList"></div>
    </div>
  </div>

  <!-- TAB 4: SETTINGS -->
  <div id="tab-settings" class="panel">
    <div class="glass-box">
      <div class="setting-row">
        <span data-i18n="appLang">Interface Language</span>
        <select id="cfgLang" style="width:170px;" onchange="setLangQuick(this.value)">
          <option value="en">English (Default)</option>
          <option value="de">Deutsch (German)</option>
          <option value="fa">فارسی (Persian)</option>
        </select>
      </div>
      <div class="setting-row">
        <span data-i18n="intervalLbl">Auto Popup Interval (min)</span>
        <input id="cfgInterval" type="number" min="1" max="240" style="width:86px;text-align:center;" onchange="liveSyncSettings()" />
      </div>
      <div class="setting-row">
        <span data-i18n="readSecLbl">Read Countdown (sec)</span>
        <input id="cfgReadSec" type="number" min="1" max="30" style="width:86px;text-align:center;" onchange="liveSyncSettings()" />
      </div>
      <div class="setting-row">
        <div>
          <div data-i18n="autoHideLbl">Auto-hide card after rating</div>
          <div class="setting-sub" data-i18n="autoHideSub">Turn OFF to show Prev/Next buttons immediately on the card</div>
        </div>
        <label class="switch"><input id="cfgAutoHide" type="checkbox" onchange="liveSyncSettings()" /><span class="slider"></span></label>
      </div>
      <div class="setting-row">
        <span data-i18n="bidirLbl">Two-way Review (Front ↔ Back)</span>
        <label class="switch"><input id="cfgBidir" type="checkbox" onchange="liveSyncSettings()" /><span class="slider"></span></label>
      </div>
      <div class="setting-row">
        <span data-i18n="autostartLbl">Start with Windows</span>
        <label class="switch"><input id="cfgAutostart" type="checkbox" onchange="liveSyncSettings()" /><span class="slider"></span></label>
      </div>
      <div class="setting-row">
        <div>
          <div data-i18n="folderLbl">Auto-Sync Folder (.txt &amp; Subfolders)</div>
          <div class="setting-sub" data-i18n="folderSub">Put separate level files (e.g. A1.txt, A2.txt) here</div>
        </div>
        <button class="btn btn-soft btn-mini" onclick="pickFolder()" id="cfgFolderBtn">Browse...</button>
      </div>
      <div class="row" style="margin-top:11px;">
        <button class="btn btn-primary" style="flex:1" onclick="saveSettings()">💾 <span data-i18n="saveSettings">Save Settings</span></button>
        <button class="btn btn-danger" onclick="quitApp()" data-i18n="quit">Quit</button>
      </div>
    </div>
  </div>

  <!-- DISTINCT ROW 2 FOOTER DOCK -->
  <div class="footer-dock">
    <button class="btn btn-launch" onclick="testPopup()">✨ <span data-i18n="testNow">Show Card Now</span></button>
    <button class="btn btn-amber" onclick="hideToBg()">🌙 <span data-i18n="runBg">Hide to Background</span></button>
  </div>

  <div class="credit">
    Created with ✨ by <a onclick="openGithub()">Parisa Tabar</a> • FlipPop v1.1
  </div>
</div>

<input type="file" id="txtFileInput" accept=".txt,.csv,text/plain" style="display:none;" onchange="handleTxtSelected(event)" />

<!-- IMPORT GUIDE & FILE PICKER MODAL -->
<div class="modal-bg" id="importModal">
  <div class="modal-card">
    <div class="modal-head">
      <h3 data-i18n="impTitle">📂 Import .txt Guide &amp; Structure</h3>
      <button class="btn btn-danger btn-mini" onclick="closeImportModal()">✕</button>
    </div>

    <div class="row" style="margin-bottom:9px;">
      <div style="flex:1">
        <label style="font-size:11px;font-weight:700;color:var(--muted)" data-i18n="wordLang">Word Language</label>
        <select id="impFrontLang" onchange="syncModalLang('front')">
          <option value="en">English (EN)</option>
          <option value="de">Deutsch (DE)</option>
          <option value="fa">فارسی (FA)</option>
        </select>
      </div>
      <div style="flex:1">
        <label style="font-size:11px;font-weight:700;color:var(--muted)" data-i18n="meaningLang">Meaning Language</label>
        <select id="impBackLang" onchange="syncModalLang('back')">
          <option value="fa">فارسی (FA)</option>
          <option value="en">English (EN)</option>
          <option value="de">Deutsch (DE)</option>
        </select>
      </div>
    </div>

    <p style="font-size:12px;color:var(--muted);margin-bottom:9px;line-height:1.5;" data-i18n="impDesc">
      Save your list as UTF-8 .txt with semicolon (;) separator. Examples &amp; AI prompts adapt to your selected languages:
    </p>

    <div class="fmt-box">
      <div class="fmt-title">
        <span data-i18n="fmt1">1. Basic (2 columns)</span>
        <button class="btn btn-soft btn-mini" onclick="copyPrompt('basic')">📋 <span data-i18n="copyP">Copy AI Prompt</span></button>
      </div>
      <div class="fmt-code" id="exBasic"></div>
    </div>

    <div class="fmt-box">
      <div class="fmt-title">
        <span data-i18n="fmt2">2. Trilingual (3 columns)</span>
        <button class="btn btn-soft btn-mini" onclick="copyPrompt('trilingual')">📋 <span data-i18n="copyP">Copy AI Prompt</span></button>
      </div>
      <div class="fmt-code" id="exTri"></div>
    </div>

    <div class="fmt-box">
      <div class="fmt-title">
        <span data-i18n="fmt3">3. Pro Full (5 cols: + Synonyms &amp; Example)</span>
        <button class="btn btn-soft btn-mini" onclick="copyPrompt('pro')">📋 <span data-i18n="copyP">Copy AI Prompt</span></button>
      </div>
      <div class="fmt-code" id="exPro"></div>
    </div>

    <div class="row" style="margin-top:11px;">
      <button class="btn btn-launch" style="flex:1" onclick="triggerFileBrowse()">📂 <span data-i18n="chooseTxt">Browse &amp; Select .txt File</span></button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
const LANG_SAMPLES = {
  en: { name: "English", rule: "English word or phrase", word: "apartment", syn: "flat, residence", ex: "My new apartment is bright and quiet." },
  de: { name: "German", rule: "German word with article and plural (e.g. die Wohnung (-en))", word: "die Wohnung (-en)", syn: "das Apartment, die Unterkunft", ex: "Meine neue Wohnung ist hell und ruhig." },
  fa: { name: "Persian", rule: "Persian word or phrase", word: "آپارتمان", syn: "واحد مسکونی، خانه", ex: "آپارتمان جدید من روشن و ساکت است." }
};

const I18N = {
  en: {
    subTitle: "Smart Floating Flashcards",
    total: "Total Cards", due: "Due Now", mastered: "Mastered",
    tabAdd: "Add & Import", tabDecks: "Levels & Files", tabList: "My Cards", tabSettings: "Settings",
    wordLang: "Word Language", meaningLang: "Meaning Language",
    wordLbl: "Word / Phrase", deckLbl: "Level / Deck", listen: "Listen",
    meaningLbl: "Translation", translate: "Auto Translate",
    extraLbl: "2nd Language (Optional)", synLbl: "Synonyms (Optional)", exLbl: "Example / Note (Optional)",
    saveCard: "Save Card", importTxt: "Import .txt",
    decksHint: "Each imported .txt file or subfolder becomes a separate Level/Deck. Toggle active levels and use ▲ ▼ to set review priority order:",
    addTxtFile: "Add .txt File", pasteCreateBtn: "Paste Text -> New .txt",
    newFileName: "Level / File Name", pasteAreaLbl: "Paste AI output or semicolon-separated vocabulary lines:",
    saveAsTxtBtn: "Save as .txt File & Add Level",
    noDecks: "No levels yet. Add a .txt file or paste a list below!",
    allLevels: "All Levels",
    appLang: "Interface Language", intervalLbl: "Auto Popup Interval (min)",
    readSecLbl: "Read Countdown (sec)",
    autoHideLbl: "Auto-hide card after rating",
    autoHideSub: "Turn OFF to show Prev/Next buttons immediately on the open card",
    bidirLbl: "Two-way Review (Front ↔ Back)",
    autostartLbl: "Start with Windows",
    folderLbl: "Auto-Sync Folder (.txt & Subfolders)",
    folderSub: "Put separate level files (e.g. A1.txt, A2.txt) here",
    saveSettings: "Save Settings", quit: "Quit",
    testNow: "Show Card Now", runBg: "Hide to Background",
    impTitle: "📂 Import .txt Guide & Structure",
    impDesc: "Save your list as UTF-8 .txt with semicolon (;) separator. Examples & AI prompts adapt to your selected languages:",
    fmt1: "1. Basic (2 columns)", fmt2: "2. Trilingual (3 columns)", fmt3: "3. Pro Full (+ Synonyms & Example)",
    copyP: "Copy AI Prompt", chooseTxt: "Browse & Select .txt File",
    searchPh: "Search cards...",
    savedMsg: "Card saved ✨", settingsSaved: "Settings saved & applied live ✨",
    copiedP: "AI Prompt copied 📋",
    importedMsg: (n) => `Imported ${n} cards 🌷`,
    createdFileMsg: (f, n) => `Created ${f} (${n} cards) ✨`,
    emptyPaste: "Please enter a level name and at least one line.",
    deckMeta: (t, d) => `${t} cards • ${d} due`,
    offlineTr: "Offline — type translation manually.",
    noCards: "No due cards in active levels right now!"
  },
  de: {
    subTitle: "Smarte schwebende Lernkarten",
    total: "Karten gesamt", due: "Heute fällig", mastered: "Gemeistert",
    tabAdd: "Hinzufügen", tabDecks: "Level & Dateien", tabList: "Meine Karten", tabSettings: "Einstellungen",
    wordLang: "Wortsprache", meaningLang: "Bedeutungssprache",
    wordLbl: "Wort / Ausdruck", deckLbl: "Level / Stapel", listen: "Anhören",
    meaningLbl: "Übersetzung", translate: "Auto-Übersetzen",
    extraLbl: "2. Sprache (Optional)", synLbl: "Synonyme (Optional)", exLbl: "Beispiel / Notiz (Optional)",
    saveCard: "Karte speichern", importTxt: ".txt importieren",
    decksHint: "Jede importierte .txt-Datei oder jeder Unterordner bildet ein eigenes Level. Aktiviere Level und sortiere sie mit ▲ ▼:",
    addTxtFile: ".txt-Datei wählen", pasteCreateBtn: "Text einfügen -> .txt",
    newFileName: "Level- / Dateiname", pasteAreaLbl: "AI-Ausgabe oder Wortliste mit Semikolon (;) einfügen:",
    saveAsTxtBtn: "Als .txt speichern & Level erstellen",
    noDecks: "Noch keine Level vorhanden. Datei importieren oder Text einfügen!",
    allLevels: "Alle Level",
    appLang: "App-Sprache", intervalLbl: "Popup-Intervall (Min.)",
    readSecLbl: "Lese-Countdown (Sek.)",
    autoHideLbl: "Karte nach Bewertung ausblenden",
    autoHideSub: "Aus = Zurück/Weiter-Buttons sofort auf der offenen Karte anzeigen",
    bidirLbl: "Beidseitig lernen (Vorder- ↔ Rückseite)",
    autostartLbl: "Mit Windows starten",
    folderLbl: "Auto-Sync-Ordner (.txt & Unterordner)",
    folderSub: "Lege getrennte Level-Dateien (z.B. A1.txt, A2.txt) hier ab",
    saveSettings: "Einstellungen speichern", quit: "Beenden",
    testNow: "Karte jetzt zeigen", runBg: "Im Hintergrund ausführen",
    impTitle: "📂 .txt Import-Anleitung & Struktur",
    impDesc: "Speichere deine Liste als UTF-8 .txt mit Semikolon (;). Beispiele & AI-Prompts passen sich deinen Sprachen an:",
    fmt1: "1. Basis (2 Spalten)", fmt2: "2. Dreisprachig (3 Spalten)", fmt3: "3. Pro Voll (+ Synonyme & Beispiel)",
    copyP: "AI-Prompt kopieren", chooseTxt: ".txt-Datei auswählen",
    searchPh: "Karten durchsuchen...",
    savedMsg: "Karte gespeichert ✨", settingsSaved: "Gespeichert & live angewendet ✨",
    copiedP: "AI-Prompt kopiert 📋",
    importedMsg: (n) => `${n} Karten importiert 🌷`,
    createdFileMsg: (f, n) => `${f} erstellt (${n} Karten) ✨`,
    emptyPaste: "Bitte Namen und mindestens eine Zeile eingeben.",
    deckMeta: (t, d) => `${t} Karten • ${d} fällig`,
    offlineTr: "Offline — bitte Übersetzung manuell eingeben.",
    noCards: "Keine fälligen Karten in den aktiven Leveln!"
  },
  fa: {
    subTitle: "فلش‌کارت هوشمند شناور",
    total: "کل کلمات", due: "آماده مرور", mastered: "مسلط‌شده",
    tabAdd: "افزودن / ایمپورت", tabDecks: "سطوح و فایل‌ها", tabList: "لیست کلمات", tabSettings: "تنظیمات",
    wordLang: "زبان کلمه", meaningLang: "زبان معنی",
    wordLbl: "کلمه یا عبارت", deckLbl: "سطح / دسته", listen: "تلفظ",
    meaningLbl: "معنی اصلی", translate: "ترجمه هوشمند",
    extraLbl: "زبان دوم (اختیاری)", synLbl: "مترادف‌ها (اختیاری)", exLbl: "مثال یا توضیح (اختیاری)",
    saveCard: "ذخیره کلمه", importTxt: "ایمپورت .txt",
    decksHint: "هر فایل .txt یا زیرپوشه یک سطح مجزا می‌سازد. سطوح دلخواه را فعال کن و با ▲ ▼ ترتیب اولویت مرورشان را بچین:",
    addTxtFile: "افزودن فایل .txt", pasteCreateBtn: "ساخت فایل از متن پرامپت",
    newFileName: "نام سطح / فایل جدید", pasteAreaLbl: "متن خروجی پرامپت یا لیست لغات با (;) را اینجا پیست کن:",
    saveAsTxtBtn: "تبدیل به فایل .txt و افزودن به سطوح",
    noDecks: "هنوز سطحی نداری؛ پایین فایل .txt اضافه کن یا متن پیست کن!",
    allLevels: "همه سطوح",
    appLang: "زبان برنامه", intervalLbl: "فاصله پاپ‌آپ خودکار (دقیقه)",
    readSecLbl: "ثانیه خواندن کارت",
    autoHideLbl: "غیب شدن خودکار پس از ارزیابی",
    autoHideSub: "با خاموش کردن، همان لحظه دکمه‌های قبلی و بعدی روی کارت باز فعال می‌شوند",
    bidirLbl: "مرور دوطرفه (رو ↔ پشت)",
    autostartLbl: "اجرای خودکار با ویندوز",
    folderLbl: "پوشه همگام‌سازی فایل‌ها (.txt و زیرپوشه‌ها)",
    folderSub: "فایل‌های سطوح مختلف (مثل A1.txt و A2.txt) را اینجا بگذار",
    saveSettings: "ذخیره تنظیمات", quit: "خروج کامل",
    testNow: "نمایش کارت الان", runBg: "رفتن به پس‌زمینه",
    impTitle: "📂 راهنما و ساختار فایل متنی (.txt)",
    impDesc: "فایل متنی را با انکدینگ UTF-8 و جداکننده (;) بساز. مثال‌ها و پرامپت‌های زیر دقیقاً مطابق زبان‌های انتخابی تو تغییر می‌کنند:",
    fmt1: "۱. ساده (۲ ستونی)", fmt2: "۲. سه‌زبانه (۳ ستونی)", fmt3: "۳. حرفه‌ای کامل (۵ ستونی: مترادف + مثال)",
    copyP: "کپی پرامپت AI", chooseTxt: "انتخاب فایل .txt از سیستم",
    searchPh: "جست‌وجو در کلمات...",
    savedMsg: "کلمه جدید ذخیره شد ✨", settingsSaved: "ذخیره شد و روی کارت اعمال شد ✨",
    copiedP: "پرامپت دقیقِ این زبان‌ها کپی شد 📋",
    importedMsg: (n) => `${n} کلمه اضافه/به‌روز شد 🌷`,
    createdFileMsg: (f, n) => `فایل ${f} ساخته شد (${n} کلمه) ✨`,
    emptyPaste: "لطفاً نام سطح و حداقل یک خط کلمه وارد کن.",
    deckMeta: (t, d) => `${t} کلمه • ${d} آماده مرور`,
    offlineTr: "الان آفلاینی — معنی را دستی وارد کن.",
    noCards: "در سطوح فعال الان کارتی برای مرور نیست ✨"
  }
};

let currentLang = "en";

function toast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 2500);
}

function getSelectedLangTriple() {
  const fl = document.getElementById("frontLang").value;
  const bl = document.getElementById("backLang").value;
  const tl = ["en", "de", "fa"].find(l => l !== fl && l !== bl) || "en";
  return { fl, bl, tl };
}

function updateDynamicExamples() {
  const { fl, bl, tl } = getSelectedLangTriple();
  const S = LANG_SAMPLES[fl], D = LANG_SAMPLES[bl], T = LANG_SAMPLES[tl];

  document.getElementById("inpFront").placeholder = "e.g. " + S.word;
  document.getElementById("inpBack").placeholder = "e.g. " + D.word;
  document.getElementById("inpExtra").placeholder = "e.g. " + T.word;
  document.getElementById("inpSyn").placeholder = "e.g. " + S.syn;
  document.getElementById("inpExample").placeholder = "e.g. " + S.ex;

  document.getElementById("exBasic").textContent = `${S.word};${D.word}`;
  document.getElementById("exTri").textContent = `${S.word};${D.word};${T.word}`;
  document.getElementById("exPro").textContent = `${S.word};${D.word};${T.word};${S.syn};${S.ex}`;
  document.getElementById("pasteContent").placeholder = `${S.word};${D.word};${T.word}\n...`;

  document.getElementById("impFrontLang").value = fl;
  document.getElementById("impBackLang").value = bl;
}

function syncLangPair(changed) {
  const fEl = document.getElementById("frontLang");
  const bEl = document.getElementById("backLang");
  if (fEl.value === bEl.value) {
    const alt = ["fa", "en", "de"].find(l => l !== fEl.value);
    if (changed === "front") bEl.value = alt; else fEl.value = alt;
  }
  updateDynamicExamples();
}

function syncModalLang(changed) {
  const mf = document.getElementById("impFrontLang");
  const mb = document.getElementById("impBackLang");
  if (mf.value === mb.value) {
    const alt = ["fa", "en", "de"].find(l => l !== mf.value);
    if (changed === "front") mb.value = alt; else mf.value = alt;
  }
  document.getElementById("frontLang").value = mf.value;
  document.getElementById("backLang").value = mb.value;
  updateDynamicExamples();
}

function buildDynamicPrompt(kind) {
  const { fl, bl, tl } = getSelectedLangTriple();
  const S = LANG_SAMPLES[fl], D = LANG_SAMPLES[bl], T = LANG_SAMPLES[tl];
  if (kind === "basic") {
    return `Convert the following vocabulary list into a clean UTF-8 .txt file for FlipPop.\nRules:\n- First line must be: #lang:${fl}>${bl}\n- One entry per line, separated strictly by semicolon (;) with NO extra spaces around (;).\n- Format: ${S.rule};${D.name} translation\n- Example: ${S.word};${D.word}\n- Output ONLY inside a plain code block with no commentary.\nWords:`;
  }
  if (kind === "trilingual") {
    return `Convert the following vocabulary list into a 3-column UTF-8 .txt file for FlipPop.\nRules:\n- First line must be: #lang:${fl}>${bl}\n- One entry per line, separated strictly by semicolon (;).\n- Format: ${S.rule};${D.name} translation;${T.name} translation\n- Example: ${S.word};${D.word};${T.word}\n- Output ONLY inside a plain code block with no commentary.\nWords:`;
  }
  return `Convert the following vocabulary list into a 5-column Pro UTF-8 .txt file for FlipPop.\nRules:\n- First line must be: #lang:${fl}>${bl}\n- One entry per line, separated strictly by semicolon (;). Never use semicolons inside sentences.\n- Format: ${S.rule};${D.name} translation;${T.name} translation;${S.name} synonym(s);Short practical ${S.name} example sentence\n- Example: ${S.word};${D.word};${T.word};${S.syn};${S.ex}\n- Output ONLY inside a plain code block with no commentary.\nWords:`;
}

function applyUiLang(lang) {
  currentLang = ["en", "de", "fa"].includes(lang) ? lang : "en";
  document.body.classList.toggle("rtl", currentLang === "fa");
  const dict = I18N[currentLang];
  document.getElementById("subTitle").textContent = dict.subTitle;
  document.getElementById("inpSearch").placeholder = dict.searchPh;
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const k = el.getAttribute("data-i18n");
    if (dict[k]) el.textContent = dict[k];
  });
  document.getElementById("cfgLang").value = currentLang;
  ["en", "de", "fa"].forEach(l => document.getElementById("lp-" + l).classList.toggle("active", l === currentLang));
  updateDynamicExamples();
}

async function setLangQuick(lang) {
  applyUiLang(lang);
  await window.pywebview.api.set_ui_lang(lang);
}

function switchTab(name) {
  const names = ["add", "decks", "list", "settings"];
  document.querySelectorAll(".tab").forEach((t, i) => t.classList.toggle("active", names[i] === name));
  document.querySelectorAll(".panel").forEach(p => p.classList.remove("active"));
  document.getElementById("tab-" + name).classList.add("active");
  if (name === "decks") loadDecks();
  if (name === "list") { populateDeckFilter().then(loadCards); }
}

function togglePastePanel() {
  document.getElementById("pastePanel").classList.toggle("open");
}

async function savePastedDeck() {
  const name = document.getElementById("pasteDeckName").value.trim();
  const content = document.getElementById("pasteContent").value.trim();
  if (!name || !content) { toast(I18N[currentLang].emptyPaste); return; }
  const fl = document.getElementById("frontLang").value;
  const bl = document.getElementById("backLang").value;
  const res = await window.pywebview.api.create_deck_from_text(name, content, fl, bl);
  document.getElementById("pasteDeckName").value = "";
  document.getElementById("pasteContent").value = "";
  document.getElementById("pastePanel").classList.remove("open");
  toast(I18N[currentLang].createdFileMsg(res.file, res.count));
  refreshAll();
  loadDecks();
}

function openImportModal() { updateDynamicExamples(); document.getElementById("importModal").classList.add("open"); }
function closeImportModal() { document.getElementById("importModal").classList.remove("open"); }

async function copyPrompt(kind) {
  const txt = buildDynamicPrompt(kind);
  try { await navigator.clipboard.writeText(txt); }
  catch (e) {
    const ta = document.createElement("textarea"); ta.value = txt;
    document.body.appendChild(ta); ta.select(); document.execCommand("copy"); document.body.removeChild(ta);
  }
  toast(I18N[currentLang].copiedP);
}

function triggerFileBrowse() { const inp = document.getElementById("txtFileInput"); inp.value = ""; inp.click(); }

async function handleTxtSelected(ev) {
  const file = ev.target.files && ev.target.files[0];
  if (!file) return;
  try {
    const text = await file.text();
    const fl = document.getElementById("frontLang").value;
    const bl = document.getElementById("backLang").value;
    const count = await window.pywebview.api.import_text_content(file.name, text, fl, bl);
    closeImportModal();
    toast(I18N[currentLang].importedMsg(count));
    refreshAll();
    loadDecks();
  } catch (err) { toast("Import error: " + err); }
}

async function refreshAll() {
  const st = await window.pywebview.api.get_stats();
  document.getElementById("stTotal").textContent = st.total;
  document.getElementById("stDue").textContent = st.due;
  document.getElementById("stMastered").textContent = st.mastered;

  const cfg = await window.pywebview.api.get_settings();
  applyUiLang(cfg.ui_lang || "en");
  document.getElementById("cfgInterval").value = cfg.interval_min || "8";
  document.getElementById("cfgReadSec").value = cfg.read_sec || "3";
  document.getElementById("cfgAutoHide").checked = (cfg.auto_hide ?? "1") === "1";
  document.getElementById("cfgBidir").checked = cfg.bidirectional === "1";
  document.getElementById("cfgAutostart").checked = !!cfg.autostart;
  const folderName = (cfg.watch_folder || "").split("\\").pop() || "Browse...";
  document.getElementById("cfgFolderBtn").textContent = folderName;
}

function collectSettingsPayload() {
  return {
    ui_lang: document.getElementById("cfgLang").value,
    interval_min: document.getElementById("cfgInterval").value || "8",
    read_sec: document.getElementById("cfgReadSec").value || "3",
    auto_hide: document.getElementById("cfgAutoHide").checked ? "1" : "0",
    bidirectional: document.getElementById("cfgBidir").checked ? "1" : "0",
    autostart: document.getElementById("cfgAutostart").checked,
    default_front_lang: document.getElementById("frontLang").value,
    default_back_lang: document.getElementById("backLang").value,
  };
}

async function liveSyncSettings() {
  await window.pywebview.api.save_settings(collectSettingsPayload());
}

async function saveSettings() {
  await window.pywebview.api.save_settings(collectSettingsPayload());
  toast(I18N[currentLang].settingsSaved);
  refreshAll();
}

async function loadDecks() {
  const decks = await window.pywebview.api.list_decks();
  const box = document.getElementById("deckList");
  box.innerHTML = "";
  if (!decks.length) {
    const p = document.createElement("div");
    p.style.cssText = "text-align:center;color:var(--muted);padding:24px 10px;font-size:13px;font-weight:600;";
    p.textContent = I18N[currentLang].noDecks;
    box.appendChild(p);
    return;
  }
  decks.forEach((d, idx) => {
    const item = document.createElement("div");
    item.className = "deck-item" + (d.enabled ? "" : " disabled");

    const left = document.createElement("div");
    left.className = "row"; left.style.cssText = "flex:1;min-width:0;";
    const num = document.createElement("div"); num.className = "deck-order"; num.textContent = idx + 1;
    const info = document.createElement("div"); info.style.cssText = "min-width:0;";
    const nm = document.createElement("div"); nm.className = "deck-name"; nm.textContent = d.name;
    const mt = document.createElement("div"); mt.className = "deck-meta"; mt.textContent = I18N[currentLang].deckMeta(d.total, d.due);
    info.appendChild(nm); info.appendChild(mt);
    left.appendChild(num); left.appendChild(info);

    const right = document.createElement("div"); right.className = "row";
    const bUp = document.createElement("button"); bUp.className = "btn btn-soft btn-mini"; bUp.textContent = "▲";
    bUp.disabled = idx === 0; bUp.addEventListener("click", () => moveDeck(d.name, -1));
    const bDn = document.createElement("button"); bDn.className = "btn btn-soft btn-mini"; bDn.textContent = "▼";
    bDn.disabled = idx === decks.length - 1; bDn.addEventListener("click", () => moveDeck(d.name, 1));

    const sw = document.createElement("label"); sw.className = "switch";
    const chk = document.createElement("input"); chk.type = "checkbox"; chk.checked = d.enabled;
    chk.addEventListener("change", () => toggleDeck(d.name, chk.checked));
    const sl = document.createElement("span"); sl.className = "slider";
    sw.appendChild(chk); sw.appendChild(sl);

    const bDel = document.createElement("button"); bDel.className = "btn btn-danger btn-mini"; bDel.textContent = "✕";
    bDel.addEventListener("click", () => delDeck(d.name));

    right.appendChild(bUp); right.appendChild(bDn); right.appendChild(sw); right.appendChild(bDel);
    item.appendChild(left); item.appendChild(right);
    box.appendChild(item);
  });
}

async function moveDeck(name, dir) { await window.pywebview.api.move_deck(name, dir); loadDecks(); }
async function toggleDeck(name, enabled) { await window.pywebview.api.set_deck_enabled(name, enabled); loadDecks(); refreshAll(); }
async function delDeck(name) { await window.pywebview.api.delete_deck(name); loadDecks(); refreshAll(); }

async function populateDeckFilter() {
  const decks = await window.pywebview.api.list_decks();
  const sel = document.getElementById("filterDeck");
  const cur = sel.value;
  sel.innerHTML = "";
  const optAll = document.createElement("option"); optAll.value = ""; optAll.textContent = I18N[currentLang].allLevels;
  sel.appendChild(optAll);
  decks.forEach(d => {
    const o = document.createElement("option"); o.value = d.name; o.textContent = `${d.name} (${d.total})`;
    sel.appendChild(o);
  });
  sel.value = cur;
}

async function playSpeech(text, lang) {
  const res = await window.pywebview.api.speak(text, lang);
  if (res && res.mode === "audio" && res.data_url) new Audio(res.data_url).play();
}
async function previewVoice() {
  const word = document.getElementById("inpFront").value.trim();
  if (word) await playSpeech(word, document.getElementById("frontLang").value);
}
async function autoTranslate() {
  const word = document.getElementById("inpFront").value.trim();
  if (!word) return;
  const res = await window.pywebview.api.translate_multi(word, document.getElementById("frontLang").value, document.getElementById("backLang").value);
  if (res && res.primary) {
    document.getElementById("inpBack").value = res.primary;
    if (res.secondary) document.getElementById("inpExtra").value = res.secondary;
  } else { toast(I18N[currentLang].offlineTr); }
}

async function saveManualWord() {
  const f = document.getElementById("inpFront").value.trim();
  const b = document.getElementById("inpBack").value.trim();
  const e = document.getElementById("inpExtra").value.trim();
  const s = document.getElementById("inpSyn").value.trim();
  const ex = document.getElementById("inpExample").value.trim();
  const deck = document.getElementById("inpDeck").value.trim() || "Manual";
  const ok = await window.pywebview.api.add_card(f, b, e, document.getElementById("frontLang").value, document.getElementById("backLang").value, s, ex, deck);
  if (ok) {
    ["inpFront", "inpBack", "inpExtra", "inpSyn", "inpExample"].forEach(id => document.getElementById(id).value = "");
    toast(I18N[currentLang].savedMsg);
    refreshAll();
  }
}

async function loadCards() {
  const cards = await window.pywebview.api.list_cards(document.getElementById("inpSearch").value || "", document.getElementById("filterDeck").value || "");
  const box = document.getElementById("cardList");
  box.innerHTML = "";
  cards.forEach(c => {
    const item = document.createElement("div"); item.className = "word-item";
    const info = document.createElement("div"); info.style.cssText = "flex:1;min-width:0;";
    const wf = document.createElement("div"); wf.className = "word-front"; wf.textContent = c.front; info.appendChild(wf);
    const wb = document.createElement("div"); wb.className = "word-back"; wb.textContent = c.back; info.appendChild(wb);
    if (c.extra) { const w = document.createElement("div"); w.className = "word-extra"; w.textContent = "🌐 " + c.extra; info.appendChild(w); }
    if (c.synonyms) { const w = document.createElement("div"); w.className = "word-extra"; w.textContent = "≈ " + c.synonyms; info.appendChild(w); }
    if (c.example) { const w = document.createElement("div"); w.className = "word-extra"; w.textContent = "💬 " + c.example; info.appendChild(w); }
    const tg = document.createElement("span"); tg.className = "word-tag"; tg.textContent = c.tag || "General"; info.appendChild(tg);

    const acts = document.createElement("div"); acts.className = "row";
    const bSpk = document.createElement("button"); bSpk.className = "btn btn-pink btn-mini"; bSpk.textContent = "🔊";
    bSpk.addEventListener("click", () => playSpeech(c.front, c.front_lang || "en"));
    const bDel = document.createElement("button"); bDel.className = "btn btn-danger btn-mini"; bDel.textContent = "✕";
    bDel.addEventListener("click", () => delCard(c.id));
    acts.appendChild(bSpk); acts.appendChild(bDel);
    item.appendChild(info); item.appendChild(acts);
    box.appendChild(item);
  });
}

async function delCard(id) { await window.pywebview.api.delete_card(id); loadCards(); refreshAll(); }
async function pickFolder() { const p = await window.pywebview.api.pick_watch_folder(); if (p) { refreshAll(); loadDecks(); } }
async function testPopup() { const ok = await window.pywebview.api.show_card_now(); if (!ok) toast(I18N[currentLang].noCards); }
function hideToBg() { window.pywebview.api.hide_dashboard(); }
function quitApp() { window.pywebview.api.quit_app(); }
function openGithub() { window.pywebview.api.open_url("https://github.com/ParisaTabar"); }

window.addEventListener("pywebviewready", refreshAll);
if (window.pywebview) refreshAll();
</script>
</body>
</html>
"""

POPUP_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<style>
__FONT_FACE__
* { box-sizing: border-box; margin: 0; padding: 0; user-select: none; font-synthesis: weight; }
html, body {
  width: 100%; height: 100%;
  background: transparent !important;
  overflow: hidden;
  font-family: 'YekanBakhFA', 'Inter', 'Segoe UI', 'Yekan Bakh', 'Yekan Bakh NoEn', sans-serif;
}
body.rtl { font-family: 'YekanBakhFull', 'YekanBakhFA', 'Yekan Bakh', 'Yekan Bakh NoEn', Tahoma, sans-serif; }
button { font-family: inherit; }

.stage {
  width: 100%; height: 100%; padding: 20px;
  display: flex; align-items: center; justify-content: center;
  opacity: 0; transform: translateY(18px) scale(0.92);
  transition: opacity 0.38s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.38s cubic-bezier(0.22, 1, 0.36, 1);
}
.stage.visible { opacity: 1; transform: translateY(0) scale(1); }
.stage.vanish { opacity: 0; transform: translateY(-14px) scale(0.9); }

.scene { width: 100%; height: 100%; perspective: 1200px; }
.card-3d {
  position: relative; width: 100%; height: 100%;
  transform-style: preserve-3d;
  transition: transform 0.62s cubic-bezier(0.22, 1, 0.36, 1);
}
.card-3d.flipped { transform: rotateY(180deg); }

.face {
  position: absolute; inset: 0;
  backface-visibility: hidden; -webkit-backface-visibility: hidden;
  border-radius: 26px;
  background:
    radial-gradient(circle at 12% 14%, rgba(255, 206, 232, 0.80) 0%, transparent 52%),
    radial-gradient(circle at 88% 82%, rgba(196, 240, 228, 0.76) 0%, transparent 52%),
    radial-gradient(circle at 86% 14%, rgba(212, 198, 255, 0.82) 0%, transparent 50%),
    rgba(255, 252, 255, 0.90);
  backdrop-filter: blur(18px);
  border: 1.5px solid rgba(255, 255, 255, 0.95);
  box-shadow: 0 18px 36px rgba(96, 70, 148, 0.24), inset 0 1px 0 rgba(255,255,255,0.92);
  display: flex; flex-direction: column; overflow: hidden;
}
.face-back { transform: rotateY(180deg); }

.card-head { display: flex; align-items: center; justify-content: space-between; padding: 12px 14px 4px; gap: 6px; }
.pill-tag {
  background: rgba(255, 255, 255, 0.80);
  border: 1px solid rgba(190, 165, 238, 0.42);
  color: #6b4c9e; font-size: 11px; font-weight: 800;
  padding: 4px 10px; border-radius: 999px; max-width: 175px;
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}
.icon-row { display: flex; gap: 5px; flex-shrink: 0; }
.icon-btn {
  border: none; border-radius: 999px; height: 28px; padding: 0 9px;
  background: rgba(255, 255, 255, 0.86); color: #6c468f; font-size: 12px; font-weight: 800;
  cursor: pointer; transition: 0.18s; box-shadow: 0 3px 10px rgba(120, 90, 170, 0.12);
}
.icon-btn:hover { background: #fff; transform: translateY(-1px); }
.icon-btn:disabled { opacity: 0.38; cursor: not-allowed; transform: none; }
.icon-btn.nav-btn { background: #e0f7ff; color: #0369a1; }
.icon-btn.close-btn { background: #ffe4ea; color: #be123c; }

.card-center {
  flex: 1; display: flex; flex-direction: column;
  align-items: center; justify-content: center;
  padding: 6px 20px; text-align: center; cursor: pointer;
}
.word-main { font-size: 26px; font-weight: 800; color: #31234e; line-height: 1.3; word-break: break-word; }
.word-main.fa {
  font-family: 'YekanBakhFull', 'YekanBakhFA', 'Yekan Bakh', 'Yekan Bakh NoEn', Tahoma, sans-serif;
  direction: rtl; font-size: 29px; font-weight: 800; color: #7b2d5b;
}
.meta-row { display: flex; flex-wrap: wrap; gap: 5px; justify-content: center; margin-top: 7px; }
.meta-pill {
  font-size: 12px; font-weight: 700; color: #5f4b86;
  background: rgba(255,255,255,0.78); border: 1px solid rgba(186,164,232,0.34);
  padding: 3px 10px; border-radius: 999px;
}
.meta-example {
  margin-top: 7px; font-size: 12px; font-weight: 600; color: #4e3f6e;
  background: rgba(255,255,255,0.62); padding: 5px 11px; border-radius: 10px;
  max-width: 100%; line-height: 1.4;
}
.hint-tap { margin-bottom: 14px; font-size: 12px; font-weight: 700; color: #805c9e; text-align: center; cursor: pointer; }

.back-footer { padding: 4px 14px 13px; text-align: center; }
.cute-msg { font-size: 12.5px; font-weight: 800; color: #7e3d6b; margin-bottom: 7px; min-height: 18px; }
.rate-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; }
.rate-btn {
  border: none; border-radius: 13px; padding: 8px 4px;
  font-size: 12.5px; font-weight: 800; cursor: pointer; transition: 0.18s;
  box-shadow: 0 4px 10px rgba(80, 60, 120, 0.08);
}
.rate-btn:disabled { opacity: 0.42; cursor: not-allowed; transform: none !important; }
.rate-btn:not(:disabled):hover { transform: translateY(-2px); filter: brightness(0.98); }

.r-again { background: #ffe0ea; color: #9c2f53; }
.r-hard  { background: #fff0d4; color: #945d14; }
.r-good  { background: #e8e4ff; color: #4a3b96; }
.r-easy  { background: #daf7ec; color: #1d6e52; }
</style>
</head>
<body>
  <div class="stage" id="stage">
    <div class="scene">
      <div class="card-3d" id="card3d">

        <div class="face face-front">
          <div class="card-head pywebview-drag-region">
            <span class="pill-tag" id="tagFront">✦ FlipPop</span>
            <div class="icon-row">
              <button class="icon-btn nav-btn" id="btnPrevF" style="display:none;" onclick="goPrev(event)" title="Previous">⏮</button>
              <button class="icon-btn nav-btn" id="btnNextF" style="display:none;" onclick="goNext(event)" title="Next">⏭</button>
              <button class="icon-btn" onclick="speakWord(event)">🔊</button>
              <button class="icon-btn" onclick="openCfg(event)">⚙</button>
              <button class="icon-btn close-btn" id="btnCloseF" style="display:none;" onclick="manualClose(event)">✕</button>
            </div>
          </div>
          <div class="card-center" onclick="flipCard()">
            <div class="word-main" id="frontWord"><b>apartment</b></div>
          </div>
          <div class="hint-tap" id="tapHint" onclick="flipCard()">Click card to flip ✨</div>
        </div>

        <div class="face face-back">
          <div class="card-head pywebview-drag-region">
            <span class="pill-tag" id="tagBack">✨ Meaning</span>
            <div class="icon-row">
              <button class="icon-btn nav-btn" id="btnPrevB" style="display:none;" onclick="goPrev(event)" title="Previous">⏮</button>
              <button class="icon-btn nav-btn" id="btnNextB" style="display:none;" onclick="goNext(event)" title="Next">⏭</button>
              <button class="icon-btn" onclick="flipCard(event)" title="Flip">↻</button>
              <button class="icon-btn" onclick="speakWord(event)">🔊</button>
              <button class="icon-btn" onclick="openCfg(event)">⚙</button>
              <button class="icon-btn close-btn" id="btnCloseB" style="display:none;" onclick="manualClose(event)">✕</button>
            </div>
          </div>
          <div class="card-center" onclick="flipCard()">
            <div class="word-main" id="backWord"><b>آپارتمان</b></div>
            <div class="meta-row" id="metaRow"></div>
            <div class="meta-example" id="exampleBox" style="display:none;"></div>
          </div>
          <div class="back-footer">
            <div class="cute-msg" id="cuteMsg"></div>
            <div class="rate-grid" id="rateGrid">
              <button class="rate-btn r-again" id="btn1" disabled onclick="rate(1)">Again</button>
              <button class="rate-btn r-hard"  id="btn2" disabled onclick="rate(2)">Hard</button>
              <button class="rate-btn r-good"  id="btn3" disabled onclick="rate(3)">Good</button>
              <button class="rate-btn r-easy"  id="btn4" disabled onclick="rate(4)">Easy</button>
            </div>
          </div>
        </div>

      </div>
    </div>
  </div>

<script>
const PROMPTS = {
  en: ["How did it feel? Easy or tricky? ✨", "Be honest — did you nail it? 🌸", "How well did you remember? 💫", "Rate this memory spark! 🌷"],
  de: ["Wie lief's? Leicht oder knifflig? ✨", "Hand aufs Herz — hast du es gewusst? 🌸", "Wie gut konntest du dich erinnern? 💫", "Bewerte dein Gedächtnis! 🌷"],
  fa: ["راستشو بگو، آسون بود یا سخت؟ ✨", "خب چطور بود؟ یادت بود یا اذیتت کرد؟ 🌸", "به حافظه‌ات چه نمره‌ای می‌دی؟ 💫", "این یکی تو ذهنت مونده بود؟ 🌷"]
};
const BYE = {
  en: { 1: "No worries — see you soon! 💪", 2: "Got it, we'll practice more 🌱", 3: "Nice! Scheduled ahead ✨", 4: "Awesome! Locked in memory 🌟" },
  de: { 1: "Kein Problem — bis gleich! 💪", 2: "Alles klar, wir üben weiter 🌱", 3: "Super! Für später geplant ✨", 4: "Mega! Fest im Gedächtnis 🌟" },
  fa: { 1: "اشکال نداره، زود دوباره می‌بینیش 💪", 2: "یکم تمرین می‌خواد، حواسم هست 🌱", 3: "آفرین! رفت برای مرور بعدی ✨", 4: "ایول! دیگه ملکه ذهنت شده 🌟" }
};
const BTNS = {
  en: ["Again", "Hard", "Good", "Easy"],
  de: ["Nochmal", "Schwer", "Gut", "Einfach"],
  fa: ["دوباره", "سخت", "خوب", "عالی"]
};
const TEXTS = {
  en: { backTag: "✨ Meaning", tapHint: "Click card to flip ✨", wait: (s) => `Take a moment to read... (${s}s)`, allDone: "All due cards done! 🎉" },
  de: { backTag: "✨ Bedeutung", tapHint: "Zum Umdrehen klicken ✨", wait: (s) => `Kurz lesen... (${s} Sek.)`, allDone: "Alle fälligen Karten erledigt! 🎉" },
  fa: { backTag: "✨ پشت کارت", tapHint: "روی کارت بزن تا بچرخه ✨", wait: (s) => `یه لحظه بخونش... (${s} ثانیه)`, allDone: "همه کارت‌های الان تموم شدن! 🎉" }
};

let currentCard = null;
let uiLang = "en";
let readSec = 3;
let autoHide = true;
let canPrev = false;
let timerHandle = null;
let isFlipped = false;
let hasRevealedOnce = false;
let isRated = false;

function refreshControlsVisual() {
  document.body.classList.toggle("rtl", uiLang === "fa");
  const showManual = !autoHide ? "inline-block" : "none";
  ["btnPrevF", "btnNextF", "btnCloseF", "btnPrevB", "btnNextB", "btnCloseB"].forEach(id => {
    document.getElementById(id).style.display = showManual;
  });
  ["btnPrevF", "btnPrevB"].forEach(id => {
    document.getElementById(id).disabled = !canPrev;
  });

  document.getElementById("tagBack").textContent = TEXTS[uiLang].backTag;
  document.getElementById("tapHint").textContent = TEXTS[uiLang].tapHint;

  const labels = BTNS[uiLang];
  const grid = document.getElementById("rateGrid");
  grid.style.direction = uiLang === "fa" ? "rtl" : "ltr";
  for (let i = 1; i <= 4; i++) {
    document.getElementById("btn" + i).textContent = labels[i - 1];
  }
}

window.applyLiveSettings = function(cfg) {
  if (!cfg) return;
  if (cfg.ui_lang && ["en", "de", "fa"].includes(cfg.ui_lang)) uiLang = cfg.ui_lang;
  if (cfg.read_sec) readSec = Math.max(1, parseInt(cfg.read_sec, 10));
  if (typeof cfg.auto_hide === "boolean") autoHide = cfg.auto_hide;
  if (typeof cfg.can_prev === "boolean") canPrev = cfg.can_prev;
  refreshControlsVisual();
};

window.loadCard = function(payload) {
  clearInterval(timerHandle);
  currentCard = payload.card;
  uiLang = ["en", "de", "fa"].includes(payload.ui_lang) ? payload.ui_lang : "en";
  readSec = Math.max(1, parseInt(payload.read_sec || 3, 10));
  autoHide = payload.auto_hide !== false;
  canPrev = !!payload.can_prev;
  isFlipped = false;
  hasRevealedOnce = false;
  isRated = false;

  const card3d = document.getElementById("card3d");
  const stage = document.getElementById("stage");
  card3d.classList.remove("flipped");
  stage.classList.remove("vanish");

  refreshControlsVisual();

  const rev = !!currentCard.reverse;
  const fText = rev ? currentCard.back : currentCard.front;
  const bText = rev ? currentCard.front : currentCard.back;
  const fLang = rev ? (currentCard.back_lang || "fa") : (currentCard.front_lang || "en");
  const bLang = rev ? (currentCard.front_lang || "en") : (currentCard.back_lang || "fa");

  document.getElementById("tagFront").textContent = "✦ " + (currentCard.tag || "FlipPop");

  const fw = document.getElementById("frontWord");
  fw.innerHTML = "";
  const fb = document.createElement("b"); fb.textContent = fText; fw.appendChild(fb);
  fw.className = "word-main" + (fLang === "fa" ? " fa" : "");

  const bw = document.getElementById("backWord");
  bw.innerHTML = "";
  const bb = document.createElement("b"); bb.textContent = bText; bw.appendChild(bb);
  bw.className = "word-main" + (bLang === "fa" ? " fa" : "");

  const metaRow = document.getElementById("metaRow");
  metaRow.innerHTML = "";
  if (currentCard.extra) {
    const s = document.createElement("span"); s.className = "meta-pill"; s.textContent = "🌐 " + currentCard.extra;
    metaRow.appendChild(s);
  }
  if (currentCard.synonyms) {
    const s = document.createElement("span"); s.className = "meta-pill"; s.textContent = "≈ " + currentCard.synonyms;
    metaRow.appendChild(s);
  }

  const exBox = document.getElementById("exampleBox");
  if (currentCard.example) {
    exBox.textContent = "💬 " + currentCard.example;
    exBox.style.display = "block";
  } else {
    exBox.style.display = "none";
  }

  for (let i = 1; i <= 4; i++) document.getElementById("btn" + i).disabled = true;
  document.getElementById("cuteMsg").textContent = "";

  requestAnimationFrame(() => stage.classList.add("visible"));
};

function flipCard(ev) {
  if (ev) ev.stopPropagation();
  if (!currentCard || isRated) return;
  isFlipped = !isFlipped;
  document.getElementById("card3d").classList.toggle("flipped", isFlipped);

  if (isFlipped && !hasRevealedOnce) {
    hasRevealedOnce = true;
    let left = readSec;
    const msg = document.getElementById("cuteMsg");
    const updateMsg = () => {
      if (left > 0) {
        msg.textContent = TEXTS[uiLang].wait(left);
        left--;
      } else {
        clearInterval(timerHandle);
        const list = PROMPTS[uiLang];
        msg.textContent = list[Math.floor(Math.random() * list.length)];
        for (let i = 1; i <= 4; i++) document.getElementById("btn" + i).disabled = false;
      }
    };
    updateMsg();
    timerHandle = setInterval(updateMsg, 1000);
  }
}

async function speakWord(ev) {
  ev.stopPropagation();
  if (!currentCard) return;
  const res = await window.pywebview.api.speak(currentCard.front, currentCard.front_lang || "en");
  if (res && res.mode === "audio" && res.data_url) new Audio(res.data_url).play();
}

function openCfg(ev) { ev.stopPropagation(); window.pywebview.api.open_dashboard(); }

async function goPrev(ev) {
  ev.stopPropagation();
  const payload = await window.pywebview.api.prev_card();
  if (payload && payload.card) window.loadCard(payload);
}

async function goNext(ev) {
  ev.stopPropagation();
  if (!currentCard) return;
  const payload = await window.pywebview.api.next_card(currentCard.id);
  if (payload && payload.card) window.loadCard(payload);
}

function manualClose(ev) {
  ev.stopPropagation();
  const stage = document.getElementById("stage");
  stage.classList.remove("visible");
  stage.classList.add("vanish");
  setTimeout(() => window.pywebview.api.finish_popup(), 360);
}

async function rate(score) {
  if (!currentCard || isRated) return;
  isRated = true;
  for (let i = 1; i <= 4; i++) document.getElementById("btn" + i).disabled = true;
  document.getElementById("cuteMsg").textContent = BYE[uiLang][score];
  const res = await window.pywebview.api.submit_review(currentCard.id, score);

  if (res && !res.auto_hide && res.next_payload && res.next_payload.card) {
    setTimeout(() => window.loadCard(res.next_payload), 500);
  } else {
    if (res && !res.auto_hide) {
      setTimeout(() => { document.getElementById("cuteMsg").textContent = TEXTS[uiLang].allDone; }, 320);
    }
    setTimeout(() => {
      const stage = document.getElementById("stage");
      stage.classList.remove("visible");
      stage.classList.add("vanish");
      setTimeout(() => window.pywebview.api.finish_popup(), 380);
    }, 620);
  }
}
</script>
</body>
</html>
"""