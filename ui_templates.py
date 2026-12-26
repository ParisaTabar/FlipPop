DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8" />
<style>
__FONT_FACE__
:root {
  --bg-page: radial-gradient(circle at 10% 10%, #fce8f4 0%, transparent 45%),
             radial-gradient(circle at 90% 15%, #e5e9ff 0%, transparent 45%),
             radial-gradient(circle at 50% 95%, #e3f9f2 0%, transparent 50%),
             #faf8ff;
  --glass: rgba(255, 255, 255, 0.84);
  --glass-strong: rgba(255, 255, 255, 0.96);
  --glass-soft: rgba(255, 255, 255, 0.72);
  --border: rgba(186, 164, 232, 0.36);
  --border-strong: rgba(255, 255, 255, 0.94);
  --text: #2c2242;
  --text-strong: #1f1733;
  --muted: #6f628c;
  --lav: #7c5ce6;
  --lav-soft: #efe8ff;
  --lav-txt: #5638bf;
  --pink-soft: #ffe8f2;
  --pink-txt: #a13d6c;
  --mint-soft: #e3f9f0;
  --mint-txt: #186b4e;
  --danger-soft: #ffe4e8;
  --danger-txt: #be123c;
  --warn-bg: rgba(245, 158, 11, 0.14);
  --warn-border: rgba(245, 158, 11, 0.48);
  --input-bg: rgba(255, 255, 255, 0.96);
  --shadow: 0 8px 22px rgba(120, 96, 175, 0.08);
  --font-main: 'YekanBakhFA', -apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', 'Yekan Bakh', sans-serif;
  --font-fa: 'YekanBakhFull', 'YekanBakhFA', 'Yekan Bakh', Tahoma, sans-serif;
  --font-code: 'YekanBakhFA', 'Cascadia Code', Consolas, monospace;
}

[data-theme="dark"] {
  --bg-page: radial-gradient(circle at 12% 14%, rgba(168, 85, 247, 0.26) 0%, transparent 46%),
             radial-gradient(circle at 88% 18%, rgba(56, 189, 248, 0.20) 0%, transparent 46%),
             radial-gradient(circle at 52% 96%, rgba(236, 72, 153, 0.20) 0%, transparent 52%),
             #110d20;
  --glass: rgba(24, 20, 44, 0.78);
  --glass-strong: rgba(28, 23, 52, 0.96);
  --glass-soft: rgba(22, 18, 40, 0.74);
  --border: rgba(167, 139, 250, 0.24);
  --border-strong: rgba(196, 181, 253, 0.18);
  --text: #f3effe;
  --text-strong: #ffffff;
  --muted: #b3a6d4;
  --lav: #a78bfa;
  --lav-soft: rgba(139, 108, 232, 0.22);
  --lav-txt: #d8c8ff;
  --pink-soft: rgba(244, 114, 182, 0.20);
  --pink-txt: #fbcfe8;
  --mint-soft: rgba(45, 212, 191, 0.18);
  --mint-txt: #99f6e4;
  --danger-soft: rgba(244, 63, 94, 0.22);
  --danger-txt: #fda4af;
  --warn-bg: rgba(245, 158, 11, 0.16);
  --warn-border: rgba(251, 191, 36, 0.45);
  --input-bg: rgba(17, 14, 33, 0.90);
  --shadow: 0 12px 30px rgba(0, 0, 0, 0.42);
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; user-select: none; font-synthesis: weight; }
html, body { height: 100%; }
body {
  font-family: var(--font-main);
  color: var(--text);
  background: var(--bg-page);
  padding: 12px 15px 10px;
  overflow-x: hidden;
  font-size: 13px;
  transition: background 0.3s ease, color 0.25s ease;
}
body.rtl { direction: rtl; font-family: var(--font-fa); font-size: 13.5px; }
input, select, option, button, textarea { font-family: inherit; }
input, select, textarea { user-select: text; }

.ico { width: 14px; height: 14px; flex-shrink: 0; display: inline-block; vertical-align: middle; }
.ico-sm { width: 12px; height: 12px; flex-shrink: 0; display: inline-block; vertical-align: middle; }

.app-shell { width: 100%; max-width: 900px; margin: 0 auto; display: flex; flex-direction: column; min-height: calc(100vh - 22px); }

.topbar { display: flex; align-items: center; justify-content: space-between; margin-bottom: 9px; gap: 8px; }
.brand { display: flex; align-items: center; gap: 10px; }
.brand-badge {
  width: 38px; height: 38px; border-radius: 12px;
  background: linear-gradient(135deg, #5e42c6 0%, #9b6cf3 52%, #f472b6 100%);
  display: grid; place-items: center; color: #fff; font-weight: 800; font-size: 16px;
  box-shadow: 0 6px 16px rgba(124, 77, 232, 0.30), inset 0 1px 1px rgba(255,255,255,0.45);
  overflow: hidden; flex-shrink: 0; padding: 4px;
}
.brand-badge img { width: 100%; height: 100%; object-fit: contain; }
.brand h1 { font-size: 17.5px; font-weight: 800; letter-spacing: -0.3px; display: flex; align-items: center; gap: 6px; line-height: 1.15; }
.brand p { font-size: 11px; font-weight: 600; color: var(--muted); }

.top-controls { display: flex; align-items: center; gap: 6px; }

.pro-pill {
  border: none; cursor: pointer; padding: 2.5px 8px; border-radius: 999px;
  background: linear-gradient(135deg, #f59e0b, #ec4899);
  color: #fff; font-size: 10px; font-weight: 800; letter-spacing: 0.4px;
  box-shadow: 0 3px 10px rgba(236, 72, 153, 0.28); transition: 0.16s;
}
.pro-pill:hover { transform: translateY(-1px); filter: brightness(1.06); }

.user-btn {
  border: 1px solid var(--border); background: var(--glass); color: var(--text);
  height: 28px; padding: 0 9px; border-radius: 9px; font-size: 11.5px; font-weight: 700;
  cursor: pointer; display: inline-flex; align-items: center; gap: 5px; transition: 0.16s;
}
.user-btn:hover { border-color: var(--lav); }

.theme-switch {
  position: relative; width: 50px; height: 26px; border-radius: 999px;
  background: linear-gradient(135deg, #fef3c7, #e0e7ff);
  border: 1px solid var(--border); cursor: pointer;
  display: inline-flex; align-items: center; justify-content: space-between;
  padding: 0 6px; transition: 0.28s ease; flex-shrink: 0; color: #b45309;
}
[data-theme="dark"] .theme-switch {
  background: linear-gradient(135deg, #1e1b4b, #4c1d95);
  border-color: rgba(196, 181, 253, 0.38); color: #e9d5ff;
}
.theme-knob {
  position: absolute; top: 2px; left: 2.5px; width: 20px; height: 20px; border-radius: 50%;
  background: #fff; box-shadow: 0 2px 6px rgba(0,0,0,0.22);
  transition: transform 0.26s cubic-bezier(0.22, 1, 0.36, 1);
}
[data-theme="dark"] .theme-knob { transform: translateX(23px); background: #c4b5fd; }

.lang-pills {
  display: inline-flex; gap: 2px; padding: 2.5px; border-radius: 9px;
  background: var(--glass); border: 1px solid var(--border); direction: ltr;
}
.lang-pill {
  border: none; background: transparent; color: var(--muted);
  padding: 3.5px 7.5px; border-radius: 6.5px; font-size: 10.8px; font-weight: 800;
  cursor: pointer; transition: 0.16s;
}
.lang-pill.active {
  background: linear-gradient(135deg, #7c5ce6, #a874f5);
  color: #fff; box-shadow: 0 2px 8px rgba(124, 92, 230, 0.28);
}

.warn-banner {
  display: none; align-items: center; justify-content: space-between; flex-wrap: wrap;
  gap: 8px; padding: 7px 11px; border-radius: 12px;
  background: var(--warn-bg); border: 1px solid var(--warn-border);
  color: var(--text-strong); font-size: 11.4px; font-weight: 700; margin-bottom: 8px;
}
.warn-banner.show { display: flex; animation: fadeUp 0.2s ease; }
.warn-left { display: flex; align-items: center; gap: 6px; flex: 1; min-width: 180px; line-height: 1.45; }
.warn-actions { display: flex; gap: 5px; flex-shrink: 0; flex-wrap: wrap; }

.input-warn {
  display: none; align-items: center; justify-content: space-between; gap: 6px;
  margin-top: 4px; padding: 4px 8px; border-radius: 8px;
  background: var(--warn-bg); border: 1px solid var(--warn-border);
  font-size: 10.8px; font-weight: 700; color: var(--text-strong);
}
.input-warn.show { display: flex; }

.stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-bottom: 9px; }
.stat-card {
  background: var(--glass); backdrop-filter: blur(14px);
  border: 1px solid var(--border-strong);
  box-shadow: var(--shadow);
  border-radius: 14px; padding: 7px 8px; text-align: center;
}
.stat-num { font-size: 19px; font-weight: 800; color: var(--lav-txt); line-height: 1.15; }
.stat-lbl { font-size: 11px; font-weight: 700; color: var(--muted); margin-top: 1px; }

.tabs {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 4px; padding: 4px; border-radius: 13px;
  background: var(--glass-soft); border: 1px solid var(--border); margin-bottom: 9px;
}
.tab {
  border: none; background: transparent; color: var(--muted);
  padding: 7px 5px; border-radius: 9px; font-weight: 800; font-size: 12px;
  cursor: pointer; transition: 0.18s; white-space: nowrap;
}
.tab.active {
  background: linear-gradient(135deg, #7c5ce6, #a874f5);
  color: #fff; box-shadow: 0 3px 10px rgba(124, 92, 230, 0.26);
}

.panel { display: none; flex: 1; }
.panel.active { display: block; animation: fadeUp 0.18s ease; }
@keyframes fadeUp { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }

.glass-box {
  background: var(--glass); backdrop-filter: blur(16px);
  border: 1px solid var(--border-strong);
  border-radius: 18px; padding: 12px 14px;
  box-shadow: var(--shadow);
  margin-bottom: 9px;
}
.row { display: flex; gap: 8px; align-items: center; }
.field { margin-bottom: 7px; }
.field label {
  display: flex; justify-content: space-between; align-items: center;
  font-size: 11.4px; font-weight: 700; color: var(--muted); margin-bottom: 3px;
}
input[type="text"], input[type="number"], select, textarea {
  width: 100%; padding: 7px 10px; border-radius: 10px;
  border: 1px solid var(--border); background: var(--input-bg);
  color: var(--text); font-size: 12.5px; outline: none; transition: 0.18s;
}
textarea { resize: vertical; min-height: 96px; line-height: 1.5; font-family: var(--font-code); font-size: 11.8px; }
input:focus, select:focus, textarea:focus { border-color: var(--lav); box-shadow: 0 0 0 3px rgba(124, 92, 230, 0.15); }
input.mismatch-ring { border-color: #f59e0b; box-shadow: 0 0 0 2px rgba(245, 158, 11, 0.22); }

.swap-btn {
  width: 32px; height: 32px; margin-top: 15px; border-radius: 10px; flex-shrink: 0;
  border: 1px solid var(--border); background: var(--lav-soft); color: var(--lav-txt);
  cursor: pointer; display: grid; place-items: center; transition: 0.18s;
}
.swap-btn:hover { background: var(--lav); color: #fff; }

.third-lang-bar {
  display: flex; align-items: center; justify-content: space-between; gap: 8px;
  padding: 5px 9px; border-radius: 10px; background: var(--glass-soft);
  border: 1px dashed var(--border); margin-bottom: 7px; font-size: 11.3px; font-weight: 700; color: var(--muted);
}
.third-lang-bar select { width: 150px; padding: 3.5px 8px; font-size: 11.3px; border-radius: 8px; }

.btn {
  border: none; border-radius: 11px; padding: 7.5px 12px; font-size: 12.4px;
  font-weight: 800; cursor: pointer; transition: all 0.16s;
  display: inline-flex; align-items: center; justify-content: center; gap: 6px;
}
.btn:active { transform: scale(0.97); }
.btn-primary {
  background: linear-gradient(135deg, #7c5ce6, #b573f2); color: #fff;
  box-shadow: 0 4px 13px rgba(124, 92, 230, 0.25);
}
.btn-primary:hover { filter: brightness(1.05); }
.btn-mint { background: var(--mint-soft); color: var(--mint-txt); }
.btn-pink { background: var(--pink-soft); color: var(--pink-txt); }
.btn-soft { background: var(--lav-soft); color: var(--lav-txt); }
.btn-mini { padding: 4px 8px; font-size: 11px; border-radius: 8px; gap: 4px; }
.btn-danger { background: var(--danger-soft); color: var(--danger-txt); }

.footer-dock {
  background: var(--glass-soft);
  border: 1px solid var(--border);
  border-radius: 15px; padding: 6px;
  display: grid; grid-template-columns: 1fr 1fr; gap: 8px;
  margin-top: auto;
}
.btn-launch {
  background: linear-gradient(135deg, #0ea5e9, #14b8a6);
  color: #ffffff; box-shadow: 0 5px 14px rgba(14, 165, 233, 0.26);
}
.btn-launch:hover { filter: brightness(1.05); }
.btn-amber {
  background: linear-gradient(135deg, #fff3d6, #ffe8be);
  color: #8c520a; border: 1px solid #f7d794;
}
[data-theme="dark"] .btn-amber {
  background: linear-gradient(135deg, rgba(245, 158, 11, 0.22), rgba(217, 119, 6, 0.22));
  color: #fde68a; border-color: rgba(245, 158, 11, 0.35);
}

.deck-list { max-height: 270px; overflow-y: auto; display: flex; flex-direction: column; gap: 7px; margin-bottom: 10px; }
.card-list { max-height: calc(100vh - 300px); min-height: 210px; overflow-y: auto; display: flex; flex-direction: column; gap: 7px; }
@media (min-width: 760px) { .card-list { display: grid; grid-template-columns: repeat(2, 1fr); } }

.deck-item, .word-item {
  display: flex; align-items: center; justify-content: space-between; gap: 8px;
  padding: 8.5px 11px; border-radius: 13px; background: var(--glass-strong);
  border: 1px solid var(--border);
}
.deck-item.disabled { opacity: 0.52; }
.deck-order {
  width: 24px; height: 24px; border-radius: 7px; background: var(--lav-soft); color: var(--lav-txt);
  display: grid; place-items: center; font-size: 11.5px; font-weight: 800; flex-shrink: 0;
}
.deck-name, .word-front { font-size: 13px; font-weight: 800; color: var(--text-strong); }
.deck-meta, .word-extra { font-size: 11px; font-weight: 600; color: var(--muted); margin-top: 2px; }
.lang-chip {
  display: inline-block; font-size: 10px; font-weight: 800; text-transform: uppercase;
  padding: 1px 6px; border-radius: 6px; background: var(--lav-soft); color: var(--lav-txt);
  margin-inline-start: 5px; direction: ltr;
}
.word-back { font-size: 13px; font-weight: 700; color: var(--pink-txt); margin-top: 2px; }
.deck-hint { font-size: 11.5px; font-weight: 600; color: var(--muted); margin-bottom: 8px; line-height: 1.5; }
.word-tag {
  display: inline-block; margin-top: 3px; font-size: 10px; font-weight: 700;
  background: var(--lav-soft); color: var(--lav-txt); padding: 1.5px 7px; border-radius: 999px;
}

.setting-row {
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 6.5px 0; border-bottom: 1px solid var(--border);
  font-size: 12.2px; font-weight: 700;
}
.setting-row:last-child { border-bottom: none; }
.setting-sub { font-size: 10.6px; font-weight: 500; color: var(--muted); margin-top: 1px; }

.switch { position: relative; width: 40px; height: 22px; display: inline-block; flex-shrink: 0; }
.switch input { opacity: 0; width: 0; height: 0; }
.slider { position: absolute; cursor: pointer; inset: 0; background: #cfc6e4; border-radius: 999px; transition: 0.2s; }
[data-theme="dark"] .slider { background: rgba(255,255,255,0.18); }
.slider:before {
  content: ""; position: absolute; height: 16px; width: 16px; left: 3px; bottom: 3px;
  background: white; border-radius: 50%; transition: 0.2s; box-shadow: 0 2px 5px rgba(0,0,0,0.18);
}
input:checked + .slider { background: linear-gradient(135deg, #7c5ce6, #b573f2); }
input:checked + .slider:before { transform: translateX(18px); }

.credit { margin-top: 7px; text-align: center; font-size: 11px; font-weight: 600; color: var(--muted); }
.credit a { color: var(--lav-txt); font-weight: 800; text-decoration: none; cursor: pointer; }
.credit a:hover { text-decoration: underline; }

/* MODALS */
.modal-bg {
  position: fixed; inset: 0; background: rgba(15, 12, 29, 0.54);
  backdrop-filter: blur(7px); display: none; align-items: center; justify-content: center;
  padding: 12px; z-index: 60;
}
.modal-bg.open { display: flex; animation: fadeUp 0.18s ease; }
.modal-card {
  width: 100%; max-width: 540px; max-height: 92vh; overflow-y: auto;
  background: var(--glass-strong); border: 1.5px solid var(--border-strong);
  border-radius: 20px; padding: 15px 16px;
  box-shadow: 0 20px 46px rgba(10, 6, 26, 0.36);
}
.modal-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.modal-head h3 { font-size: 14.5px; font-weight: 800; color: var(--text-strong); display: flex; align-items: center; gap: 6px; }
.modal-tabs { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin-bottom: 10px; }
.modal-tab {
  border: 1px solid var(--border); background: var(--glass-soft); color: var(--muted);
  padding: 6.5px; border-radius: 9px; font-weight: 800; font-size: 11.8px; cursor: pointer;
  display: inline-flex; align-items: center; justify-content: center; gap: 5px;
}
.modal-tab.active { background: var(--lav-soft); color: var(--lav-txt); border-color: var(--lav); }

.guide-steps {
  background: var(--glass-soft); border: 1px solid var(--border); border-radius: 12px;
  padding: 8px 11px; margin-bottom: 9px; font-size: 11.3px; color: var(--muted); line-height: 1.65;
}
.guide-steps b { color: var(--text-strong); }
.guide-steps ol { padding-inline-start: 16px; margin-top: 3px; }

.fmt-box {
  background: var(--glass-soft); border: 1px solid var(--border); border-radius: 12px;
  padding: 8px 10px; margin-bottom: 7px;
}
.fmt-title { display: flex; justify-content: space-between; align-items: center; font-size: 11.6px; font-weight: 800; color: var(--lav-txt); margin-bottom: 4px; gap: 8px; }
.fmt-code {
  font-family: var(--font-code); font-size: 11.2px; color: var(--text);
  background: var(--input-bg); padding: 5px 8px; border-radius: 7px; direction: ltr; text-align: left;
  overflow-x: auto; white-space: nowrap;
}

.pro-feature {
  display: flex; align-items: flex-start; gap: 10px; padding: 8px 10px; border-radius: 12px;
  background: var(--glass-soft); border: 1px solid var(--border); margin-bottom: 7px;
}
.pro-ico-box {
  width: 28px; height: 28px; border-radius: 8px; background: var(--lav-soft); color: var(--lav-txt);
  display: grid; place-items: center; flex-shrink: 0; margin-top: 1px;
}
.pro-feature-title { font-size: 12.4px; font-weight: 800; color: var(--text-strong); display: flex; align-items: center; gap: 6px; }
.pro-feature-desc { font-size: 11.2px; color: var(--muted); margin-top: 2px; line-height: 1.45; }

.toast {
  position: fixed; bottom: 14px; left: 50%; transform: translateX(-50%) translateY(18px);
  background: #241a3d; color: #fff; padding: 7px 15px; border-radius: 999px;
  font-size: 12px; font-weight: 700; opacity: 0; pointer-events: none; transition: 0.22s; z-index: 120;
  max-width: 90%; text-align: center;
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
        <h1>FlipPop <button class="pro-pill" onclick="openProModal()">PRO</button></h1>
        <p id="subTitle">Smart Floating Flashcards</p>
      </div>
    </div>
    <div class="top-controls">
      <button class="user-btn" onclick="openAccountModal()" title="Account & Sync">
        <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M5 20a7 7 0 0 1 14 0"/></svg>
        <span data-i18n="accountBtn">Account</span>
      </button>
      <div class="theme-switch" onclick="toggleTheme()" title="Light / Dark Theme">
        <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32l1.41-1.41"/></svg>
        <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        <div class="theme-knob"></div>
      </div>
      <div class="lang-pills">
        <button class="lang-pill active" id="lp-en" onclick="setLangQuick('en')">EN</button>
        <button class="lang-pill" id="lp-de" onclick="setLangQuick('de')">DE</button>
        <button class="lang-pill" id="lp-fa" onclick="setLangQuick('fa')">FA</button>
      </div>
    </div>
  </div>

  <!-- LANGUAGE & VOICE ACCENT MISMATCH WARNING + INSTANT FIX ACTIONS -->
  <div class="warn-banner" id="langWarnBanner">
    <div class="warn-left">
      <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="#d97706" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
      <span id="langWarnText"></span>
    </div>
    <div class="warn-actions">
      <button class="btn btn-primary btn-mini" id="btnAutoFixAccent" style="display:none;" onclick="autoFixDeckVoice()" data-i18n="autoFixBtn">Auto-Fix Accent</button>
      <button class="btn btn-soft btn-mini" onclick="applyLangsToActiveDecks()" data-i18n="fixDeckLangBtn">Sync Deck Voice</button>
      <button class="btn btn-pink btn-mini" onclick="swapDeckSides()" data-i18n="swapSidesBtn">Swap Word/Meaning</button>
    </div>
  </div>

  <div class="stats">
    <div class="stat-card"><div class="stat-num" id="stTotal">0</div><div class="stat-lbl" data-i18n="total">Total Cards</div></div>
    <div class="stat-card"><div class="stat-num" id="stDue">0</div><div class="stat-lbl" data-i18n="due">Due Now</div></div>
    <div class="stat-card"><div class="stat-num" id="stMastered">0</div><div class="stat-lbl" data-i18n="mastered">Mastered</div></div>
  </div>

  <div class="tabs">
    <button class="tab active" onclick="switchTab('add')" data-i18n="tabAdd">Add & Import</button>
    <button class="tab" onclick="switchTab('decks')" data-i18n="tabDecks">Levels & Files</button>
    <button class="tab" onclick="switchTab('list')" data-i18n="tabList">My Cards</button>
    <button class="tab" onclick="switchTab('settings')" data-i18n="tabSettings">Settings</button>
  </div>

  <!-- TAB 1: ADD & IMPORT -->
  <div id="tab-add" class="panel active">
    <div class="glass-box">
      <div class="row" style="margin-bottom:7px;align-items:flex-end;">
        <div style="flex:1">
          <label style="font-size:11px;font-weight:700;color:var(--muted)" data-i18n="wordLang">Word Language</label>
          <select id="frontLang" onchange="syncLangPair('front')"></select>
        </div>
        <button class="swap-btn" onclick="swapSelectedLangs()" title="Swap Word & Meaning Languages">
          <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="17 1 21 5 17 9"/><path d="M3 5h18"/><polyline points="7 23 3 19 7 15"/><path d="M21 19H3"/></svg>
        </button>
        <div style="flex:1">
          <label style="font-size:11px;font-weight:700;color:var(--muted)" data-i18n="meaningLang">Meaning Language</label>
          <select id="backLang" onchange="syncLangPair('back')"></select>
        </div>
      </div>

      <!-- Compact Optional 3rd Language (Disabled by default) -->
      <div class="third-lang-bar">
        <label style="display:flex;align-items:center;gap:6px;cursor:pointer;">
          <input type="checkbox" id="chkThirdLang" style="width:auto;" onchange="toggleThirdLang(this.checked)" />
          <span data-i18n="enableThirdLbl">Enable 3rd Language (Optional)</span>
        </label>
        <select id="extraLang" style="display:none;" onchange="updateDynamicExamples(); liveSyncSettings();"></select>
      </div>

      <div class="row">
        <div class="field" style="flex:1">
          <label>
            <span data-i18n="wordLbl">Word / Phrase</span>
            <button class="btn btn-pink btn-mini" onclick="previewVoice()">
              <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
              <span data-i18n="listen">Listen</span>
            </button>
          </label>
          <input id="inpFront" type="text" oninput="scheduleInputCheck()" />
        </div>
        <div class="field" style="width:140px;">
          <label><span data-i18n="deckLbl">Level / Deck</span></label>
          <input id="inpDeck" type="text" placeholder="A1, Manual" />
        </div>
      </div>

      <div class="field">
        <label>
          <span data-i18n="meaningLbl">Translation</span>
          <button class="btn btn-soft btn-mini" onclick="autoTranslate()">
            <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>
            <span data-i18n="translate">Auto Translate</span>
          </button>
        </label>
        <input id="inpBack" type="text" oninput="scheduleInputCheck()" />
        <div class="input-warn" id="inputMismatchBox">
          <span id="inputMismatchText"></span>
          <button class="btn btn-soft btn-mini" onclick="swapSelectedLangs()" data-i18n="swapLangQuick">Swap Languages</button>
        </div>
      </div>

      <div class="row">
        <div class="field" id="extraFieldWrap" style="flex:1;display:none;">
          <label><span data-i18n="extraLbl">3rd Language</span></label>
          <input id="inpExtra" type="text" />
        </div>
        <div class="field" style="flex:1">
          <label><span data-i18n="synLbl">Synonyms (Optional)</span></label>
          <input id="inpSyn" type="text" />
        </div>
        <div class="field" style="flex:1.2">
          <label><span data-i18n="exLbl">Example / Note (Optional)</span></label>
          <input id="inpExample" type="text" />
        </div>
      </div>

      <div class="row" style="margin-top:4px;">
        <button class="btn btn-primary" style="flex:1" onclick="saveManualWord()">
          <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
          <span data-i18n="saveCard">Save Card</span>
        </button>
        <button class="btn btn-mint" onclick="openImportModal('paste')">
          <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="12" y1="18" x2="12" y2="12"/><line x1="9" y1="15" x2="15" y2="15"/></svg>
          <span data-i18n="importOrPrompt">AI Prompt / .txt</span>
        </button>
      </div>
    </div>
  </div>

  <!-- TAB 2: DECKS / LEVELS -->
  <div id="tab-decks" class="panel">
    <div class="glass-box">
      <div class="deck-hint" data-i18n="decksHint">
        Each imported .txt file or subfolder becomes a separate Level/Deck. Toggle active levels and use arrows to set priority:
      </div>
      <div class="deck-list" id="deckList"></div>
      <div class="row">
        <button class="btn btn-mint" style="flex:1" onclick="openImportModal('file')">
          <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>
          <span data-i18n="addTxtFile">Import .txt File</span>
        </button>
        <button class="btn btn-primary" style="flex:1" onclick="openImportModal('paste')">
          <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>
          <span data-i18n="pasteCreateBtn">Create via AI Prompt</span>
        </button>
      </div>
    </div>
  </div>

  <!-- TAB 3: CARD LIST -->
  <div id="tab-list" class="panel">
    <div class="glass-box">
      <div class="row" style="margin-bottom:8px;">
        <input id="inpSearch" type="text" style="flex:1" placeholder="Search cards..." oninput="loadCards()" />
        <select id="filterDeck" style="width:165px;" onchange="loadCards()">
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
        <span data-i18n="cardOrderLbl">Card Display Order</span>
        <select id="cfgCardOrder" style="width:195px;" onchange="liveSyncSettings()">
          <option value="bidirectional" data-i18n="ordBidir">Two-way (Word ↔ Meaning)</option>
          <option value="front_first" data-i18n="ordFront">Word First → Meaning</option>
          <option value="back_first" data-i18n="ordBack">Meaning First → Word</option>
        </select>
      </div>
      <div class="setting-row">
        <span data-i18n="voicePersonaLbl">Voice & Accent Style</span>
        <div class="row" style="gap:6px;">
          <select id="cfgPersona" style="width:155px;" onchange="liveSyncSettings()">
            <option value="female" data-i18n="vpFemale">Woman</option>
            <option value="male" data-i18n="vpMale">Man</option>
            <option value="child" data-i18n="vpChild">Child</option>
            <option value="old_woman" data-i18n="vpOldW">Senior Woman</option>
            <option value="old_man" data-i18n="vpOldM">Senior Man</option>
          </select>
          <button class="btn btn-pink btn-mini" onclick="testPersonaVoice()" title="Test voice">
            <svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
          </button>
        </div>
      </div>
      <div class="setting-row">
        <span data-i18n="intervalLbl">Auto Popup Interval (min) / Read (sec)</span>
        <div class="row" style="gap:6px;">
          <input id="cfgInterval" type="number" min="1" max="240" style="width:72px;text-align:center;" onchange="liveSyncSettings()" title="Interval (min)" />
          <input id="cfgReadSec" type="number" min="1" max="30" style="width:66px;text-align:center;" onchange="liveSyncSettings()" title="Read delay (sec)" />
        </div>
      </div>
      <div class="setting-row">
        <div>
          <div data-i18n="autoHideLbl">Auto-hide card after rating</div>
          <div class="setting-sub" data-i18n="autoHideSub">Turn OFF to show Prev/Next buttons on the open card</div>
        </div>
        <label class="switch"><input id="cfgAutoHide" type="checkbox" onchange="liveSyncSettings()" /><span class="slider"></span></label>
      </div>
      <div class="setting-row">
        <span data-i18n="autostartLbl">Start with Windows</span>
        <label class="switch"><input id="cfgAutostart" type="checkbox" onchange="liveSyncSettings()" /><span class="slider"></span></label>
      </div>
      <div class="setting-row">
        <div>
          <div data-i18n="folderLbl">Auto-Sync Folder (.txt & Subfolders)</div>
          <div class="setting-sub" data-i18n="folderSub">Put separate level files (e.g. A1.txt, A2.txt) here</div>
        </div>
        <button class="btn btn-soft btn-mini" onclick="pickFolder()" id="cfgFolderBtn">Browse...</button>
      </div>
      <div class="row" style="margin-top:9px;">
        <button class="btn btn-primary" style="flex:1" onclick="saveSettings()" data-i18n="saveSettings">Save Settings</button>
        <button class="btn btn-danger" onclick="quitApp()" data-i18n="quit">Quit</button>
      </div>
    </div>
  </div>

  <div class="footer-dock">
    <button class="btn btn-launch" onclick="testPopup()">
      <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 3 19 12 5 21 5 3"/></svg>
      <span data-i18n="testNow">Show Card Now</span>
    </button>
    <button class="btn btn-amber" onclick="hideToBg()">
      <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
      <span data-i18n="runBg">Hide to Background</span>
    </button>
  </div>

  <div class="credit">
    Built by <a onclick="openGithub()">Parisa Tabar</a> • FlipPop v1.3.2
  </div>
</div>

<input type="file" id="txtFileInput" accept=".txt,.csv,text/plain" style="display:none;" onchange="handleTxtSelected(event)" />

<!-- STANDARD IMPORT & AI PROMPT MODAL -->
<div class="modal-bg" id="importModal">
  <div class="modal-card">
    <div class="modal-head">
      <h3 data-i18n="impTitle">Add Cards via AI Prompt or .txt</h3>
      <button class="btn btn-danger btn-mini" onclick="closeModal('importModal')">✕</button>
    </div>

    <div class="modal-tabs">
      <button class="modal-tab active" id="mt-paste" onclick="switchImportTab('paste')" data-i18n="mtPaste">AI Prompt & Paste</button>
      <button class="modal-tab" id="mt-file" onclick="switchImportTab('file')" data-i18n="mtFile">Import .txt File</button>
    </div>

    <div class="guide-steps" id="importGuideBox"></div>

    <div id="impTabPaste">
      <div class="row" style="margin-bottom:7px;">
        <div style="flex:1.2">
          <label style="font-size:11px;font-weight:700;color:var(--muted)" data-i18n="newFileName">Level / Deck Name</label>
          <input id="pasteDeckName" type="text" placeholder="e.g. German_A2_Lesson1" />
        </div>
        <div style="width:82px;">
          <label style="font-size:11px;font-weight:700;color:var(--muted)" data-i18n="wordCountLbl">Count</label>
          <input id="promptCount" type="number" min="5" max="200" value="25" />
        </div>
        <div style="flex:1">
          <label style="font-size:11px;font-weight:700;color:var(--muted)" data-i18n="topicLbl">Topic (Optional)</label>
          <input id="promptTopic" type="text" placeholder="e.g. Daily life" />
        </div>
      </div>

      <div class="row" style="margin-bottom:7px;">
        <button class="btn btn-soft btn-mini" style="flex:1" onclick="copyPrompt('basic')" data-i18n="copyBasic">Copy 2-Col Prompt</button>
        <button class="btn btn-soft btn-mini" style="flex:1" onclick="copyPrompt('pro')" data-i18n="copyPro">Copy Full Prompt (+Example)</button>
      </div>

      <div class="field">
        <label><span data-i18n="pasteAreaLbl">Paste AI output lines here (clean list without headers):</span></label>
        <textarea id="pasteContent"></textarea>
      </div>
      <div class="row">
        <button class="btn btn-launch" style="flex:1" onclick="savePastedDeck()" data-i18n="saveAsTxtBtn">Save as .txt & Add Level</button>
        <button class="btn btn-mint" onclick="triggerFileBrowse()" data-i18n="chooseTxtShort">Import .txt</button>
      </div>
    </div>

    <div id="impTabFile" style="display:none;">
      <div class="fmt-box">
        <div class="fmt-title"><span data-i18n="fmt1">1. Basic Bilingual (2 columns)</span><button class="btn btn-soft btn-mini" onclick="copyPrompt('basic')" data-i18n="copyP">Copy Prompt</button></div>
        <div class="fmt-code" id="exBasic"></div>
      </div>
      <div class="fmt-box">
        <div class="fmt-title"><span data-i18n="fmt2">2. Trilingual (3 columns)</span><button class="btn btn-soft btn-mini" onclick="copyPrompt('trilingual')" data-i18n="copyP">Copy Prompt</button></div>
        <div class="fmt-code" id="exTri"></div>
      </div>
      <div class="fmt-box">
        <div class="fmt-title"><span data-i18n="fmt3">3. Full (+ Synonyms & Example)</span><button class="btn btn-soft btn-mini" onclick="copyPrompt('pro')" data-i18n="copyP">Copy Prompt</button></div>
        <div class="fmt-code" id="exPro"></div>
      </div>
      <button class="btn btn-launch" style="width:100%;margin-top:6px;" onclick="triggerFileBrowse()" data-i18n="chooseTxt">Browse & Select .txt File</button>
    </div>
  </div>
</div>

<!-- FLIPPOP PRO MODAL -->
<div class="modal-bg" id="proModal">
  <div class="modal-card">
    <div class="modal-head">
      <h3>FlipPop Pro <span style="font-size:11px;color:var(--muted);font-weight:600;">(Coming Soon)</span></h3>
      <button class="btn btn-danger btn-mini" onclick="closeModal('proModal')">✕</button>
    </div>
    <div class="pro-feature">
      <div class="pro-ico-box"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a7 7 0 0 1 7 7c0 2.6-1.4 4.8-3.5 6l-.5 3H9l-.5-3A7 7 0 0 1 12 2z"/><line x1="9" y1="21" x2="15" y2="21"/></svg></div>
      <div><div class="pro-feature-title">Context-Aware AI Examples <span class="pro-pill">LOCKED</span></div><div class="pro-feature-desc">Auto-generates real sentences tailored to your CEFR level (A1–C1) and domain.</div></div>
    </div>
    <div class="pro-feature">
      <div class="pro-ico-box"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg></div>
      <div><div class="pro-feature-title">Smart Clipboard & Screen Capture <span class="pro-pill">LOCKED</span></div><div class="pro-feature-desc">Copy any word from PDF or browser to auto-translate, voice, and add to your deck.</div></div>
    </div>
    <div class="pro-feature">
      <div class="pro-ico-box"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/></svg></div>
      <div><div class="pro-feature-title">Voice Shadowing & Accent Coach <span class="pro-pill">LOCKED</span></div><div class="pro-feature-desc">Record your pronunciation on any card and get instant fluency feedback.</div></div>
    </div>
    <div class="pro-feature">
      <div class="pro-ico-box"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="3"/></svg></div>
      <div><div class="pro-feature-title">Focus-Aware Smart Scheduler <span class="pro-pill">LOCKED</span></div><div class="pro-feature-desc">Detects fullscreen meetings, movies, or games and postpones popups automatically.</div></div>
    </div>
    <div class="pro-feature">
      <div class="pro-ico-box"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/></svg></div>
      <div><div class="pro-feature-title">Cloud Sync & Mobile Companion <span class="pro-pill">LOCKED</span></div><div class="pro-feature-desc">Sync your FSRS-5 memory progress seamlessly between Windows and mobile.</div></div>
    </div>
    <button class="btn btn-primary" style="width:100%;margin-top:6px;background:linear-gradient(135deg,#f59e0b,#ec4899);" onclick="openProUrl()" data-i18n="unlockProBtn">Unlock FlipPop Pro (GitHub)</button>
  </div>
</div>

<!-- ACCOUNT MODAL -->
<div class="modal-bg" id="accountModal">
  <div class="modal-card" style="max-width:410px;text-align:center;">
    <div class="modal-head">
      <h3 data-i18n="accountTitle">FlipPop Account</h3>
      <button class="btn btn-danger btn-mini" onclick="closeModal('accountModal')">✕</button>
    </div>
    <p style="font-size:12.2px;color:var(--muted);line-height:1.65;margin-bottom:13px;" data-i18n="accountDesc">
      Cloud login & web portal are coming soon. Visit the official GitHub repository for releases and Pro early access.
    </p>
    <button class="btn btn-primary" style="width:100%;" onclick="openGithub()" data-i18n="visitGithub">Open GitHub Repository</button>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
const LANGUAGES = __LANGUAGES_JSON__;
const GITHUB_URL = "__GITHUB_URL__";
const PRO_URL = "__PRO_URL__";

const SAMPLE_DATA = {
  "en":    { word: "apartment",          syn: "flat, residence",       ex: "My new apartment is bright and quiet.",        rule: "English word or phrase" },
  "de":    { word: "die Wohnung (-en)",  syn: "das Apartment",         ex: "Meine neue Wohnung ist hell und ruhig.",       rule: "German word with article & plural (e.g. die Wohnung (-en))" },
  "fa":    { word: "آپارتمان",           syn: "واحد مسکونی، خانه",     ex: "آپارتمان جدید من روشن و ساکت است.",            rule: "Persian word or phrase" },
  "fr":    { word: "l'appartement (m)",  syn: "le logement",           ex: "Mon nouvel appartement est lumineux.",         rule: "French word with gender article" },
  "es":    { word: "el apartamento",     syn: "el piso",               ex: "Mi nuevo apartamento es luminoso.",            rule: "Spanish word with article" },
  "it":    { word: "l'appartamento",     syn: "l'alloggio",            ex: "Il mio nuovo appartamento è luminoso.",        rule: "Italian word with article" },
  "tr":    { word: "daire",              syn: "apartman dairesi",      ex: "Yeni dairem çok aydınlık ve sessiz.",          rule: "Turkish word or phrase" },
  "ar":    { word: "شقة",                syn: "مسكن",                  ex: "شقتي الجديدة مشرقة وهادئة.",                   rule: "Arabic word or phrase" },
  "ru":    { word: "квартира",           syn: "жильё",                 ex: "Моя новая квартира светлая и тихая.",          rule: "Russian word or phrase" },
  "zh-CN": { word: "公寓 (gōngyù)",      syn: "住宅",                  ex: "我的新公寓明亮又安静。",                        rule: "Chinese word with Pinyin in parentheses" },
  "ja":    { word: "アパート (apāto)",   syn: "マンション",            ex: "新しいアパートは明るくて静かです。",            rule: "Japanese word with Romaji in parentheses" },
  "ko":    { word: "아파트 (apateu)",    syn: "주거지",                ex: "새 아파트는 밝고 조용해요.",                    rule: "Korean word with Romanization in parentheses" },
  "pt":    { word: "o apartamento",      syn: "o imóvel",              ex: "Meu novo apartamento é claro e silencioso.",   rule: "Portuguese word with article" },
  "nl":    { word: "het appartement",    syn: "de woning",             ex: "Mijn nieuwe appartement is licht en rustig.",  rule: "Dutch word with article (de/het)" },
  "sv":    { word: "en lägenhet",        syn: "bostad",                ex: "Min nya lägenhet är ljus och tyst.",           rule: "Swedish word with article (en/ett)" },
  "pl":    { word: "mieszkanie",         syn: "apartament",            ex: "Moje nowe mieszkanie jest jasne i ciche.",     rule: "Polish word or phrase" },
  "hi":    { word: "अपार्टमेंट",         syn: "फ्लैट",                 ex: "मेरा नया अपार्टमेंट उज्ज्वल और शांत है।",      rule: "Hindi word or phrase" },
  "ur":    { word: "اپارٹمنٹ",           syn: "فلیٹ",                  ex: "میرا نیا اپارٹمنٹ روشن اور پرسکون ہے۔",       rule: "Urdu word or phrase" },
  "el":    { word: "το διαμέρισμα",      syn: "κατοικία",              ex: "Το νέο μου διαμέρισμα είναι φωτεινό.",         rule: "Greek word with article" },
  "he":    { word: "דירה",               syn: "מגורים",                ex: "הדירה החדשה שלי מוארת ושקטה.",                 rule: "Hebrew word or phrase" }
};

const I18N = {
  en: {
    subTitle: "Smart Floating Flashcards", accountBtn: "Account", accountTitle: "FlipPop Account",
    accountDesc: "Cloud login & web portal are coming soon. Visit the official GitHub repository for releases and Pro early access.",
    visitGithub: "Open GitHub Repository", unlockProBtn: "Unlock FlipPop Pro (GitHub)",
    total: "Total Cards", due: "Due Now", mastered: "Mastered",
    tabAdd: "Add & Import", tabDecks: "Levels & Files", tabList: "My Cards", tabSettings: "Settings",
    wordLang: "Word Language", meaningLang: "Meaning Language", enableThirdLbl: "Enable 3rd Language (Optional)",
    wordLbl: "Word / Phrase", deckLbl: "Level / Deck", listen: "Listen",
    meaningLbl: "Translation", translate: "Auto Translate",
    extraLbl: "3rd Language", synLbl: "Synonyms (Optional)", exLbl: "Example / Note (Optional)",
    saveCard: "Save Card", importOrPrompt: "AI Prompt / .txt",
    decksHint: "Each imported .txt file becomes a separate Level. Toggle active levels and set priority order:",
    addTxtFile: "Import .txt File", pasteCreateBtn: "Create via AI Prompt",
    mtPaste: "AI Prompt & Paste", mtFile: "Import .txt File",
    newFileName: "Level / Deck Name", wordCountLbl: "Count", topicLbl: "Topic (Optional)",
    copyBasic: "Copy 2-Col Prompt", copyPro: "Copy Full Prompt (+Example)",
    pasteAreaLbl: "Paste AI output lines here (clean list without headers):",
    saveAsTxtBtn: "Save as .txt & Add Level", chooseTxtShort: "Import .txt",
    noDecks: "No levels yet. Import a .txt file or generate a list with AI.",
    allLevels: "All Levels", appLang: "Interface Language",
    cardOrderLbl: "Card Display Order", ordBidir: "Two-way (Word ↔ Meaning)", ordFront: "Word First → Meaning", ordBack: "Meaning First → Word",
    voicePersonaLbl: "Voice & Accent Style", vpFemale: "Woman", vpMale: "Man", vpChild: "Child", vpOldW: "Senior Woman", vpOldM: "Senior Man",
    intervalLbl: "Auto Popup (min) / Read Delay (sec)",
    autoHideLbl: "Auto-hide card after rating", autoHideSub: "Turn OFF to show Prev/Next buttons on the open card",
    autostartLbl: "Start with Windows", folderLbl: "Auto-Sync Folder (.txt & Subfolders)", folderSub: "Put separate level files (e.g. A1.txt, A2.txt) here",
    saveSettings: "Save Settings", quit: "Quit", testNow: "Show Card Now", runBg: "Hide to Background",
    impTitle: "Add Cards via AI Prompt or .txt",
    fmt1: "1. Basic Bilingual (2 columns)", fmt2: "2. Trilingual (3 columns)", fmt3: "3. Full (+ Synonyms & Example)",
    copyP: "Copy Prompt", chooseTxt: "Browse & Select .txt File", searchPh: "Search cards...",
    savedMsg: "Card saved.", settingsSaved: "Settings saved & applied live.", copiedP: "AI Prompt copied to clipboard.",
    importedMsg: (n) => `Imported ${n} cards.`, createdFileMsg: (f, n) => `Created ${f} (${n} cards).`,
    emptyPaste: "Please enter a deck name and at least one line.", deckMeta: (t, d) => `${t} cards • ${d} due`,
    offlineTr: "Offline — type translation manually.", noCards: "No due cards in active levels right now.",
    langMismatchContent: (decks) => `Wrong voice accent detected in: ${decks.join(", ")} (card text doesn't match stored language).`,
    langMismatchMeta: (decks) => `Selected languages differ from active deck(s): ${decks.join(", ")}`,
    inputMismatchMsg: "Typed text doesn't match selected Word/Meaning language.",
    voiceBlockedMsg: (lang) => `Voice blocked: text script doesn't match "${lang}" accent. Swap or fix language first.`,
    swapLangQuick: "Swap Languages",
    autoFixBtn: "Auto-Fix Accent", fixDeckLangBtn: "Sync Deck Voice", swapSidesBtn: "Swap Word/Meaning",
    autoFixedMsg: (n) => n > 0 ? `Auto-fixed voice language on ${n} cards.` : "No inverted cards found — use Sync Deck Voice.",
    syncedMsg: (n) => `Updated voice language on ${n} cards.`,
    swappedMsg: (n) => `Swapped word & meaning on ${n} cards.`,
    guideHtml: `<b>How to add cards in 3 quick steps:</b><ol>
      <li>Set count & topic, then click <b>Copy Prompt</b> and send it to ChatGPT, Gemini, or Claude.</li>
      <li>Paste the generated lines into the box below — <b>OR</b> download the <code>.txt</code> file if your AI creates one.</li>
      <li>Click <b>Save as .txt & Add Level</b> (or <b>Import .txt</b>) to start learning immediately.</li>
    </ol>`
  },
  de: {
    subTitle: "Smarte schwebende Lernkarten", accountBtn: "Konto", accountTitle: "FlipPop Konto",
    accountDesc: "Cloud-Login & Web-Portal kommen bald. Besuche das offizielle GitHub-Repository für Updates und Pro-Zugang.",
    visitGithub: "GitHub-Repository öffnen", unlockProBtn: "FlipPop Pro freischalten (GitHub)",
    total: "Karten gesamt", due: "Heute fällig", mastered: "Gemeistert",
    tabAdd: "Hinzufügen", tabDecks: "Level & Dateien", tabList: "Meine Karten", tabSettings: "Einstellungen",
    wordLang: "Wortsprache", meaningLang: "Bedeutungssprache", enableThirdLbl: "3. Sprache aktivieren (Optional)",
    wordLbl: "Wort / Ausdruck", deckLbl: "Level / Stapel", listen: "Anhören",
    meaningLbl: "Übersetzung", translate: "Auto-Übersetzen",
    extraLbl: "3. Sprache", synLbl: "Synonyme (Optional)", exLbl: "Beispiel / Notiz (Optional)",
    saveCard: "Karte speichern", importOrPrompt: "AI-Prompt / .txt",
    decksHint: "Jede importierte .txt-Datei bildet ein eigenes Level. Aktiviere Level und ordne die Priorität:",
    addTxtFile: ".txt-Datei laden", pasteCreateBtn: "Mit AI-Prompt erstellen",
    mtPaste: "AI-Prompt & Einfügen", mtFile: ".txt-Datei laden",
    newFileName: "Level- / Dateiname", wordCountLbl: "Anzahl", topicLbl: "Thema (Optional)",
    copyBasic: "2-Spalten-Prompt", copyPro: "Voll-Prompt (+Beispiel)",
    pasteAreaLbl: "AI-Ausgabezeilen hier einfügen (ohne Kopfzeilen):",
    saveAsTxtBtn: "Als .txt speichern & Level erstellen", chooseTxtShort: ".txt laden",
    noDecks: "Noch keine Level vorhanden. Importiere eine .txt-Datei oder erstelle eine Liste mit AI.",
    allLevels: "Alle Level", appLang: "App-Sprache",
    cardOrderLbl: "Karten-Reihenfolge", ordBidir: "Beidseitig (Wort ↔ Bedeutung)", ordFront: "Zuerst Wort → Bedeutung", ordBack: "Zuerst Bedeutung → Wort",
    voicePersonaLbl: "Stimme & Stil", vpFemale: "Frau", vpMale: "Mann", vpChild: "Kind", vpOldW: "Ältere Frau", vpOldM: "Älterer Mann",
    intervalLbl: "Popup-Intervall (Min.) / Lesen (Sek.)",
    autoHideLbl: "Karte nach Bewertung ausblenden", autoHideSub: "Aus = Zurück/Weiter-Buttons auf der Karte anzeigen",
    autostartLbl: "Mit Windows starten", folderLbl: "Auto-Sync-Ordner (.txt & Unterordner)", folderSub: "Lege getrennte Level-Dateien hier ab",
    saveSettings: "Speichern", quit: "Beenden", testNow: "Karte jetzt zeigen", runBg: "Im Hintergrund ausführen",
    impTitle: "Karten per AI-Prompt oder .txt",
    fmt1: "1. Basis Zweisprachig (2 Spalten)", fmt2: "2. Dreisprachig (3 Spalten)", fmt3: "3. Voll (+ Synonyme & Beispiel)",
    copyP: "Prompt kopieren", chooseTxt: ".txt-Datei auswählen", searchPh: "Karten durchsuchen...",
    savedMsg: "Karte gespeichert.", settingsSaved: "Gespeichert & live angewendet.", copiedP: "AI-Prompt kopiert.",
    importedMsg: (n) => `${n} Karten importiert.`, createdFileMsg: (f, n) => `${f} erstellt (${n} Karten).`,
    emptyPaste: "Bitte Namen und mindestens eine Zeile eingeben.", deckMeta: (t, d) => `${t} Karten • ${d} fällig`,
    offlineTr: "Offline — bitte manuell eingeben.", noCards: "Keine fälligen Karten in aktiven Leveln.",
    langMismatchContent: (decks) => `Falscher Sprachakzent erkannt in: ${decks.join(", ")} (Text passt nicht zur gespeicherten Sprache).`,
    langMismatchMeta: (decks) => `Gewählte Sprache weicht von aktiven Stapeln ab: ${decks.join(", ")}`,
    inputMismatchMsg: "Der eingegebene Text passt nicht zur gewählten Sprache.",
    voiceBlockedMsg: (lang) => `Vorlesen gestoppt: Text passt nicht zur Sprache "${lang}". Bitte Sprache korrigieren.`,
    swapLangQuick: "Sprachen tauschen",
    autoFixBtn: "Akzent automatisch korrigieren", fixDeckLangBtn: "Stimme synchronisieren", swapSidesBtn: "Wort/Bedeutung tauschen",
    autoFixedMsg: (n) => n > 0 ? `Sprachakzent bei ${n} Karten automatisch korrigiert.` : "Keine vertauschten Karten gefunden — nutze Stimme synchronisieren.",
    syncedMsg: (n) => `Sprache für ${n} Karten aktualisiert.`,
    swappedMsg: (n) => `Wort & Bedeutung bei ${n} Karten getauscht.`,
    guideHtml: `<b>So fügst du Karten in 3 Schritten hinzu:</b><ol>
      <li>Anzahl & Thema wählen, <b>Prompt kopieren</b> und an ChatGPT, Gemini oder Claude senden.</li>
      <li>Ausgabe direkt unten einfügen — <b>ODER</b> die erzeugte <code>.txt</code>-Datei herunterladen.</li>
      <li>Auf <b>Als .txt speichern</b> (oder <b>.txt laden</b>) klicken und sofort lernen.</li>
    </ol>`
  },
  fa: {
    subTitle: "فلش‌کارت هوشمند شناور", accountBtn: "حساب کاربری", accountTitle: "حساب کاربری FlipPop",
    accountDesc: "ورود ابری و وب‌سایت به‌زودی راه‌اندازی می‌شود. برای آپدیت‌ها و دسترسی زودهنگام نسخه پرو، گیت‌هاب پروژه را ببینید.",
    visitGithub: "باز کردن گیت‌هاب پروژه", unlockProBtn: "ارتقا به نسخه پرو (گیت‌هاب)",
    total: "کل کلمات", due: "آماده مرور", mastered: "مسلط‌شده",
    tabAdd: "افزودن / ایمپورت", tabDecks: "سطوح و فایل‌ها", tabList: "لیست کلمات", tabSettings: "تنظیمات",
    wordLang: "زبان کلمه اصلی", meaningLang: "زبان معنی (هدف)", enableThirdLbl: "فعال‌سازی زبان سوم (اختیاری)",
    wordLbl: "کلمه یا عبارت", deckLbl: "سطح / دسته", listen: "تلفظ",
    meaningLbl: "معنی اصلی", translate: "ترجمه هوشمند",
    extraLbl: "زبان سوم", synLbl: "مترادف (اختیاری)", exLbl: "مثال / توضیح (اختیاری)",
    saveCard: "ذخیره کلمه", importOrPrompt: "پرامپت AI / فایل .txt",
    decksHint: "هر فایل .txt یک سطح مجزا می‌سازد. سطوح دلخواه را فعال کنید و ترتیب اولویت مرور را بچینید:",
    addTxtFile: "ایمپورت فایل .txt", pasteCreateBtn: "ساخت با پرامپت AI",
    mtPaste: "پرامپت AI و پیست متن", mtFile: "ایمپورت فایل .txt",
    newFileName: "نام سطح / فایل جدید", wordCountLbl: "تعداد کلمه", topicLbl: "موضوع (اختیاری)",
    copyBasic: "کپی پرامپت ۲ ستونه", copyPro: "کپی پرامپت کامل (+مثال)",
    pasteAreaLbl: "متن خروجی AI را مستقیم اینجا پیست کنید (بدون خط تنظیمات زبان):",
    saveAsTxtBtn: "ذخیره فایل .txt و افزودن سطح", chooseTxtShort: "ایمپورت .txt",
    noDecks: "هنوز سطحی وجود ندارد. یک فایل .txt اضافه کنید یا با پرامپت AI بسازید.",
    allLevels: "همه سطوح", appLang: "زبان برنامه",
    cardOrderLbl: "ترتیب نمایش روی کارت", ordBidir: "دوطرفه (کلمه ↔ معنی)", ordFront: "اول کلمه ← بعد معنی", ordBack: "اول معنی ← بعد کلمه",
    voicePersonaLbl: "تیپ صدا و لهجه", vpFemale: "زن", vpMale: "مرد", vpChild: "کودک", vpOldW: "پیرزن", vpOldM: "پیرمرد",
    intervalLbl: "فاصله پاپ‌آپ (دقیقه) / مکث خواندن (ثانیه)",
    autoHideLbl: "بسته شدن خودکار پس از ارزیابی", autoHideSub: "با خاموش کردن، دکمه‌های قبلی و بعدی روی کارت باز نمایش داده می‌شوند",
    autostartLbl: "اجرای خودکار با ویندوز", folderLbl: "پوشه همگام‌سازی فایل‌ها (.txt و زیرپوشه‌ها)", folderSub: "فایل‌های سطوح مختلف (مثل A1.txt) را اینجا قرار دهید",
    saveSettings: "ذخیره تنظیمات", quit: "خروج کامل", testNow: "نمایش کارت الان", runBg: "رفتن به پس‌زمینه",
    impTitle: "افزودن کارت با پرامپت AI یا فایل .txt",
    fmt1: "۱. دوزبانه ساده (۲ ستونی)", fmt2: "۲. سه‌زبانه (۳ ستونی)", fmt3: "۳. کامل (+ مترادف و مثال)",
    copyP: "کپی پرامپت", chooseTxt: "انتخاب فایل .txt از سیستم", searchPh: "جست‌وجو در کلمات...",
    savedMsg: "کلمه جدید ذخیره شد.", settingsSaved: "تنظیمات ذخیره و روی کارت اعمال شد.", copiedP: "پرامپت هوشمند کپی شد.",
    importedMsg: (n) => `${n} کلمه اضافه/به‌روز شد.`, createdFileMsg: (f, n) => `فایل ${f} ساخته شد (${n} کلمه).`,
    emptyPaste: "لطفاً نام سطح و حداقل یک خط کلمه وارد کنید.", deckMeta: (t, d) => `${t} کلمه • ${d} آماده مرور`,
    offlineTr: "آفلاین هستید — معنی را دستی وارد کنید.", noCards: "در سطوح فعال الان کارتی برای مرور نیست.",
    langMismatchContent: (decks) => `تضاد لهجه و متن در بسته(های) ${decks.join("، ")} شناسایی شد (زبان ثبت‌شده با متن کارت همخوانی ندارد).`,
    langMismatchMeta: (decks) => `زبان انتخابی بالا با زبان بسته‌های فعال متفاوت است: ${decks.join("، ")}`,
    inputMismatchMsg: "متن تایپ‌شده با زبان انتخابی (کلمه/معنی) همخوانی ندارد!",
    voiceBlockedMsg: (lang) => `هشدار لهجه: متن با زبان «${lang}» همخوانی ندارد. ابتدا زبان را اصلاح یا جابه‌جا کنید.`,
    swapLangQuick: "جابه‌جایی زبان‌ها",
    autoFixBtn: "اصلاح خودکار لهجه", fixDeckLangBtn: "همگام‌سازی زبان ویس", swapSidesBtn: "جابه‌جایی کلمه و معنی",
    autoFixedMsg: (n) => n > 0 ? `لهجه و زبان ${n} کارت به صورت خودکار اصلاح شد.` : "تضاد معکوس پیدا نشد — از دکمه همگام‌سازی زبان ویس استفاده کنید.",
    syncedMsg: (n) => `زبان و ویس ${n} کارت به‌روزرسانی شد.`,
    swappedMsg: (n) => `جای کلمه و معنی در ${n} کارت اصلاح شد.`,
    guideHtml: `<b>راهنمای ۳ مرحله‌ای افزودن کارت:</b><ol>
      <li>تعداد کلمات و موضوع دلخواه را وارد کنید، دکمه <b>کپی پرامپت</b> را بزنید و در ChatGPT، Gemini یا Claude بفرستید.</li>
      <li>خروجی را مستقیم در باکس پایین پیست کنید — <b>یا</b> اگر هوش مصنوعی فایل <code>.txt</code> داد، آن را دانلود کنید.</li>
      <li>دکمه <b>ذخیره فایل .txt و افزودن سطح</b> (یا <b>ایمپورت .txt</b>) را بزنید تا مرور شروع شود.</li>
    </ol>`
  }
};

let currentLang = "en";
let currentTheme = "light";
let activeAudio = null;
let inputCheckTimer = null;

function stopActiveAudio() {
  if (activeAudio) {
    try { activeAudio.pause(); activeAudio.currentTime = 0; } catch (e) {}
    activeAudio = null;
  }
}

function populateLanguageSelects() {
  const ids = ["frontLang", "backLang", "extraLang"];
  const entries = Object.entries(LANGUAGES);
  ids.forEach(id => {
    const sel = document.getElementById(id);
    sel.innerHTML = "";
    entries.forEach(([code, info]) => {
      const opt = document.createElement("option");
      opt.value = code;
      opt.textContent = `${info.native} (${info.name})`;
      sel.appendChild(opt);
    });
  });
  document.getElementById("frontLang").value = "en";
  document.getElementById("backLang").value = "fa";
  document.getElementById("extraLang").value = "de";
}

function toast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 3000);
}

function applyTheme(t) {
  currentTheme = t === "dark" ? "dark" : "light";
  document.documentElement.setAttribute("data-theme", currentTheme);
}

async function toggleTheme() {
  applyTheme(currentTheme === "dark" ? "light" : "dark");
  if (window.pywebview && window.pywebview.api) {
    await window.pywebview.api.set_theme(currentTheme);
  }
}

function toggleThirdLang(enabled) {
  document.getElementById("chkThirdLang").checked = !!enabled;
  document.getElementById("extraLang").style.display = enabled ? "inline-block" : "none";
  document.getElementById("extraFieldWrap").style.display = enabled ? "block" : "none";
  liveSyncSettings();
}

function getSelectedLangTriple() {
  return {
    fl: document.getElementById("frontLang").value || "en",
    bl: document.getElementById("backLang").value || "fa",
    tl: document.getElementById("extraLang").value || "de"
  };
}

function updateDynamicExamples() {
  const { fl, bl, tl } = getSelectedLangTriple();
  const S = SAMPLE_DATA[fl] || SAMPLE_DATA["en"];
  const D = SAMPLE_DATA[bl] || SAMPLE_DATA["fa"];
  const T = SAMPLE_DATA[tl] || SAMPLE_DATA["de"];

  document.getElementById("inpFront").placeholder = S.word;
  document.getElementById("inpBack").placeholder = D.word;
  document.getElementById("inpExtra").placeholder = T.word;
  document.getElementById("inpSyn").placeholder = S.syn;
  document.getElementById("inpExample").placeholder = S.ex;

  document.getElementById("exBasic").textContent = `${S.word};${D.word}`;
  document.getElementById("exTri").textContent = `${S.word};${D.word};${T.word}`;
  document.getElementById("exPro").textContent = `${S.word};${D.word};${T.word};${S.syn};${S.ex}`;
  document.getElementById("pasteContent").placeholder = `${S.word};${D.word}`;
}

function renderMismatchBanner(res) {
  const banner = document.getElementById("langWarnBanner");
  const autoBtn = document.getElementById("btnAutoFixAccent");
  if (!res || !res.has_mismatch) {
    banner.classList.remove("show");
    return;
  }
  const hasContent = res.content_decks && res.content_decks.length > 0;
  autoBtn.style.display = hasContent ? "inline-flex" : "none";
  document.getElementById("langWarnText").textContent = hasContent
    ? I18N[currentLang].langMismatchContent(res.content_decks)
    : I18N[currentLang].langMismatchMeta(res.meta_decks || res.all_decks || []);
  banner.classList.add("show");
}

async function checkLangMismatchUI() {
  if (!window.pywebview || !window.pywebview.api) return;
  const { fl, bl } = getSelectedLangTriple();
  const res = await window.pywebview.api.check_language_mismatch(fl, bl);
  renderMismatchBanner(res);
}

function scheduleInputCheck() {
  clearTimeout(inputCheckTimer);
  inputCheckTimer = setTimeout(runInputMismatchCheck, 180);
}

async function runInputMismatchCheck() {
  if (!window.pywebview || !window.pywebview.api) return;
  const fInp = document.getElementById("inpFront");
  const bInp = document.getElementById("inpBack");
  const { fl, bl } = getSelectedLangTriple();
  const res = await window.pywebview.api.check_input_mismatch(fInp.value, bInp.value, fl, bl);
  const badF = !!(res && res.front_mismatch);
  const badB = !!(res && res.back_mismatch);
  fInp.classList.toggle("mismatch-ring", badF);
  bInp.classList.toggle("mismatch-ring", badB);
  const box = document.getElementById("inputMismatchBox");
  if (badF || badB) {
    document.getElementById("inputMismatchText").textContent = I18N[currentLang].inputMismatchMsg;
    box.classList.add("show");
  } else {
    box.classList.remove("show");
  }
}

async function swapSelectedLangs() {
  const fEl = document.getElementById("frontLang");
  const bEl = document.getElementById("backLang");
  const tmp = fEl.value;
  fEl.value = bEl.value;
  bEl.value = tmp;
  updateDynamicExamples();
  await liveSyncSettings();
  await checkLangMismatchUI();
  await runInputMismatchCheck();
}

async function autoFixDeckVoice() {
  const res = await window.pywebview.api.auto_fix_voice_languages("");
  toast(I18N[currentLang].autoFixedMsg(res.fixed || 0));
  if (res && res.mismatch) renderMismatchBanner(res.mismatch);
  await refreshAll();
  loadDecks();
}

async function applyLangsToActiveDecks() {
  const { fl, bl } = getSelectedLangTriple();
  const res = await window.pywebview.api.sync_active_decks_languages(fl, bl, "");
  toast(I18N[currentLang].syncedMsg(res.updated || 0));
  if (res && res.mismatch) renderMismatchBanner(res.mismatch);
  loadDecks();
}

async function swapDeckSides() {
  const res = await window.pywebview.api.swap_active_decks_sides("");
  toast(I18N[currentLang].swappedMsg(res.swapped || 0));
  await refreshAll();
  loadDecks();
}

async function syncLangPair(changed) {
  const fEl = document.getElementById("frontLang");
  const bEl = document.getElementById("backLang");
  if (fEl.value === bEl.value) {
    const alt = Object.keys(LANGUAGES).find(l => l !== fEl.value) || "en";
    if (changed === "front") bEl.value = alt; else fEl.value = alt;
  }
  updateDynamicExamples();
  await liveSyncSettings();
  await checkLangMismatchUI();
  await runInputMismatchCheck();
}

function buildDynamicPrompt(kind) {
  const { fl, bl, tl } = getSelectedLangTriple();
  const S = SAMPLE_DATA[fl] || SAMPLE_DATA["en"];
  const D = SAMPLE_DATA[bl] || SAMPLE_DATA["fa"];
  const T = SAMPLE_DATA[tl] || SAMPLE_DATA["de"];
  const sName = LANGUAGES[fl].name, dName = LANGUAGES[bl].name, tName = LANGUAGES[tl].name;
  const count = Math.max(5, Math.min(200, parseInt(document.getElementById("promptCount").value || "25", 10)));
  const topic = (document.getElementById("promptTopic").value || "").trim();
  const topicLine = topic ? `Topic / Level: ${topic}.` : "Topic / Level: Practical everyday vocabulary (or convert my list below if I paste one).";

  let formatSpec = "";
  let exampleLine = "";
  if (kind === "basic") {
    formatSpec = `Column 1: ${sName} (${S.rule})\nColumn 2: Accurate, natural ${dName} translation\nPattern: ${sName};${dName}`;
    exampleLine = `${S.word};${D.word}`;
  } else if (kind === "trilingual") {
    formatSpec = `Column 1: ${sName} (${S.rule})\nColumn 2: Natural ${dName} translation\nColumn 3: Natural ${tName} translation\nPattern: ${sName};${dName};${tName}`;
    exampleLine = `${S.word};${D.word};${T.word}`;
  } else {
    const thirdCol = document.getElementById("chkThirdLang").checked ? `${tName} translation` : `leave empty`;
    formatSpec = `Column 1: ${sName} (${S.rule})\nColumn 2: Natural ${dName} translation\nColumn 3: ${thirdCol}\nColumn 4: 1-2 ${sName} synonyms\nColumn 5: Short natural example sentence in ${sName} (no semicolons inside sentences)\nPattern: ${sName};${dName};${document.getElementById("chkThirdLang").checked ? tName : ""};Synonyms;Example`;
    exampleLine = `${S.word};${D.word};${document.getElementById("chkThirdLang").checked ? T.word : ""};${S.syn};${S.ex}`;
  }

  return `Generate ${count} useful vocabulary entries for flashcard study.
${topicLine}

FORMAT RULES:
- Separate columns strictly with a single semicolon (;) and no extra spaces around (;).
- Do NOT include numbering, bullet points, column headers, or any #lang metadata line.
- Put ONLY the clean lines inside a single plain code block so I can copy and paste it directly.
- If your interface supports creating downloadable files, also attach the exact same content as a UTF-8 .txt file so I can import it directly.

COLUMNS:
${formatSpec}

EXAMPLE LINE:
${exampleLine}

Optional custom words to convert instead (leave blank to auto-generate):`;
}

function applyUiLang(lang) {
  currentLang = ["en", "de", "fa"].includes(lang) ? lang : "en";
  document.body.classList.toggle("rtl", currentLang === "fa");
  const dict = I18N[currentLang];
  document.getElementById("subTitle").textContent = dict.subTitle;
  document.getElementById("inpSearch").placeholder = dict.searchPh;
  document.getElementById("importGuideBox").innerHTML = dict.guideHtml;
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const k = el.getAttribute("data-i18n");
    if (dict[k] && typeof dict[k] === "string") el.textContent = dict[k];
  });
  document.getElementById("cfgLang").value = currentLang;
  ["en", "de", "fa"].forEach(l => document.getElementById("lp-" + l).classList.toggle("active", l === currentLang));
  updateDynamicExamples();
  checkLangMismatchUI();
  runInputMismatchCheck();
  if (document.getElementById("tab-decks").classList.contains("active")) loadDecks();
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
  if (name === "list") populateDeckFilter().then(loadCards);
}

function openImportModal(tab) {
  updateDynamicExamples();
  switchImportTab(tab || "paste");
  document.getElementById("importModal").classList.add("open");
}
function switchImportTab(tab) {
  document.getElementById("mt-paste").classList.toggle("active", tab === "paste");
  document.getElementById("mt-file").classList.toggle("active", tab === "file");
  document.getElementById("impTabPaste").style.display = tab === "paste" ? "block" : "none";
  document.getElementById("impTabFile").style.display = tab === "file" ? "block" : "none";
}
function openProModal() { document.getElementById("proModal").classList.add("open"); }
function openAccountModal() { document.getElementById("accountModal").classList.add("open"); }
function closeModal(id) { document.getElementById(id).classList.remove("open"); }

async function savePastedDeck() {
  const name = document.getElementById("pasteDeckName").value.trim();
  const content = document.getElementById("pasteContent").value.trim();
  if (!name || !content) { toast(I18N[currentLang].emptyPaste); return; }
  const { fl, bl } = getSelectedLangTriple();
  const res = await window.pywebview.api.create_deck_from_text(name, content, fl, bl);
  document.getElementById("pasteDeckName").value = "";
  document.getElementById("pasteContent").value = "";
  closeModal("importModal");
  toast(I18N[currentLang].createdFileMsg(res.file, res.count));
  refreshAll();
  loadDecks();
}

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
    const { fl, bl } = getSelectedLangTriple();
    const count = await window.pywebview.api.import_text_content(file.name, text, fl, bl);
    closeModal("importModal");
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
  applyTheme(cfg.theme || "light");
  if (cfg.default_front_lang && LANGUAGES[cfg.default_front_lang]) document.getElementById("frontLang").value = cfg.default_front_lang;
  if (cfg.default_back_lang && LANGUAGES[cfg.default_back_lang]) document.getElementById("backLang").value = cfg.default_back_lang;
  if (cfg.default_extra_lang && LANGUAGES[cfg.default_extra_lang]) document.getElementById("extraLang").value = cfg.default_extra_lang;

  const thirdOn = cfg.third_lang_enabled === "1";
  document.getElementById("chkThirdLang").checked = thirdOn;
  document.getElementById("extraLang").style.display = thirdOn ? "inline-block" : "none";
  document.getElementById("extraFieldWrap").style.display = thirdOn ? "block" : "none";

  applyUiLang(cfg.ui_lang || "en");
  document.getElementById("cfgInterval").value = cfg.interval_min || "8";
  document.getElementById("cfgReadSec").value = cfg.read_sec || "3";
  document.getElementById("cfgCardOrder").value = cfg.card_order || "bidirectional";
  document.getElementById("cfgPersona").value = cfg.voice_persona || "female";
  document.getElementById("cfgAutoHide").checked = (cfg.auto_hide ?? "1") === "1";
  document.getElementById("cfgAutostart").checked = !!cfg.autostart;
  const folderName = (cfg.watch_folder || "").split("\\").pop() || "Browse...";
  document.getElementById("cfgFolderBtn").textContent = folderName;
  checkLangMismatchUI();
}

function collectSettingsPayload() {
  return {
    ui_lang: document.getElementById("cfgLang").value,
    theme: currentTheme,
    interval_min: document.getElementById("cfgInterval").value || "8",
    read_sec: document.getElementById("cfgReadSec").value || "3",
    card_order: document.getElementById("cfgCardOrder").value || "bidirectional",
    voice_persona: document.getElementById("cfgPersona").value || "female",
    auto_hide: document.getElementById("cfgAutoHide").checked ? "1" : "0",
    autostart: document.getElementById("cfgAutostart").checked,
    third_lang_enabled: document.getElementById("chkThirdLang").checked ? "1" : "0",
    default_front_lang: document.getElementById("frontLang").value,
    default_back_lang: document.getElementById("backLang").value,
    default_extra_lang: document.getElementById("extraLang").value,
  };
}

async function liveSyncSettings() {
  if (!window.pywebview || !window.pywebview.api) return;
  const res = await window.pywebview.api.save_settings(collectSettingsPayload());
  if (res && res.mismatch) renderMismatchBanner(res.mismatch);
}

async function saveSettings() {
  const res = await window.pywebview.api.save_settings(collectSettingsPayload());
  if (res && res.mismatch) renderMismatchBanner(res.mismatch);
  toast(I18N[currentLang].settingsSaved);
  refreshAll();
}

async function testPersonaVoice() {
  const { fl } = getSelectedLangTriple();
  const sample = (SAMPLE_DATA[fl] || SAMPLE_DATA["en"]).ex;
  await playSpeech(sample, fl, true);
}

async function loadDecks() {
  const decks = await window.pywebview.api.list_decks();
  const box = document.getElementById("deckList");
  box.innerHTML = "";
  if (!decks.length) {
    const p = document.createElement("div");
    p.style.cssText = "text-align:center;color:var(--muted);padding:22px 10px;font-size:12.5px;font-weight:600;";
    p.textContent = I18N[currentLang].noDecks;
    box.appendChild(p);
    return;
  }
  decks.forEach((d, idx) => {
    const item = document.createElement("div");
    item.className = "deck-item" + (d.enabled ? "" : " disabled");
    const left = document.createElement("div"); left.className = "row"; left.style.cssText = "flex:1;min-width:0;";
    const num = document.createElement("div"); num.className = "deck-order"; num.textContent = idx + 1;
    const info = document.createElement("div"); info.style.cssText = "min-width:0;";
    const nm = document.createElement("div"); nm.className = "deck-name";
    nm.textContent = d.name;
    const chip = document.createElement("span"); chip.className = "lang-chip";
    chip.textContent = `${d.front_lang || "en"} → ${d.back_lang || "fa"}`;
    nm.appendChild(chip);
    const mt = document.createElement("div"); mt.className = "deck-meta"; mt.textContent = I18N[currentLang].deckMeta(d.total, d.due);
    info.appendChild(nm); info.appendChild(mt); left.appendChild(num); left.appendChild(info);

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

async function playSpeech(text, lang, force = false) {
  stopActiveAudio();
  const res = await window.pywebview.api.speak(text, lang, !!force);
  if (res && res.mismatch) {
    const langObj = LANGUAGES[res.lang] || { native: res.lang };
    toast(I18N[currentLang].voiceBlockedMsg(langObj.native || res.lang));
    checkLangMismatchUI();
    return;
  }
  if (res && res.mode === "audio" && res.data_url) {
    activeAudio = new Audio(res.data_url);
    activeAudio.play();
  }
}
async function previewVoice() {
  const word = document.getElementById("inpFront").value.trim();
  if (word) await playSpeech(word, document.getElementById("frontLang").value, false);
}
async function autoTranslate() {
  const word = document.getElementById("inpFront").value.trim();
  if (!word) return;
  const { fl, bl, tl } = getSelectedLangTriple();
  const res = await window.pywebview.api.translate_multi(word, fl, bl, tl);
  if (res && res.primary) {
    document.getElementById("inpBack").value = res.primary;
    if (res.secondary) document.getElementById("inpExtra").value = res.secondary;
    runInputMismatchCheck();
  } else { toast(I18N[currentLang].offlineTr); }
}

async function saveManualWord() {
  const f = document.getElementById("inpFront").value.trim();
  const b = document.getElementById("inpBack").value.trim();
  const e = document.getElementById("chkThirdLang").checked ? document.getElementById("inpExtra").value.trim() : "";
  const s = document.getElementById("inpSyn").value.trim();
  const ex = document.getElementById("inpExample").value.trim();
  const deck = document.getElementById("inpDeck").value.trim() || "Manual";
  const ok = await window.pywebview.api.add_card(f, b, e, document.getElementById("frontLang").value, document.getElementById("backLang").value, s, ex, deck);
  if (ok) {
    ["inpFront", "inpBack", "inpExtra", "inpSyn", "inpExample"].forEach(id => document.getElementById(id).value = "");
    document.getElementById("inputMismatchBox").classList.remove("show");
    document.getElementById("inpFront").classList.remove("mismatch-ring");
    document.getElementById("inpBack").classList.remove("mismatch-ring");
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
    if (c.extra) { const w = document.createElement("div"); w.className = "word-extra"; w.textContent = c.extra; info.appendChild(w); }
    if (c.synonyms) { const w = document.createElement("div"); w.className = "word-extra"; w.textContent = "≈ " + c.synonyms; info.appendChild(w); }
    if (c.example) { const w = document.createElement("div"); w.className = "word-extra"; w.textContent = "“" + c.example + "”"; info.appendChild(w); }
    const tg = document.createElement("span"); tg.className = "word-tag"; tg.textContent = `${c.tag || "General"} (${c.front_lang || "en"}→${c.back_lang || "fa"})`; info.appendChild(tg);

    const acts = document.createElement("div"); acts.className = "row";
    const bSpk = document.createElement("button"); bSpk.className = "btn btn-pink btn-mini";
    bSpk.innerHTML = `<svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>`;
    bSpk.addEventListener("click", () => playSpeech(c.front, c.front_lang || "en", false));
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
function openGithub() { window.pywebview.api.open_url(GITHUB_URL); }
function openProUrl() { window.pywebview.api.open_url(PRO_URL); }

populateLanguageSelects();
window.addEventListener("pywebviewready", refreshAll);
if (window.pywebview) refreshAll();
</script>
</body>
</html>
"""

POPUP_HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8" />
<style>
__FONT_FACE__
:root {
  --win-bg: #faf8ff;
  --face-bg:
    radial-gradient(circle at 12% 14%, rgba(255, 208, 234, 0.72) 0%, transparent 55%),
    radial-gradient(circle at 88% 82%, rgba(196, 240, 228, 0.72) 0%, transparent 55%),
    radial-gradient(circle at 86% 14%, rgba(212, 198, 255, 0.78) 0%, transparent 52%),
    #faf8ff;
  --face-border: rgba(186, 164, 232, 0.42);
  --pill-bg: rgba(255, 255, 255, 0.86);
  --pill-txt: #5e3ea3;
  --word-txt: #261b40;
  --word-rtl: #7b2d5b;
  --sub-txt: #7e3d6b;
  --hint-txt: #755b99;
  --ex-bg: rgba(255, 255, 255, 0.70);
  --ex-txt: #4a3c6b;
  --warn-bg: rgba(245, 158, 11, 0.16);
  --warn-border: rgba(245, 158, 11, 0.48);
  --confirm-bg: rgba(250, 248, 255, 0.97);
}
[data-theme="dark"] {
  --win-bg: #141026;
  --face-bg:
    radial-gradient(circle at 14% 16%, rgba(168, 85, 247, 0.30) 0%, transparent 55%),
    radial-gradient(circle at 86% 84%, rgba(45, 212, 191, 0.22) 0%, transparent 55%),
    radial-gradient(circle at 84% 14%, rgba(236, 72, 153, 0.25) 0%, transparent 54%),
    #141026;
  --face-border: rgba(196, 181, 253, 0.26);
  --pill-bg: rgba(34, 28, 62, 0.88);
  --pill-txt: #d8c8ff;
  --word-txt: #f8f6ff;
  --word-rtl: #f9a8d4;
  --sub-txt: #fbcfe8;
  --hint-txt: #c4b5fd;
  --ex-bg: rgba(30, 24, 56, 0.78);
  --ex-txt: #e9d5ff;
  --warn-bg: rgba(245, 158, 11, 0.20);
  --warn-border: rgba(251, 191, 36, 0.48);
  --confirm-bg: rgba(20, 16, 38, 0.97);
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; user-select: none; font-synthesis: weight; }
html, body {
  width: 100%; height: 100%;
  background: var(--win-bg);
  overflow: hidden;
  font-family: 'YekanBakhFA', -apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', 'Yekan Bakh', sans-serif;
}
body.rtl { font-family: 'YekanBakhFull', 'YekanBakhFA', 'Yekan Bakh', Tahoma, sans-serif; }
button { font-family: inherit; }
.ico { width: 13px; height: 13px; display: block; }

.stage {
  width: 100%; height: 100%; padding: 0;
  display: flex; align-items: center; justify-content: center;
  background: var(--win-bg);
}

.scene { width: 100%; height: 100%; perspective: 1200px; position: relative; }
.card-3d {
  position: relative; width: 100%; height: 100%;
  transform-style: preserve-3d;
  transition: transform 0.52s cubic-bezier(0.22, 1, 0.36, 1);
}
.card-3d.flipped { transform: rotateY(180deg); }

.face {
  position: absolute; inset: 0;
  backface-visibility: hidden; -webkit-backface-visibility: hidden;
  border-radius: 14px;
  background: var(--face-bg);
  border: 1px solid var(--face-border);
  display: flex; flex-direction: column; overflow: hidden;
}
.face-back { transform: rotateY(180deg); }

.card-head {
  display: flex; align-items: center; justify-content: space-between;
  padding: 11px 13px 4px; gap: 6px;
  cursor: grab;
}
.card-head:active { cursor: grabbing; }
.head-left { display: flex; align-items: center; gap: 6px; min-width: 0; }
.drag-grip { color: var(--hint-txt); opacity: 0.65; flex-shrink: 0; display: flex; align-items: center; }

.pill-tag {
  background: var(--pill-bg);
  border: 1px solid var(--face-border);
  color: var(--pill-txt); font-size: 11px; font-weight: 800;
  padding: 3.5px 9px; border-radius: 999px; max-width: 155px;
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}
.icon-row { display: flex; gap: 5px; flex-shrink: 0; }
.icon-btn {
  border: 1px solid transparent; border-radius: 999px; width: 28px; height: 28px;
  background: var(--pill-bg); color: var(--pill-txt); font-size: 12px; font-weight: 800;
  cursor: pointer; transition: 0.16s; display: grid; place-items: center;
  box-shadow: 0 2px 8px rgba(80, 50, 130, 0.10);
}
.icon-btn:hover { transform: translateY(-1px); border-color: var(--face-border); }
.icon-btn:disabled { opacity: 0.35; cursor: not-allowed; transform: none; }
.icon-btn.nav-btn { background: rgba(14, 165, 233, 0.16); color: #0284c7; }
[data-theme="dark"] .icon-btn.nav-btn { color: #7dd3fc; }
.icon-btn.close-btn { background: rgba(225, 29, 72, 0.14); color: #be123c; }
[data-theme="dark"] .icon-btn.close-btn { color: #fda4af; }

/* Accent Mismatch Bar Inside Card */
.voice-warn {
  display: none; align-items: center; justify-content: space-between; gap: 6px;
  margin: 4px 13px 0; padding: 5px 9px; border-radius: 10px;
  background: var(--warn-bg); border: 1px solid var(--warn-border);
  font-size: 10.8px; font-weight: 700; color: var(--word-txt);
}
.voice-warn.show { display: flex; }
.voice-warn-btn {
  border: none; border-radius: 7px; padding: 3px 8px; flex-shrink: 0;
  background: #7c5ce6; color: #fff; font-size: 10.5px; font-weight: 800; cursor: pointer;
}
.voice-warn-btn:hover { filter: brightness(1.08); }

.card-center {
  flex: 1; display: flex; flex-direction: column;
  align-items: center; justify-content: center;
  padding: 6px 20px; text-align: center; cursor: pointer;
}
.word-main { font-size: 25px; font-weight: 800; color: var(--word-txt); line-height: 1.3; word-break: break-word; }
.word-main.rtl-word {
  font-family: 'YekanBakhFull', 'YekanBakhFA', 'Yekan Bakh', Tahoma, sans-serif;
  direction: rtl; font-size: 27px; font-weight: 800; color: var(--word-rtl);
}
.meta-row { display: flex; flex-wrap: wrap; gap: 5px; justify-content: center; margin-top: 7px; }
.meta-pill {
  font-size: 11.5px; font-weight: 700; color: var(--pill-txt);
  background: var(--pill-bg); border: 1px solid var(--face-border);
  padding: 2.5px 9px; border-radius: 999px;
}
.meta-example {
  margin-top: 7px; font-size: 11.8px; font-weight: 600; color: var(--ex-txt);
  background: var(--ex-bg); padding: 5px 10px; border-radius: 9px;
  max-width: 100%; line-height: 1.4;
}
.hint-tap { margin-bottom: 13px; font-size: 11.6px; font-weight: 700; color: var(--hint-txt); text-align: center; cursor: pointer; }

.back-footer { padding: 4px 13px 12px; text-align: center; }
.cute-msg { font-size: 12px; font-weight: 800; color: var(--sub-txt); margin-bottom: 7px; min-height: 17px; }
.rate-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; }
.rate-btn {
  border: none; border-radius: 12px; padding: 8px 4px;
  font-size: 12.2px; font-weight: 800; cursor: pointer; transition: 0.16s;
  box-shadow: 0 3px 9px rgba(80, 60, 120, 0.09);
}
.rate-btn:disabled { opacity: 0.42; cursor: not-allowed; transform: none !important; }
.rate-btn:not(:disabled):hover { transform: translateY(-1.5px); filter: brightness(0.98); }

.r-again { background: #ffe0ea; color: #9c2f53; }
.r-hard  { background: #fff0d4; color: #945d14; }
.r-good  { background: #e8e4ff; color: #4a3b96; }
.r-easy  { background: #daf7ec; color: #1d6e52; }

/* In-Card Close Confirmation Overlay */
.confirm-overlay {
  position: absolute; inset: 0; border-radius: 14px; z-index: 30;
  background: var(--confirm-bg);
  border: 1px solid var(--face-border);
  display: none; flex-direction: column; align-items: center; justify-content: center;
  padding: 20px; text-align: center;
}
.confirm-overlay.open { display: flex; }
.confirm-title { font-size: 14.5px; font-weight: 800; color: var(--word-txt); margin-bottom: 7px; }
.confirm-msg { font-size: 12.2px; font-weight: 600; color: var(--hint-txt); line-height: 1.55; margin-bottom: 15px; }
.confirm-btns { display: flex; gap: 8px; width: 100%; justify-content: center; }
.c-btn { border: none; border-radius: 11px; padding: 8.5px 14px; font-size: 12.2px; font-weight: 800; cursor: pointer; }
.c-exit { background: #e11d48; color: #fff; }
.c-cancel { background: var(--pill-bg); color: var(--word-txt); border: 1px solid var(--face-border); }
</style>
</head>
<body>
  <div class="stage" id="stage">
    <div class="scene">
      <div class="card-3d" id="card3d">

        <!-- FRONT FACE -->
        <div class="face face-front">
          <div class="card-head" onmousedown="beginHeaderDrag(event)">
            <div class="head-left">
              <span class="drag-grip" title="Drag card">
                <svg class="ico" viewBox="0 0 24 24" fill="currentColor"><circle cx="9" cy="6" r="1.6"/><circle cx="15" cy="6" r="1.6"/><circle cx="9" cy="12" r="1.6"/><circle cx="15" cy="12" r="1.6"/><circle cx="9" cy="18" r="1.6"/><circle cx="15" cy="18" r="1.6"/></svg>
              </span>
              <span class="pill-tag" id="tagFront">FlipPop</span>
            </div>
            <div class="icon-row">
              <button class="icon-btn nav-btn" id="btnPrevF" style="display:none;" onclick="goPrev(event)" title="Previous">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>
              </button>
              <button class="icon-btn nav-btn" id="btnNextF" style="display:none;" onclick="goNext(event)" title="Next">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>
              </button>
              <button class="icon-btn" onclick="speakWord(event)" title="Pronounce">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
              </button>
              <button class="icon-btn" onclick="openCfg(event)" title="Settings">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.01a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51h.01a1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.01a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
              </button>
              <button class="icon-btn close-btn" onclick="askCloseConfirm(event)" title="Close & Stop">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
              </button>
            </div>
          </div>
          <div class="voice-warn" id="voiceWarnF">
            <span id="voiceWarnTextF"></span>
            <button class="voice-warn-btn" id="voiceFixBtnF" onclick="fixCardAccent(event)">Fix Accent</button>
          </div>
          <div class="card-center" onmousedown="beginBodyDrag(event)" onclick="handleCenterClick(event)">
            <div class="word-main" id="frontWord"></div>
          </div>
          <div class="hint-tap" id="tapHint" onclick="handleCenterClick(event)">Tap card to reveal meaning</div>
        </div>

        <!-- BACK FACE -->
        <div class="face face-back">
          <div class="card-head" onmousedown="beginHeaderDrag(event)">
            <div class="head-left">
              <span class="drag-grip" title="Drag card">
                <svg class="ico" viewBox="0 0 24 24" fill="currentColor"><circle cx="9" cy="6" r="1.6"/><circle cx="15" cy="6" r="1.6"/><circle cx="9" cy="12" r="1.6"/><circle cx="15" cy="12" r="1.6"/><circle cx="9" cy="18" r="1.6"/><circle cx="15" cy="18" r="1.6"/></svg>
              </span>
              <span class="pill-tag" id="tagBack">Meaning</span>
            </div>
            <div class="icon-row">
              <button class="icon-btn nav-btn" id="btnPrevB" style="display:none;" onclick="goPrev(event)" title="Previous">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>
              </button>
              <button class="icon-btn nav-btn" id="btnNextB" style="display:none;" onclick="goNext(event)" title="Next">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>
              </button>
              <button class="icon-btn" onclick="flipCard(event)" title="Flip">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/></svg>
              </button>
              <button class="icon-btn" onclick="speakWord(event)" title="Pronounce">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
              </button>
              <button class="icon-btn" onclick="openCfg(event)" title="Settings">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.01a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51h.01a1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.01a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
              </button>
              <button class="icon-btn close-btn" onclick="askCloseConfirm(event)" title="Close & Stop">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
              </button>
            </div>
          </div>
          <div class="voice-warn" id="voiceWarnB">
            <span id="voiceWarnTextB"></span>
            <button class="voice-warn-btn" id="voiceFixBtnB" onclick="fixCardAccent(event)">Fix Accent</button>
          </div>
          <div class="card-center" onmousedown="beginBodyDrag(event)" onclick="handleCenterClick(event)">
            <div class="word-main" id="backWord"></div>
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

      <!-- Close & Stop Scheduler Confirmation -->
      <div class="confirm-overlay" id="confirmOverlay">
        <div class="confirm-title" id="confTitle">Stop FlipPop Scheduler?</div>
        <div class="confirm-msg" id="confMsg"></div>
        <div class="confirm-btns">
          <button class="c-btn c-exit" id="confYes" onclick="confirmStopAndExit()">Yes, Stop & Exit</button>
          <button class="c-btn c-cancel" id="confNo" onclick="cancelCloseConfirm()">Cancel</button>
        </div>
      </div>
    </div>
  </div>

<script>
const RTL_LANGS = new Set(["fa", "ar", "ur", "he"]);
const PROMPTS = {
  en: ["How well did you recall this?", "Easy or tricky this time?", "Did you remember it clearly?", "Rate your recall below:"],
  de: ["Wie gut konntest du dich erinnern?", "Leicht oder noch etwas knifflig?", "Hast du es sicher gewusst?", "Bewerte deine Erinnerung:"],
  fa: ["این یکی تو ذهنت مونده بود؟", "آسون بود یا هنوز تمرین می‌خواد؟", "به حافظه‌ات چه امتیازی می‌دی؟", "چقدر راحت یادت اومد؟"]
};
const BYE = {
  en: { 1: "No problem — coming back soon.", 2: "Got it — scheduled closer.", 3: "Saved for your next review.", 4: "Great — pushed further ahead." },
  de: { 1: "Kein Problem — kommt bald wieder.", 2: "Alles klar — wir üben es früher.", 3: "Super — für später geplant.", 4: "Stark — fest im Gedächtnis." },
  fa: { 1: "اشکال نداره، خیلی زود دوباره میاد.", 2: "ثبت شد، زودتر مرور می‌شه.", 3: "عالی، رفت برای مرور بعدی.", 4: "آفرین، کاملاً تثبیت شد." }
};
const BTNS = {
  en: ["Again", "Hard", "Good", "Easy"],
  de: ["Nochmal", "Schwer", "Gut", "Leicht"],
  fa: ["دوباره", "سخت", "خوب", "آسون"]
};
const TEXTS = {
  en: {
    wordTag: "Word", meaningTag: "Meaning",
    tapToMeaning: "Tap card to reveal meaning",
    tapToWord: "Tap card to reveal word",
    wait: (s) => `Take a moment to read... (${s}s)`,
    allDone: "All due cards done.",
    voiceWarn: "Voice language doesn't match card text.",
    fixAccent: "Fix Accent",
    confTitle: "Stop FlipPop Scheduler?",
    confMsg: "Closing this card will stop the background scheduler and exit FlipPop completely. Continue?",
    confYes: "Yes, Stop & Exit", confNo: "Cancel"
  },
  de: {
    wordTag: "Wort", meaningTag: "Bedeutung",
    tapToMeaning: "Tippen, um die Bedeutung zu sehen",
    tapToWord: "Tippen, um das Wort zu sehen",
    wait: (s) => `Kurz lesen... (${s} Sek.)`,
    allDone: "Alle fälligen Karten erledigt.",
    voiceWarn: "Sprachakzent passt nicht zum Kartentext.",
    fixAccent: "Korrigieren",
    confTitle: "FlipPop-Planer stoppen?",
    confMsg: "Beim Schließen wird der Hintergrund-Planer gestoppt und FlipPop komplett beendet. Fortfahren?",
    confYes: "Ja, beenden", confNo: "Abbrechen"
  },
  fa: {
    wordTag: "کلمه", meaningTag: "معنی",
    tapToMeaning: "برای دیدن معنی روی کارت بزن",
    tapToWord: "برای دیدن کلمه روی کارت بزن",
    wait: (s) => `یه لحظه بخونش... (${s} ثانیه)`,
    allDone: "همه کارت‌های الان تموم شدن.",
    voiceWarn: "زبان ویس با متن کارت همخوانی ندارد.",
    fixAccent: "اصلاح لهجه",
    confTitle: "توقف زمان‌بند FlipPop؟",
    confMsg: "با بستن این کارت، زمان‌بند پس‌زمینه غیرفعال شده و برنامه کامل از تسک سیستم خارج می‌شود. ادامه می‌دهید؟",
    confYes: "بله، غیرفعال و خروج", confNo: "انصراف"
  }
};

let currentCard = null;
let uiLang = "en";
let readSec = 3;
let autoHide = true;
let thirdLangEnabled = false;
let showBackFirst = false;
let voiceMismatch = false;
let canPrev = false;
let timerHandle = null;
let countdownLeft = 0;
let isFlipped = false;
let hasRevealedOnce = false;
let isRated = false;
let promptIdx = 0;
let activeAudio = null;

// Drag state (allows dragging from header immediately OR from card body by moving >5px)
let bodyDragPending = false;
let bodyDragStart = { x: 0, y: 0 };
let suppressNextFlip = false;

function stopActiveAudio() {
  if (activeAudio) {
    try { activeAudio.pause(); activeAudio.currentTime = 0; } catch (e) {}
    activeAudio = null;
  }
}

function beginHeaderDrag(ev) {
  if (ev.button !== 0 || ev.target.closest("button")) return;
  ev.preventDefault();
  if (window.pywebview && window.pywebview.api) {
    window.pywebview.api.start_popup_drag();
  }
}

function beginBodyDrag(ev) {
  if (ev.button !== 0 || ev.target.closest("button")) return;
  bodyDragPending = true;
  suppressNextFlip = false;
  bodyDragStart = { x: ev.screenX, y: ev.screenY };
}

window.addEventListener("mousemove", (ev) => {
  if (!bodyDragPending) return;
  const dx = Math.abs(ev.screenX - bodyDragStart.x);
  const dy = Math.abs(ev.screenY - bodyDragStart.y);
  if (dx > 5 || dy > 5) {
    bodyDragPending = false;
    suppressNextFlip = true;
    if (window.pywebview && window.pywebview.api) {
      window.pywebview.api.start_popup_drag();
    }
  }
});

window.addEventListener("mouseup", () => {
  bodyDragPending = false;
});

function handleCenterClick(ev) {
  if (suppressNextFlip) {
    suppressNextFlip = false;
    return;
  }
  flipCard(ev);
}

function renderCardSides() {
  if (!currentCard) return;
  const rev = !!showBackFirst;
  const fText = rev ? currentCard.back : currentCard.front;
  const bText = rev ? currentCard.front : currentCard.back;
  const fLang = rev ? (currentCard.back_lang || "fa") : (currentCard.front_lang || "en");
  const bLang = rev ? (currentCard.front_lang || "en") : (currentCard.back_lang || "fa");

  const t = TEXTS[uiLang];
  const deckTag = currentCard.tag || "FlipPop";
  document.getElementById("tagFront").textContent = `${deckTag} · ${rev ? t.meaningTag : t.wordTag}`;
  document.getElementById("tagBack").textContent = rev ? t.wordTag : t.meaningTag;
  document.getElementById("tapHint").textContent = rev ? t.tapToWord : t.tapToMeaning;

  const fw = document.getElementById("frontWord");
  fw.innerHTML = "";
  const fb = document.createElement("b"); fb.textContent = fText; fw.appendChild(fb);
  fw.className = "word-main" + (RTL_LANGS.has(fLang) ? " rtl-word" : "");

  const bw = document.getElementById("backWord");
  bw.innerHTML = "";
  const bb = document.createElement("b"); bb.textContent = bText; bw.appendChild(bb);
  bw.className = "word-main" + (RTL_LANGS.has(bLang) ? " rtl-word" : "");
}

function updateVoiceWarnUI(show) {
  const t = TEXTS[uiLang];
  ["F", "B"].forEach(s => {
    const bar = document.getElementById("voiceWarn" + s);
    document.getElementById("voiceWarnText" + s).textContent = t.voiceWarn;
    document.getElementById("voiceFixBtn" + s).textContent = t.fixAccent;
    bar.style.direction = uiLang === "fa" ? "rtl" : "ltr";
    bar.classList.toggle("show", !!show);
  });
}

function refreshControlsVisual() {
  document.body.classList.toggle("rtl", uiLang === "fa");
  const showNav = !autoHide ? "grid" : "none";
  ["btnPrevF", "btnNextF", "btnPrevB", "btnNextB"].forEach(id => {
    document.getElementById(id).style.display = showNav;
  });
  ["btnPrevF", "btnPrevB"].forEach(id => { document.getElementById(id).disabled = !canPrev; });

  const t = TEXTS[uiLang];
  document.getElementById("confTitle").textContent = t.confTitle;
  document.getElementById("confMsg").textContent = t.confMsg;
  document.getElementById("confYes").textContent = t.confYes;
  document.getElementById("confNo").textContent = t.confNo;
  document.getElementById("confirmOverlay").style.direction = uiLang === "fa" ? "rtl" : "ltr";

  const labels = BTNS[uiLang];
  const grid = document.getElementById("rateGrid");
  grid.style.direction = uiLang === "fa" ? "rtl" : "ltr";
  for (let i = 1; i <= 4; i++) document.getElementById("btn" + i).textContent = labels[i - 1];

  renderCardSides();
  updateVoiceWarnUI(voiceMismatch);

  if (hasRevealedOnce && !isRated) {
    if (countdownLeft > 0) {
      document.getElementById("cuteMsg").textContent = t.wait(countdownLeft);
    } else {
      const list = PROMPTS[uiLang];
      document.getElementById("cuteMsg").textContent = list[promptIdx % list.length];
    }
  }
}

window.applyLiveSettings = function(cfg) {
  if (!cfg) return;
  if (cfg.ui_lang && ["en", "de", "fa"].includes(cfg.ui_lang)) uiLang = cfg.ui_lang;
  if (cfg.theme) document.documentElement.setAttribute("data-theme", cfg.theme === "dark" ? "dark" : "light");
  if (cfg.read_sec) readSec = Math.max(1, parseInt(cfg.read_sec, 10));
  if (typeof cfg.auto_hide === "boolean") autoHide = cfg.auto_hide;
  if (typeof cfg.third_lang_enabled === "boolean") thirdLangEnabled = cfg.third_lang_enabled;
  if (typeof cfg.can_prev === "boolean") canPrev = cfg.can_prev;
  if (cfg.card_order === "front_first") showBackFirst = false;
  else if (cfg.card_order === "back_first") showBackFirst = true;
  refreshControlsVisual();
};

window.loadCard = function(payload) {
  clearInterval(timerHandle);
  stopActiveAudio();
  currentCard = payload.card;
  uiLang = ["en", "de", "fa"].includes(payload.ui_lang) ? payload.ui_lang : "en";
  document.documentElement.setAttribute("data-theme", payload.theme === "dark" ? "dark" : "light");
  readSec = Math.max(1, parseInt(payload.read_sec || 3, 10));
  autoHide = payload.auto_hide !== false;
  thirdLangEnabled = !!payload.third_lang_enabled;
  showBackFirst = !!payload.show_back_first;
  voiceMismatch = !!payload.voice_mismatch;
  canPrev = !!payload.can_prev;
  isFlipped = false;
  hasRevealedOnce = false;
  isRated = false;
  countdownLeft = 0;
  promptIdx = Math.floor(Math.random() * 4);

  document.getElementById("confirmOverlay").classList.remove("open");
  document.getElementById("card3d").classList.remove("flipped");

  refreshControlsVisual();

  const metaRow = document.getElementById("metaRow");
  metaRow.innerHTML = "";
  if (thirdLangEnabled && currentCard.extra) {
    const s = document.createElement("span"); s.className = "meta-pill"; s.textContent = currentCard.extra;
    metaRow.appendChild(s);
  }
  if (currentCard.synonyms) {
    const s = document.createElement("span"); s.className = "meta-pill"; s.textContent = "≈ " + currentCard.synonyms;
    metaRow.appendChild(s);
  }

  const exBox = document.getElementById("exampleBox");
  if (currentCard.example) {
    exBox.textContent = "“" + currentCard.example + "”";
    exBox.style.display = "block";
  } else {
    exBox.style.display = "none";
  }

  for (let i = 1; i <= 4; i++) document.getElementById("btn" + i).disabled = true;
  document.getElementById("cuteMsg").textContent = "";
};

function flipCard(ev) {
  if (ev) ev.stopPropagation();
  if (!currentCard || isRated) return;
  isFlipped = !isFlipped;
  document.getElementById("card3d").classList.toggle("flipped", isFlipped);

  if (isFlipped && !hasRevealedOnce) {
    hasRevealedOnce = true;
    countdownLeft = readSec;
    const msg = document.getElementById("cuteMsg");
    const updateMsg = () => {
      if (countdownLeft > 0) {
        msg.textContent = TEXTS[uiLang].wait(countdownLeft);
        countdownLeft--;
      } else {
        clearInterval(timerHandle);
        const list = PROMPTS[uiLang];
        msg.textContent = list[promptIdx % list.length];
        for (let i = 1; i <= 4; i++) document.getElementById("btn" + i).disabled = false;
      }
    };
    updateMsg();
    timerHandle = setInterval(updateMsg, 1000);
  }
}

async function speakWord(ev) {
  if (ev) ev.stopPropagation();
  if (!currentCard) return;
  stopActiveAudio();
  const res = await window.pywebview.api.speak(currentCard.front, currentCard.front_lang || "en", false);
  if (res && res.mismatch) {
    voiceMismatch = true;
    updateVoiceWarnUI(true);
    return;
  }
  if (res && res.mode === "audio" && res.data_url) {
    activeAudio = new Audio(res.data_url);
    activeAudio.play();
  }
}

async function fixCardAccent(ev) {
  if (ev) ev.stopPropagation();
  if (!currentCard) return;
  const res = await window.pywebview.api.auto_fix_voice_languages(currentCard.tag || "");
  if (res && res.fixed > 0) {
    voiceMismatch = false;
    updateVoiceWarnUI(false);
    setTimeout(() => speakWord(), 220);
  } else {
    window.pywebview.api.open_dashboard();
  }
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

function askCloseConfirm(ev) {
  if (ev) ev.stopPropagation();
  document.getElementById("confirmOverlay").classList.add("open");
}

function cancelCloseConfirm() {
  document.getElementById("confirmOverlay").classList.remove("open");
}

function confirmStopAndExit() {
  stopActiveAudio();
  window.pywebview.api.quit_app();
}

async function rate(score) {
  if (!currentCard || isRated) return;
  isRated = true;
  for (let i = 1; i <= 4; i++) document.getElementById("btn" + i).disabled = true;
  document.getElementById("cuteMsg").textContent = BYE[uiLang][score];
  const res = await window.pywebview.api.submit_review(currentCard.id, score);

  if (res && !res.auto_hide && res.next_payload && res.next_payload.card) {
    setTimeout(() => window.loadCard(res.next_payload), 460);
  } else {
    if (res && !res.auto_hide) {
      setTimeout(() => { document.getElementById("cuteMsg").textContent = TEXTS[uiLang].allDone; }, 280);
    }
    setTimeout(() => window.pywebview.api.finish_popup(), 520);
  }
}
</script>
</body>
</html>
"""