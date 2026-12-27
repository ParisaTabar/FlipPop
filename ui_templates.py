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
  --glass-strong: rgba(255, 255, 255, 0.97);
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
  --glass-strong: rgba(28, 23, 52, 0.97);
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
  padding: 11px 14px 10px;
  overflow-x: hidden;
  font-size: 13px;
  transition: background 0.3s ease, color 0.25s ease;
}
body.rtl { direction: rtl; font-family: var(--font-fa); font-size: 13.5px; }
input, select, option, button, textarea { font-family: inherit; }
input, select, textarea { user-select: text; }

.ico { width: 14px; height: 14px; flex-shrink: 0; display: inline-block; vertical-align: middle; }
.ico-sm { width: 12px; height: 12px; flex-shrink: 0; display: inline-block; vertical-align: middle; }

/* Clickable UX Info Badge (!) */
.info-btn {
  display: inline-grid; place-items: center;
  width: 16px; height: 16px; border-radius: 50%;
  border: 1px solid var(--border);
  background: var(--lav-soft); color: var(--lav-txt);
  font-size: 10.5px; font-weight: 800; line-height: 1;
  cursor: pointer; flex-shrink: 0; vertical-align: middle;
  margin-inline-start: 4px; transition: 0.16s;
}
.info-btn:hover { background: var(--lav); color: #fff; border-color: var(--lav); transform: scale(1.08); }

.app-shell { width: 100%; max-width: 920px; margin: 0 auto; display: flex; flex-direction: column; min-height: calc(100vh - 21px); }

.topbar { display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px; gap: 8px; }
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

.stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; margin-bottom: 8px; }
.stat-card {
  background: var(--glass); backdrop-filter: blur(14px);
  border: 1px solid var(--border-strong);
  box-shadow: var(--shadow);
  border-radius: 13px; padding: 6.5px 7px; text-align: center;
}
.stat-num { font-size: 18px; font-weight: 800; color: var(--lav-txt); line-height: 1.15; }
.stat-lbl {
  font-size: 10.8px; font-weight: 700; color: var(--muted); margin-top: 2px;
  display: inline-flex; align-items: center; justify-content: center; gap: 2px;
}

.tabs {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 4px; padding: 4px; border-radius: 13px;
  background: var(--glass-soft); border: 1px solid var(--border); margin-bottom: 8px;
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
  border-radius: 17px; padding: 11px 13px;
  box-shadow: var(--shadow);
  margin-bottom: 8px;
}
.row { display: flex; gap: 8px; align-items: center; }
.field { margin-bottom: 7px; }
.field label {
  display: flex; justify-content: space-between; align-items: center;
  font-size: 11.4px; font-weight: 700; color: var(--muted); margin-bottom: 3px;
}
input[type="text"], input[type="number"], select, textarea {
  width: 100%; padding: 6.5px 10px; border-radius: 10px;
  border: 1px solid var(--border); background: var(--input-bg);
  color: var(--text); font-size: 12.4px; outline: none; transition: 0.18s;
}
textarea { resize: vertical; min-height: 92px; line-height: 1.5; font-family: var(--font-code); font-size: 11.8px; }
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
  border: none; border-radius: 11px; padding: 7.5px 12px; font-size: 12.2px;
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
.btn-mini { padding: 3.5px 7.5px; font-size: 10.8px; border-radius: 8px; gap: 4px; }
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

/* INTERACTIVE 6-BOX LEITNER VISUAL SCHEMATIC */
.leitner-wrap {
  background: var(--glass-soft); border: 1px solid var(--border);
  border-radius: 14px; padding: 9px 10px; margin-bottom: 9px;
}
.leitner-head {
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap;
  gap: 6px; margin-bottom: 7px; font-size: 11.4px; font-weight: 800; color: var(--text-strong);
}
.leitner-title-group { display: inline-flex; align-items: center; gap: 4px; }
.leitner-metrics { display: flex; flex-wrap: wrap; gap: 5px; font-size: 10.4px; font-weight: 700; color: var(--muted); }
.metric-pill {
  background: var(--glass-strong); border: 1px solid var(--border);
  padding: 2px 8px; border-radius: 999px; color: var(--text);
}
.leitner-grid {
  display: grid; grid-template-columns: repeat(6, 1fr); gap: 6px; margin-bottom: 7px;
}
@media (max-width: 560px) { .leitner-grid { grid-template-columns: repeat(3, 1fr); } }
.lbox {
  position: relative; text-align: center; cursor: pointer;
  background: var(--glass-strong); border: 1.5px solid var(--border);
  border-radius: 11px; padding: 6px 4px 5px; transition: 0.16s;
}
.lbox:hover { transform: translateY(-1px); border-color: var(--lav); }
.lbox.active { border-color: var(--box-clr, var(--lav)); box-shadow: 0 0 0 2px color-mix(in srgb, var(--box-clr, var(--lav)) 28%, transparent); }
.lbox-top { display: flex; align-items: center; justify-content: space-between; padding: 0 3px; font-size: 9.6px; font-weight: 800; color: var(--muted); gap: 3px; }
.lbox-range { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.lbox-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--box-clr, var(--lav)); flex-shrink: 0; }
.lbox-cnt { font-size: 16px; font-weight: 800; color: var(--text-strong); line-height: 1.2; margin-top: 2px; }
.lbox-sub { font-size: 9.8px; font-weight: 700; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-top: 1px; }
.lbox-due {
  display: inline-block; margin-top: 3px; font-size: 9.3px; font-weight: 800;
  padding: 1px 6px; border-radius: 999px; background: var(--lav-soft); color: var(--lav-txt);
}
.lbox-bar { height: 3.5px; border-radius: 999px; background: var(--border); margin-top: 4px; overflow: hidden; }
.lbox-fill { height: 100%; background: var(--box-clr, var(--lav)); border-radius: 999px; transition: width 0.25s; }

.filter-row { display: flex; align-items: center; justify-content: space-between; gap: 6px; flex-wrap: wrap; }
.filter-chips { display: flex; flex-wrap: wrap; gap: 5px; align-items: center; flex: 1; }
.fchip {
  border: 1px solid var(--border); background: var(--glass-strong); color: var(--muted);
  padding: 3px 8.5px; border-radius: 999px; font-size: 10.6px; font-weight: 800; cursor: pointer; transition: 0.15s;
}
.fchip.active { background: var(--lav); color: #fff; border-color: var(--lav); }

.deck-list { max-height: 270px; overflow-y: auto; display: flex; flex-direction: column; gap: 7px; margin-bottom: 10px; }
.card-list { max-height: calc(100vh - 435px); min-height: 155px; overflow-y: auto; display: flex; flex-direction: column; gap: 7px; }
@media (min-width: 780px) { .card-list { display: grid; grid-template-columns: repeat(2, 1fr); } }

.deck-item {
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
  padding: 2px 6.5px; border-radius: 6px; background: var(--lav-soft); color: var(--lav-txt);
  margin-inline-start: 5px; direction: ltr;
  max-width: 148px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; flex-shrink: 0;
}
.word-back { font-size: 12.8px; font-weight: 700; color: var(--pink-txt); margin-top: 2px; }
.deck-hint { font-size: 11.5px; font-weight: 600; color: var(--muted); margin-bottom: 8px; line-height: 1.5; }

.word-item {
  display: flex; flex-direction: column; gap: 6px;
  padding: 9px 11px; border-radius: 13px; background: var(--glass-strong);
  border: 1px solid var(--border);
}
.word-item.suspended { opacity: 0.56; border-style: dashed; }
.word-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 8px; }
.word-line-voice { display: flex; align-items: center; gap: 5px; flex-wrap: nowrap; }
.word-line-voice span { min-width: 0; word-break: break-word; }
.mini-spk {
  border: none; background: var(--pink-soft); color: var(--pink-txt);
  width: 21px; height: 21px; border-radius: 999px; cursor: pointer;
  display: inline-grid; place-items: center; flex-shrink: 0;
}
.mini-spk:hover { filter: brightness(0.95); }

.word-mem-bar {
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap;
  gap: 6px; padding-top: 5px; border-top: 1px dashed var(--border); font-size: 10.4px;
}
.mem-badges { display: flex; align-items: center; gap: 4px; flex-wrap: wrap; }
.mbadge {
  font-size: 10px; font-weight: 800; padding: 1.5px 6px; border-radius: 6px;
  background: var(--glass-soft); border: 1px solid var(--border); color: var(--text);
}
.mbadge.box-pill { color: #fff; border: none; }
.mbadge.leech-pill { background: var(--danger-soft); color: var(--danger-txt); border-color: transparent; }
.mbadge.risk-pill { background: var(--warn-bg); color: var(--text-strong); border-color: var(--warn-border); }
.spark-svg { width: 42px; height: 15px; display: inline-block; vertical-align: middle; }
.mem-actions { display: flex; gap: 3px; align-items: center; }
.mact {
  border: 1px solid var(--border); background: var(--glass-soft); color: var(--text);
  padding: 2px 6px; border-radius: 6px; font-size: 10px; font-weight: 800; cursor: pointer;
}
.mact:hover { border-color: var(--lav); color: var(--lav-txt); }
.mact:disabled { opacity: 0.38; cursor: not-allowed; }
.mact.del { color: var(--danger-txt); border-color: transparent; background: var(--danger-soft); }

/* SETTINGS SCROLLABLE COMPACT BOX */
.settings-scroll { max-height: calc(100vh - 250px); overflow-y: auto; padding-inline-end: 2px; }
.settings-sec {
  font-size: 11px; font-weight: 800; color: var(--lav-txt);
  margin: 8px 0 4px; padding-top: 6px; border-top: 1px dashed var(--border);
  display: flex; align-items: center; gap: 4px;
}
.settings-sec:first-child { margin-top: 0; padding-top: 0; border-top: none; }
.setting-row {
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 5.5px 0; border-bottom: 1px solid var(--border);
  font-size: 12px; font-weight: 700;
}
.setting-row:last-child { border-bottom: none; }
.setting-lbl-wrap { display: flex; align-items: center; gap: 3px; flex-wrap: wrap; }
.setting-sub { font-size: 10.4px; font-weight: 500; color: var(--muted); margin-top: 1px; }
.workload-box {
  background: var(--glass-soft); border: 1px solid var(--border); border-radius: 10px;
  padding: 6px 9px; margin: 5px 0 4px; font-size: 11px; font-weight: 700; color: var(--text);
  display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 6px;
}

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

.credit { margin-top: 6px; text-align: center; font-size: 11px; font-weight: 600; color: var(--muted); }
.credit a { color: var(--lav-txt); font-weight: 800; text-decoration: none; cursor: pointer; }
.credit a:hover { text-decoration: underline; }

/* MODALS & HELP POPOVER */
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

.help-card {
  width: 100%; max-width: 390px;
  background: var(--glass-strong); border: 1.5px solid var(--border-strong);
  border-radius: 18px; padding: 14px 16px;
  box-shadow: 0 18px 42px rgba(10, 6, 26, 0.36);
}
.help-body { font-size: 12.4px; color: var(--text); line-height: 1.7; font-weight: 500; }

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
    <div class="stat-card"><div class="stat-num" id="stTotal">0</div><div class="stat-lbl"><span data-i18n="total">Total Words</span></div></div>
    <div class="stat-card"><div class="stat-num" id="stDue">0</div><div class="stat-lbl"><span data-i18n="due">Due Now</span></div></div>
    <div class="stat-card">
      <div class="stat-num" id="stMastered">0</div>
      <div class="stat-lbl"><span data-i18n="mastered">Mastered</span><button type="button" class="info-btn" onclick="openHelp(event,'mastered')">!</button></div>
    </div>
    <div class="stat-card">
      <div class="stat-num" id="stAvgR">--</div>
      <div class="stat-lbl"><span data-i18n="avgR">Memory Score</span><button type="button" class="info-btn" onclick="openHelp(event,'avgR')">!</button></div>
    </div>
  </div>

  <div class="tabs">
    <button class="tab active" onclick="switchTab('add')" data-i18n="tabAdd">Add Words</button>
    <button class="tab" onclick="switchTab('decks')" data-i18n="tabDecks">Decks & Files</button>
    <button class="tab" onclick="switchTab('list')" data-i18n="tabList">Cards & Leitner</button>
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
          <label><span data-i18n="deckLbl">Deck / Level</span></label>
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
          <span data-i18n="saveCard">Save Word</span>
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
        Each imported .txt file becomes a separate deck. Toggle active decks and use arrows to set priority:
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

  <!-- TAB 3: MY CARDS & INTERACTIVE 6-BOX LEITNER SCHEMATIC -->
  <div id="tab-list" class="panel">
    <div class="glass-box">
      <div class="leitner-wrap">
        <div class="leitner-head">
          <span class="leitner-title-group">
            <span id="leitnerTitle">Memory Boxes (Smart Leitner)</span>
            <button type="button" class="info-btn" onclick="openHelp(event,'leitner')">!</button>
          </span>
          <div class="leitner-metrics" id="leitnerMetrics"></div>
        </div>
        <div class="leitner-grid" id="leitnerGrid"></div>
        <div class="filter-row">
          <div class="filter-chips" id="statusChips"></div>
          <button type="button" class="info-btn" onclick="openHelp(event,'filters')">!</button>
        </div>
      </div>

      <div class="row" style="margin-bottom:7px;">
        <input id="inpSearch" type="text" style="flex:1" placeholder="Search words..." oninput="loadCards()" />
        <select id="filterDeck" style="width:170px;" onchange="refreshListAndLeitner()">
          <option value="">All Decks</option>
        </select>
      </div>
      <div class="card-list" id="cardList"></div>
    </div>
  </div>

  <!-- TAB 4: SETTINGS (FSRS-6 + LEITNER + SCHEDULER) -->
  <div id="tab-settings" class="panel">
    <div class="glass-box">
      <div class="settings-scroll">
        <div class="settings-sec" data-i18n="secGeneral">General & Display</div>
        <div class="setting-row">
          <span data-i18n="appLang">Interface Language</span>
          <select id="cfgLang" style="width:175px;" onchange="setLangQuick(this.value)">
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
          <span data-i18n="intervalLbl">Popup Interval (min) / Focus Delay (sec)</span>
          <div class="row" style="gap:6px;">
            <input id="cfgInterval" type="number" min="1" max="240" style="width:72px;text-align:center;" onchange="liveSyncSettings()" />
            <input id="cfgReadSec" type="number" min="1" max="30" style="width:66px;text-align:center;" onchange="liveSyncSettings()" />
          </div>
        </div>
        <div class="setting-row">
          <div>
            <div data-i18n="autoHideLbl">Auto-hide card after rating</div>
            <div class="setting-sub" data-i18n="autoHideSub">Turn OFF to show Prev/Next buttons on the open card</div>
          </div>
          <label class="switch"><input id="cfgAutoHide" type="checkbox" onchange="liveSyncSettings()" /><span class="slider"></span></label>
        </div>

        <div class="settings-sec">
          <span data-i18n="secMemory">Memory & Leitner System</span>
          <button type="button" class="info-btn" onclick="openHelp(event,'memoryMode')">!</button>
        </div>
        <div class="setting-row">
          <div>
            <div class="setting-lbl-wrap"><span data-i18n="memModeLbl">Review Method</span></div>
            <div class="setting-sub" id="memModeNote"></div>
          </div>
          <select id="cfgMemoryMode" style="width:205px;" onchange="onMemoryModeChanged()">
            <option value="fsrs6" data-i18n="modeFsrs6">Smart Leitner (Recommended)</option>
            <option value="leitner_classic" data-i18n="modeClassic">Classic Leitner (Fixed Days)</option>
          </select>
        </div>
        <div class="setting-row" id="classicProfRow" style="display:none;">
          <span data-i18n="classicProfLbl">Classic Box Intervals</span>
          <select id="cfgClassicProfile" style="width:205px;" onchange="liveSyncSettings()">
            <option value="extended" data-i18n="profExtended">Extended (1-3-7-14-30-90d)</option>
            <option value="traditional" data-i18n="profTrad">Traditional (1-2-4-8-16d)</option>
          </select>
        </div>
        <div class="setting-row" id="fsrsRetentionRow">
          <div>
            <div class="setting-lbl-wrap">
              <span data-i18n="retentionLbl">Memory Target & Daily New Words</span>
              <button type="button" class="info-btn" onclick="openHelp(event,'retention')">!</button>
            </div>
            <div class="setting-sub" data-i18n="retentionSub">85% balances speed & memory; 90%+ for exams</div>
          </div>
          <div class="row" style="gap:6px;">
            <select id="cfgRetention" style="width:82px;" onchange="updateWorkloadPreview(); liveSyncSettings();">
              <option value="0.78">78%</option>
              <option value="0.82">82%</option>
              <option value="0.85">85%</option>
              <option value="0.88">88%</option>
              <option value="0.90">90%</option>
              <option value="0.93">93%</option>
              <option value="0.95">95%</option>
            </select>
            <input id="cfgNewLimit" type="number" min="0" max="200" style="width:66px;text-align:center;" onchange="updateWorkloadPreview(); liveSyncSettings();" title="Max new words per day" />
          </div>
        </div>
        <div class="workload-box" id="workloadPreview"></div>
        <div class="setting-row">
          <div>
            <div class="setting-lbl-wrap">
              <span data-i18n="leechLbl">Tricky Words & Mastery Goal</span>
              <button type="button" class="info-btn" onclick="openHelp(event,'tricky')">!</button>
            </div>
            <div class="setting-sub" data-i18n="leechSub">Flag or archive stubborn words & Box 6 threshold</div>
          </div>
          <div class="row" style="gap:5px;">
            <input id="cfgLeechThresh" type="number" min="3" max="20" style="width:54px;text-align:center;" onchange="liveSyncSettings()" title="Mistake threshold" />
            <select id="cfgLeechAction" style="width:86px;" onchange="liveSyncSettings()">
              <option value="flag" data-i18n="leechFlag">Highlight</option>
              <option value="suspend" data-i18n="leechSuspend">Archive</option>
            </select>
            <select id="cfgMasteryDays" style="width:78px;" onchange="liveSyncSettings()">
              <option value="180" data-i18n="m180">6 mos</option>
              <option value="270" data-i18n="m270">9 mos</option>
              <option value="365" data-i18n="m365">1 yr</option>
            </select>
          </div>
        </div>

        <div class="settings-sec" data-i18n="secSystem">Schedule & Windows Startup</div>
        <div class="setting-row">
          <div>
            <div class="setting-lbl-wrap">
              <span data-i18n="autoPopupLbl">Automatic Card Popups</span>
              <button type="button" class="info-btn" onclick="openHelp(event,'autoPopup')">!</button>
            </div>
            <div class="setting-sub" data-i18n="autoPopupSub">Turning OFF pauses popups for this session; progress stays saved and resumes after Windows restart</div>
          </div>
          <label class="switch"><input id="cfgAutoPopup" type="checkbox" checked onchange="liveSyncSettings()" /><span class="slider"></span></label>
        </div>
        <div class="setting-row">
          <span data-i18n="autostartLbl">Start automatically with Windows</span>
          <label class="switch"><input id="cfgAutostart" type="checkbox" onchange="liveSyncSettings()" /><span class="slider"></span></label>
        </div>
        <div class="setting-row">
          <div>
            <div data-i18n="folderLbl">Auto-Sync Folder (.txt & Subfolders)</div>
            <div class="setting-sub" data-i18n="folderSub">Put separate deck files (e.g. A1.txt, A2.txt) here</div>
          </div>
          <button class="btn btn-soft btn-mini" onclick="pickFolder()" id="cfgFolderBtn">Browse...</button>
        </div>
      </div>

      <div class="row" style="margin-top:8px;">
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
    Built by <a onclick="openGithub()">Parisa Tabar</a> • FlipPop v__APP_VERSION__
  </div>
</div>

<input type="file" id="txtFileInput" accept=".txt,.csv,text/plain" style="display:none;" onchange="handleTxtSelected(event)" />

<!-- CLICKABLE HELP / INFO POPOVER MODAL -->
<div class="modal-bg" id="helpModal" onclick="if(event.target===this) closeModal('helpModal')">
  <div class="help-card">
    <div class="modal-head">
      <h3 id="helpTitle">Info</h3>
      <button class="btn btn-danger btn-mini" onclick="closeModal('helpModal')">✕</button>
    </div>
    <div class="help-body" id="helpBody"></div>
  </div>
</div>

<!-- STANDARD IMPORT & AI PROMPT MODAL -->
<div class="modal-bg" id="importModal" onclick="if(event.target===this) closeModal('importModal')">
  <div class="modal-card">
    <div class="modal-head">
      <h3 data-i18n="impTitle">Add Words via AI Prompt or .txt</h3>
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
          <label style="font-size:11px;font-weight:700;color:var(--muted)" data-i18n="newFileName">Deck / Level Name</label>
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
        <button class="btn btn-launch" style="flex:1" onclick="savePastedDeck()" data-i18n="saveAsTxtBtn">Save as .txt & Add Deck</button>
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
<div class="modal-bg" id="proModal" onclick="if(event.target===this) closeModal('proModal')">
  <div class="modal-card">
    <div class="modal-head">
      <h3>FlipPop Pro <span style="font-size:11px;color:var(--muted);font-weight:600;">(Coming Soon)</span></h3>
      <button class="btn btn-danger btn-mini" onclick="closeModal('proModal')">✕</button>
    </div>
    <div class="pro-feature">
      <div class="pro-ico-box"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a7 7 0 0 1 7 7c0 2.6-1.4 4.8-3.5 6l-.5 3H9l-.5-3A7 7 0 0 1 12 2z"/><line x1="9" y1="21" x2="15" y2="21"/></svg></div>
      <div><div class="pro-feature-title">Context-Aware AI Examples <span class="pro-pill">LOCKED</span></div><div class="pro-feature-desc">Auto-generates diverse sentences tailored to your CEFR level (A1–C1) and domain.</div></div>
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
      <div><div class="pro-feature-title">Cloud Sync & Personal Memory Tuner <span class="pro-pill">LOCKED</span></div><div class="pro-feature-desc">Sync memory progress across devices & auto-tune scheduling to your personal learning curve.</div></div>
    </div>
    <button class="btn btn-primary" style="width:100%;margin-top:6px;background:linear-gradient(135deg,#f59e0b,#ec4899);" onclick="openProUrl()" data-i18n="unlockProBtn">Unlock FlipPop Pro (GitHub)</button>
  </div>
</div>

<!-- ACCOUNT MODAL -->
<div class="modal-bg" id="accountModal" onclick="if(event.target===this) closeModal('accountModal')">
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

const SPK_SVG = `<svg class="ico-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>`;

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

const HELP_TIPS = {
  en: {
    mastered: {
      title: "Mastered Words (Box 6)",
      body: "Words that stay solid in your long-term memory for 6 months or longer (configurable in Settings). They only reappear once or twice a year so you never forget them."
    },
    avgR: {
      title: "Memory Score (Average Recall)",
      body: "Shows the estimated chance you can recall your learned words right now. Reviewing due cards regularly keeps this score high and fresh."
    },
    leitner: {
      title: "Smart Leitner Memory Boxes",
      body: "Your words automatically move from Box 1 (New) to Box 6 (Mastered) based on how long you remember them. Click any box to inspect its cards. Powered behind the scenes by FSRS-6."
    },
    filters: {
      title: "Quick Status Filters",
      body: "• Due: Ready for review right now.\n• Fading: Words your memory is starting to lose (below 85% recall).\n• Tricky: Words missed several times — try adding a note or example.\n• Archived: Paused words hidden from popups."
    },
    memoryMode: {
      title: "Smart Leitner vs. Classic Leitner",
      body: "Smart Leitner (FSRS-6) adapts each review interval to your real memory curve and saves study time. Classic Leitner uses fixed day intervals if you prefer traditional step-by-step boxes."
    },
    retention: {
      title: "Memory Target & Daily New Words",
      body: "Memory Target sets how strong you want recall to be before a card returns. 85% gives the best balance for vocabulary; 90%+ is great for upcoming exams (more daily reviews). Daily New Cap prevents review overload."
    },
    tricky: {
      title: "Tricky Words & Mastery Goal",
      body: "If you miss a word repeatedly, FlipPop highlights or archives it so you don't waste energy. Mastery Goal sets how many months of solid memory a word needs to reach Box 6."
    },
    autoPopup: {
      title: "Automatic Card Popups",
      body: "ON by default so cards appear automatically at your chosen interval. Turning this OFF pauses popups for this session without resetting your boxes, streaks, or word order — and it resumes automatically next time Windows starts."
    }
  },
  de: {
    mastered: {
      title: "Gemeisterte Wörter (Box 6)",
      body: "Wörter, die mindestens 6 Monate fest im Langzeitgedächtnis sitzen (in den Einstellungen anpassbar). Sie erscheinen nur noch 1–2 Mal pro Jahr zur Auffrischung."
    },
    avgR: {
      title: "Merkstärke (Durchschnittlicher Abruf)",
      body: "Zeigt geschätzt, wie sicher du deine gelernten Wörter gerade abrufen kannst. Regelmäßige Wiederholungen halten diesen Wert hoch."
    },
    leitner: {
      title: "Smarte Leitner-Lernboxen",
      body: "Deine Wörter wandern automatisch von Box 1 (Neu) bis Box 6 (Gemeistert), je nachdem wie stabil deine Erinnerung ist. Klicke auf eine Box, um ihre Karten zu sehen. Im Hintergrund arbeitet FSRS-6."
    },
    filters: {
      title: "Schnellfilter erklärt",
      body: "• Fällig: Jetzt bereit zur Wiederholung.\n• Verblassend: Erinnerung lässt nach (unter 85 %).\n• Knifflig: Mehrfach verfehlte Wörter — ein Beispielsatz hilft oft.\n• Archiv: Pausierte Wörter ohne Popups."
    },
    memoryMode: {
      title: "Smart-Leitner vs. Klassisches Leitner",
      body: "Smart-Leitner (FSRS-6) passt jeden Termin individuell an dein Gedächtnis an und spart viel Zeit. Klassisches Leitner nutzt feste Tagesabstände."
    },
    retention: {
      title: "Lernziel & Neue Wörter pro Tag",
      body: "Das Lernziel bestimmt, wie sicher ein Wort vor der nächsten Wiederholung sitzen soll. 85 % sind ideal für Vokabeln; 90 %+ eignen sich für Prüfungen. Das Tageslimit schützt vor Überlastung."
    },
    tricky: {
      title: "Knifflige Wörter & Meisterziel",
      body: "Wörter mit vielen Fehlversuchen werden automatisch markiert oder archiviert, damit sie dich nicht ausbremsen. Das Meisterziel legt fest, ab wann ein Wort in Box 6 landet."
    },
    autoPopup: {
      title: "Automatische Karten-Popups",
      body: "Standardmäßig aktiv, damit Karten automatisch erscheinen. Beim Ausschalten werden Popups nur für diese Sitzung pausiert — Boxen, Serien und Reihenfolge bleiben vollständig erhalten und starten nach einem Windows-Neustart automatisch weiter."
    }
  },
  fa: {
    mastered: {
      title: "لغات حفظ کامل (جعبه ۶)",
      body: "لغاتی که دست‌کم ۶ ماه (قابل تنظیم در تنظیمات) در حافظه بلندمدت شما ماندگار شده‌اند. این لغات برای جلوگیری از فراموشی، فقط سالی یک یا دو بار مرور سبک می‌شوند."
    },
    avgR: {
      title: "میزان یادآوری کل",
      body: "احتمال میانگین یادآوری لغاتِ مرور شده در همین لحظه را نشان می‌دهد. با مرور منظم کارت‌های آماده، این عدد همیشه بالا می‌ماند."
    },
    leitner: {
      title: "جعبه‌های حافظه (لایتنر هوشمند)",
      body: "لغات بر اساس مدت ماندگاری در حافظه‌تان به صورت خودکار از جعبه ۱ (تازه) تا جعبه ۶ (حفظ کامل) جابه‌جا می‌شوند. روی هر جعبه بزنید تا لغات داخل آن را ببینید. زمان‌بندی پشت‌صحنه با موتور پیشرفته FSRS-6 انجام می‌شود."
    },
    filters: {
      title: "راهنمای فیلترهای سریع",
      body: "• آماده مرور: کارت‌هایی که الان وقت مرورشان رسیده.\n• در حال فراموشی: لغاتی که کم‌کم از ذهن می‌روند (یادآوری زیر ۸۵٪).\n• چالش‌برانگیز: لغاتی که چند بار فراموش شده‌اند؛ اضافه کردن مثال یادگیری آن‌ها را آسان‌تر می‌کند.\n• بایگانی: کارت‌های متوقف‌شده که دیگر نمایش داده نمی‌شوند."
    },
    memoryMode: {
      title: "لایتنر هوشمند در برابر لایتنر کلاسیک",
      body: "در حالت لایتنر هوشمند (FSRS-6)، زمان مرور هر لغت دقیقاً متناسب با حافظه شما تنظیم می‌شود و زمان کمتری می‌برد. حالت کلاسیک از فواصل ثابت روزانه استفاده می‌کند."
    },
    retention: {
      title: "دقت یادآوری و سقف لغت جدید روزانه",
      body: "دقت یادآوری مشخص می‌کند قبل از تکرار بعدی چقدر مطمئن باشید لغت یادتان مانده؛ ۸۵٪ بهترین تعادل برای یادگیری زبان و ۹۰٪ به بالا مناسب آزمون است. سقف روزانه جلوی شلوغ شدن صف مرور را می‌گیرد."
    },
    tricky: {
      title: "مدیریت لغات سخت و هدف تسلط",
      body: "اگر لغتی چند بار پشت سر هم فراموش شود، برنامه آن را علامت‌گذاری یا بایگانی می‌کند تا وقتتان هدر نرود. هدف تسلط تعیین می‌کند لغت پس از چند ماه ماندگاری وارد جعبه ۶ (حفظ کامل) شود."
    },
    autoPopup: {
      title: "نمایش خودکار کارت‌ها",
      body: "به‌طور پیش‌فرض روشن است تا کارت‌ها طبق زمان‌بندی روی صفحه بیایند. با خاموش کردن این گزینه، نمایش خودکار فقط در همین نشست متوقف می‌شود؛ ترتیب جعبه‌های لایتنر و پیشرفت حافظه کاملاً دست‌نخورده می‌ماند و پس از ری‌استارت ویندوز دوباره خودکار فعال می‌شود."
    }
  }
};

const I18N = {
  en: {
    subTitle: "Smart Floating Flashcards", accountBtn: "Account", accountTitle: "FlipPop Account",
    accountDesc: "Cloud login & web portal are coming soon. Visit the official GitHub repository for releases and Pro early access.",
    visitGithub: "Open GitHub Repository", unlockProBtn: "Unlock FlipPop Pro (GitHub)",
    total: "Total Words", due: "Due Now", mastered: "Mastered", avgR: "Memory Score",
    tabAdd: "Add Words", tabDecks: "Decks & Files", tabList: "Cards & Leitner", tabSettings: "Settings",
    wordLang: "Word Language", meaningLang: "Meaning Language", enableThirdLbl: "Enable 3rd Language (Optional)",
    wordLbl: "Word / Phrase", deckLbl: "Deck / Level", listen: "Listen",
    meaningLbl: "Translation", translate: "Auto Translate",
    extraLbl: "3rd Language", synLbl: "Synonyms (Optional)", exLbl: "Example / Note (Optional)",
    saveCard: "Save Word", importOrPrompt: "AI Prompt / .txt",
    decksHint: "Each imported .txt file becomes a separate deck. Toggle active decks and use arrows to set priority:",
    addTxtFile: "Import .txt File", pasteCreateBtn: "Create via AI Prompt",
    mtPaste: "AI Prompt & Paste", mtFile: "Import .txt File",
    newFileName: "Deck / Level Name", wordCountLbl: "Count", topicLbl: "Topic (Optional)",
    copyBasic: "Copy 2-Col Prompt", copyPro: "Copy Full Prompt (+Example)",
    pasteAreaLbl: "Paste AI output lines here (clean list without headers):",
    saveAsTxtBtn: "Save as .txt & Add Deck", chooseTxtShort: "Import .txt",
    noDecks: "No decks yet. Import a .txt file or generate a list with AI.",
    allLevels: "All Decks", appLang: "Interface Language",
    secGeneral: "General & Display", secMemory: "Memory & Leitner System", secSystem: "Schedule & Windows Startup",
    cardOrderLbl: "Card Display Order", ordBidir: "Two-way (Word ↔ Meaning)", ordFront: "Word First → Meaning", ordBack: "Meaning First → Word",
    voicePersonaLbl: "Voice & Accent Style", vpFemale: "Woman", vpMale: "Man", vpChild: "Child", vpOldW: "Senior Woman", vpOldM: "Senior Man",
    intervalLbl: "Popup Interval (min) / Focus Delay (sec)",
    autoHideLbl: "Auto-hide card after rating", autoHideSub: "Turn OFF to show Prev/Next buttons on the open card",
    memModeLbl: "Review Method",
    modeFsrs6: "Smart Leitner (Recommended)", modeClassic: "Classic Leitner (Fixed Days)",
    modeNoteFsrs6: "Adapts review dates to your memory automatically using FSRS-6.",
    modeNoteClassic: "Moves cards step-by-step using fixed day intervals.",
    classicProfLbl: "Classic Box Intervals", profExtended: "Extended (1-3-7-14-30-90d)", profTrad: "Traditional (1-2-4-8-16d)",
    retentionLbl: "Memory Target & Daily New Words", retentionSub: "85% balances speed & memory; 90%+ for exams",
    leechLbl: "Tricky Words & Mastery Goal", leechSub: "Flag or archive stubborn words & Box 6 threshold",
    leechFlag: "Highlight", leechSuspend: "Archive",
    m180: "6 mos", m270: "9 mos", m365: "1 yr",
    autoPopupLbl: "Automatic Card Popups",
    autoPopupSub: "Turning OFF pauses popups for this session; progress stays saved and resumes after Windows restart",
    autostartLbl: "Start automatically with Windows", folderLbl: "Auto-Sync Folder (.txt & Subfolders)", folderSub: "Put separate deck files (e.g. A1.txt, A2.txt) here",
    saveSettings: "Save Settings", quit: "Quit", testNow: "Show Card Now", runBg: "Hide to Background",
    impTitle: "Add Words via AI Prompt or .txt",
    fmt1: "1. Basic Bilingual (2 columns)", fmt2: "2. Trilingual (3 columns)", fmt3: "3. Full (+ Synonyms & Example)",
    copyP: "Copy Prompt", chooseTxt: "Browse & Select .txt File", searchPh: "Search words...",
    savedMsg: "Word saved.", settingsSaved: "Settings saved & applied live.", copiedP: "AI Prompt copied to clipboard.",
    importedMsg: (n) => `Imported ${n} words.`, createdFileMsg: (f, n) => `Created ${f} (${n} words).`,
    emptyPaste: "Please enter a deck name and at least one line.", deckMeta: (t, d) => `${t} words • ${d} due`,
    offlineTr: "Offline — type translation manually.", noCards: "No due words in active decks right now.",
    langMismatchContent: (decks) => `Wrong voice accent detected in: ${decks.join(", ")} (card text doesn't match stored language).`,
    langMismatchMeta: (decks) => `Selected languages differ from active deck(s): ${decks.join(", ")}`,
    inputMismatchMsg: "Typed text doesn't match selected Word/Meaning language.",
    voiceBlockedMsg: (lang) => `Voice blocked: text script doesn't match "${lang}" accent. Swap or fix language first.`,
    swapLangQuick: "Swap Languages",
    autoFixBtn: "Auto-Fix Accent", fixDeckLangBtn: "Sync Deck Voice", swapSidesBtn: "Swap Word/Meaning",
    autoFixedMsg: (n) => n > 0 ? `Auto-fixed voice language on ${n} words.` : "No inverted cards found — use Sync Deck Voice.",
    syncedMsg: (n) => `Updated voice language on ${n} words.`,
    swappedMsg: (n) => `Swapped word & meaning on ${n} words.`,
    boxNames: ["1 · New", "2 · Familiar", "3 · Learning", "4 · Strong", "5 · Deep", "6 · Mastered"],
    boxRangesFsrs: (md) => {
      const m = md >= 360 ? "1 yr" : (md >= 260 ? "9m" : "6m");
      return ["< 3d", "3–10d", "10–30d", "1–3m", `3–${m}`, `${m}+`];
    },
    classicUnit: (v) => `${v}d`,
    dueShort: (n) => `${n} due`,
    leitnerTitleFsrs: "Memory Boxes (Smart Leitner)",
    leitnerTitleClassic: "Classic Leitner Boxes",
    chips: { all: "All", due: "Due", at_risk: "Fading", leech: "Tricky", new: "New", mastered: "Mastered", suspended: "Archived" },
    metricToday: (n) => `Today: ${n}`, metricStreak: (d) => `Streak: ${d}d`, metricTrueR: (p) => `30d Success: ${p}%`,
    workloadTxt: (rev, min, dr) => `Estimated pace at ${dr}% target: ~${rev} reviews/day (~${min} min)`,
    boxBadge: (b, sTxt) => `Box ${b} · ${sTxt}`,
    stabZero: "New", stabDays: (v) => `${v}d`, stabMonths: (v) => `${v}m`,
    recallLbl: (v) => `Recall: ${v}`, diffLbl: (v) => `Diff: ${v}`,
    dueNow: "Due now", inDays: (d) => `in ${d}d`, inHrs: (h) => `in ${h}h`,
    actArchive: "Archive", actRestore: "Restore", actReset: "Reset", leechTag: "Tricky",
    manualMoved: (b) => `Moved to Box ${b}.`,
    cardResetMsg: "Card reset to New.",
    guideHtml: `<b>How to add words in 3 quick steps:</b><ol>
      <li>Set count & topic, then click <b>Copy Prompt</b> and send it to ChatGPT, Gemini, or Claude.</li>
      <li>Paste the generated lines into the box below — <b>OR</b> download the <code>.txt</code> file if your AI creates one.</li>
      <li>Click <b>Save as .txt & Add Deck</b> (or <b>Import .txt</b>) to start learning immediately.</li>
    </ol>`
  },
  de: {
    subTitle: "Smarte schwebende Lernkarten", accountBtn: "Konto", accountTitle: "FlipPop Konto",
    accountDesc: "Cloud-Login & Web-Portal kommen bald. Besuche das offizielle GitHub-Repository für Updates und Pro-Zugang.",
    visitGithub: "GitHub-Repository öffnen", unlockProBtn: "FlipPop Pro freischalten (GitHub)",
    total: "Alle Wörter", due: "Jetzt fällig", mastered: "Gemeistert", avgR: "Merkstärke",
    tabAdd: "Hinzufügen", tabDecks: "Stapel & Dateien", tabList: "Karten & Leitner", tabSettings: "Einstellungen",
    wordLang: "Wortsprache", meaningLang: "Bedeutungssprache", enableThirdLbl: "3. Sprache aktivieren (Optional)",
    wordLbl: "Wort / Ausdruck", deckLbl: "Stapel / Level", listen: "Anhören",
    meaningLbl: "Übersetzung", translate: "Auto-Übersetzen",
    extraLbl: "3. Sprache", synLbl: "Synonyme (Optional)", exLbl: "Beispiel / Notiz (Optional)",
    saveCard: "Wort speichern", importOrPrompt: "AI-Prompt / .txt",
    decksHint: "Jede importierte .txt-Datei bildet einen eigenen Stapel. Aktiviere Stapel und ordne die Priorität:",
    addTxtFile: ".txt-Datei laden", pasteCreateBtn: "Mit AI-Prompt erstellen",
    mtPaste: "AI-Prompt & Einfügen", mtFile: ".txt-Datei laden",
    newFileName: "Stapel- / Dateiname", wordCountLbl: "Anzahl", topicLbl: "Thema (Optional)",
    copyBasic: "2-Spalten-Prompt", copyPro: "Voll-Prompt (+Beispiel)",
    pasteAreaLbl: "AI-Ausgabezeilen hier einfügen (ohne Kopfzeilen):",
    saveAsTxtBtn: "Als .txt speichern & Stapel anlegen", chooseTxtShort: ".txt laden",
    noDecks: "Noch keine Stapel vorhanden. Importiere eine .txt-Datei oder erstelle eine Liste mit AI.",
    allLevels: "Alle Stapel", appLang: "App-Sprache",
    secGeneral: "Allgemein & Anzeige", secMemory: "Gedächtnis- & Leitner-System", secSystem: "Zeitplan & Windows-Start",
    cardOrderLbl: "Karten-Reihenfolge", ordBidir: "Beidseitig (Wort ↔ Bedeutung)", ordFront: "Zuerst Wort → Bedeutung", ordBack: "Zuerst Bedeutung → Wort",
    voicePersonaLbl: "Stimme & Stil", vpFemale: "Frau", vpMale: "Mann", vpChild: "Kind", vpOldW: "Ältere Frau", vpOldM: "Älterer Mann",
    intervalLbl: "Popup-Intervall (Min.) / Lesezeit (Sek.)",
    autoHideLbl: "Karte nach Bewertung ausblenden", autoHideSub: "Aus = Zurück/Weiter-Buttons auf der Karte anzeigen",
    memModeLbl: "Lernmethode",
    modeFsrs6: "Smart-Leitner (Empfohlen)", modeClassic: "Klassisches Leitner (Feste Tage)",
    modeNoteFsrs6: "Passt Wiederholungen mit FSRS-6 automatisch an dein Gedächtnis an.",
    modeNoteClassic: "Verschiebt Karten schrittweise nach festen Tagesabständen.",
    classicProfLbl: "Klassische Box-Abstände", profExtended: "Erweitert (1-3-7-14-30-90T)", profTrad: "Traditionell (1-2-4-8-16T)",
    retentionLbl: "Lernziel & Neue Wörter/Tag", retentionSub: "85 % ideal für Vokabeln; 90 %+ für Prüfungen",
    leechLbl: "Knifflige Wörter & Meisterziel", leechSub: "Schwierige Wörter markieren/archivieren & Box-6-Ziel",
    leechFlag: "Markieren", leechSuspend: "Archivieren",
    m180: "6 Mon.", m270: "9 Mon.", m365: "1 Jahr",
    autoPopupLbl: "Automatische Karten-Popups",
    autoPopupSub: "Aus pausiert Popups nur für diese Sitzung; Fortschritt bleibt erhalten und startet nach Neustart wieder",
    autostartLbl: "Automatisch mit Windows starten", folderLbl: "Auto-Sync-Ordner (.txt & Unterordner)", folderSub: "Lege getrennte Stapel-Dateien hier ab",
    saveSettings: "Speichern", quit: "Beenden", testNow: "Karte jetzt zeigen", runBg: "Im Hintergrund ausführen",
    impTitle: "Wörter per AI-Prompt oder .txt",
    fmt1: "1. Basis Zweisprachig (2 Spalten)", fmt2: "2. Dreisprachig (3 Spalten)", fmt3: "3. Voll (+ Synonyme & Beispiel)",
    copyP: "Prompt kopieren", chooseTxt: ".txt-Datei auswählen", searchPh: "Wörter durchsuchen...",
    savedMsg: "Wort gespeichert.", settingsSaved: "Gespeichert & live angewendet.", copiedP: "AI-Prompt kopiert.",
    importedMsg: (n) => `${n} Wörter importiert.`, createdFileMsg: (f, n) => `${f} erstellt (${n} Wörter).`,
    emptyPaste: "Bitte Namen und mindestens eine Zeile eingeben.", deckMeta: (t, d) => `${t} Wörter • ${d} fällig`,
    offlineTr: "Offline — bitte manuell eingeben.", noCards: "Keine fälligen Wörter in aktiven Stapeln.",
    langMismatchContent: (decks) => `Falscher Sprachakzent erkannt in: ${decks.join(", ")} (Text passt nicht zur gespeicherten Sprache).`,
    langMismatchMeta: (decks) => `Gewählte Sprache weicht von aktiven Stapeln ab: ${decks.join(", ")}`,
    inputMismatchMsg: "Der eingegebene Text passt nicht zur gewählten Sprache.",
    voiceBlockedMsg: (lang) => `Vorlesen gestoppt: Text passt nicht zur Sprache "${lang}". Bitte Sprache korrigieren.`,
    swapLangQuick: "Sprachen tauschen",
    autoFixBtn: "Akzent automatisch korrigieren", fixDeckLangBtn: "Stimme synchronisieren", swapSidesBtn: "Wort/Bedeutung tauschen",
    autoFixedMsg: (n) => n > 0 ? `Sprachakzent bei ${n} Wörtern korrigiert.` : "Keine vertauschten Karten gefunden — nutze Stimme synchronisieren.",
    syncedMsg: (n) => `Sprache für ${n} Wörter aktualisiert.`,
    swappedMsg: (n) => `Wort & Bedeutung bei ${n} Wörtern getauscht.`,
    boxNames: ["1 · Neu", "2 · Vertraut", "3 · Festigend", "4 · Sicher", "5 · Tief", "6 · Gemeistert"],
    boxRangesFsrs: (md) => {
      const m = md >= 360 ? "1 J." : (md >= 260 ? "9 M." : "6 M.");
      return ["< 3T", "3–10T", "10–30T", "1–3 M.", `3–${m}`, `${m}+`];
    },
    classicUnit: (v) => `${v}T`,
    dueShort: (n) => `${n} fällig`,
    leitnerTitleFsrs: "Lernboxen (Smart-Leitner)",
    leitnerTitleClassic: "Klassische Leitner-Boxen",
    chips: { all: "Alle", due: "Fällig", at_risk: "Verblassend", leech: "Knifflig", new: "Neu", mastered: "Gemeistert", suspended: "Archiv" },
    metricToday: (n) => `Heute: ${n}`, metricStreak: (d) => `Serie: ${d} Tage`, metricTrueR: (p) => `30T-Erfolg: ${p}%`,
    workloadTxt: (rev, min, dr) => `Geschätztes Pensum bei ${dr}% Ziel: ~${rev} Wdh./Tag (~${min} Min.)`,
    boxBadge: (b, sTxt) => `Box ${b} · ${sTxt}`,
    stabZero: "Neu", stabDays: (v) => `${v}T`, stabMonths: (v) => `${v}M`,
    recallLbl: (v) => `Abruf: ${v}`, diffLbl: (v) => `Schwer: ${v}`,
    dueNow: "Jetzt fällig", inDays: (d) => `in ${d}T`, inHrs: (h) => `in ${h}Std`,
    actArchive: "Archiv", actRestore: "Aktivieren", actReset: "Neu starten", leechTag: "Knifflig",
    manualMoved: (b) => `In Box ${b} verschoben.`,
    cardResetMsg: "Karte auf Neu zurückgesetzt.",
    guideHtml: `<b>So fügst du Wörter in 3 Schritten hinzu:</b><ol>
      <li>Anzahl & Thema wählen, <b>Prompt kopieren</b> und an ChatGPT, Gemini oder Claude senden.</li>
      <li>Ausgabe direkt unten einfügen — <b>ODER</b> die erzeugte <code>.txt</code>-Datei herunterladen.</li>
      <li>Auf <b>Als .txt speichern</b> (oder <b>.txt laden</b>) klicken und sofort lernen.</li>
    </ol>`
  },
  fa: {
    subTitle: "فلش‌کارت هوشمند شناور", accountBtn: "حساب کاربری", accountTitle: "حساب کاربری FlipPop",
    accountDesc: "ورود ابری و وب‌سایت به‌زودی راه‌اندازی می‌شود. برای آپدیت‌ها و دسترسی زودهنگام نسخه پرو، گیت‌هاب پروژه را ببینید.",
    visitGithub: "باز کردن گیت‌هاب پروژه", unlockProBtn: "ارتقا به نسخه پرو (گیت‌هاب)",
    total: "کل لغات", due: "آماده مرور", mastered: "حفظ کامل", avgR: "میزان یادآوری",
    tabAdd: "افزودن لغت", tabDecks: "دسته‌ها و فایل‌ها", tabList: "لیست لغات و لایتنر", tabSettings: "تنظیمات",
    wordLang: "زبان لغت", meaningLang: "زبان ترجمه", enableThirdLbl: "فعال‌سازی زبان سوم (اختیاری)",
    wordLbl: "کلمه یا عبارت", deckLbl: "دسته / سطح", listen: "تلفظ",
    meaningLbl: "معنی اصلی", translate: "ترجمه هوشمند",
    extraLbl: "زبان سوم", synLbl: "مترادف (اختیاری)", exLbl: "مثال / توضیح (اختیاری)",
    saveCard: "ذخیره لغت", importOrPrompt: "پرامپت AI / فایل .txt",
    decksHint: "هر فایل .txt یک دسته مجزا می‌سازد. دسته‌های دلخواه را فعال کنید و ترتیب مرور را بچینید:",
    addTxtFile: "ایمپورت فایل .txt", pasteCreateBtn: "ساخت با پرامپت AI",
    mtPaste: "پرامپت AI و پیست متن", mtFile: "ایمپورت فایل .txt",
    newFileName: "نام دسته / فایل جدید", wordCountLbl: "تعداد لغت", topicLbl: "موضوع (اختیاری)",
    copyBasic: "کپی پرامپت ۲ ستونه", copyPro: "کپی پرامپت کامل (+مثال)",
    pasteAreaLbl: "متن خروجی AI را مستقیم اینجا پیست کنید (بدون خط تنظیمات زبان):",
    saveAsTxtBtn: "ذخیره فایل .txt و افزودن دسته", chooseTxtShort: "ایمپورت .txt",
    noDecks: "هنوز دسته‌ای وجود ندارد. یک فایل .txt اضافه کنید یا با پرامپت AI بسازید.",
    allLevels: "همه دسته‌ها", appLang: "زبان برنامه",
    secGeneral: "تنظیمات عمومی و نمایش", secMemory: "سیستم حافظه و جعبه لایتنر", secSystem: "زمان‌بندی و اجرای خودکار ویندوز",
    cardOrderLbl: "ترتیب نمایش روی کارت", ordBidir: "دوطرفه (کلمه ↔ معنی)", ordFront: "اول کلمه ← بعد معنی", ordBack: "اول معنی ← بعد کلمه",
    voicePersonaLbl: "تیپ صدا و لهجه", vpFemale: "زن", vpMale: "مرد", vpChild: "کودک", vpOldW: "پیرزن", vpOldM: "پیرمرد",
    intervalLbl: "فاصله پاپ‌آپ (دقیقه) / مکث تمرکز (ثانیه)",
    autoHideLbl: "بسته شدن خودکار پس از پاسخ", autoHideSub: "با خاموش کردن، دکمه‌های قبلی و بعدی روی کارت باز نمایش داده می‌شوند",
    memModeLbl: "روش برنامه‌ریزی مرور",
    modeFsrs6: "لایتنر هوشمند (توصیه‌شده)", modeClassic: "لایتنر کلاسیک (روزهای ثابت)",
    modeNoteFsrs6: "زمان مرور هر لغت را با موتور FSRS-6 دقیقاً متناسب با حافظه شما تنظیم می‌کند.",
    modeNoteClassic: "لغات را پله‌به‌پله با فواصل روزانه ثابت بین جعبه‌ها جابه‌جا می‌کند.",
    classicProfLbl: "فواصل جعبه‌های کلاسیک", profExtended: "توسعه‌یافته (۱-۳-۷-۱۴-۳۰-۹۰ روز)", profTrad: "سنتی (۱-۲-۴-۸-۱۶ روز)",
    retentionLbl: "دقت یادآوری و سقف لغت روزانه", retentionSub: "۸۵٪ بهترین تعادل برای لغت و ۹۰٪ به بالا مناسب آزمون است",
    leechLbl: "مدیریت لغات سخت و هدف تسلط", leechSub: "علامت‌گذاری یا بایگانی لغات سخت و آستانه جعبه ۶",
    leechFlag: "برچسب", leechSuspend: "بایگانی",
    m180: "۶ ماه", m270: "۹ ماه", m365: "۱ سال",
    autoPopupLbl: "نمایش خودکار کارت‌ها",
    autoPopupSub: "با خاموش کردن، فقط در این نشست متوقف می‌شود؛ ترتیب جعبه‌ها حفظ شده و پس از ری‌استارت ویندوز خودکار ادامه می‌یابد",
    autostartLbl: "اجرای خودکار با روشن شدن ویندوز", folderLbl: "پوشه همگام‌سازی فایل‌ها (.txt و زیرپوشه‌ها)", folderSub: "فایل‌های دسته‌های مختلف (مثل A1.txt) را اینجا قرار دهید",
    saveSettings: "ذخیره تنظیمات", quit: "خروج کامل", testNow: "نمایش کارت الان", runBg: "رفتن به پس‌زمینه",
    impTitle: "افزودن لغت با پرامپت AI یا فایل .txt",
    fmt1: "۱. دوزبانه ساده (۲ ستونی)", fmt2: "۲. سه‌زبانه (۳ ستونی)", fmt3: "۳. کامل (+ مترادف و مثال)",
    copyP: "کپی پرامپت", chooseTxt: "انتخاب فایل .txt از سیستم", searchPh: "جست‌وجو در لغات...",
    savedMsg: "لغت جدید ذخیره شد.", settingsSaved: "تنظیمات ذخیره و روی کارت اعمال شد.", copiedP: "پرامپت هوشمند کپی شد.",
    importedMsg: (n) => `${n} لغت اضافه/به‌روز شد.`, createdFileMsg: (f, n) => `فایل ${f} ساخته شد (${n} لغت).`,
    emptyPaste: "لطفاً نام دسته و حداقل یک خط لغت وارد کنید.", deckMeta: (t, d) => `${t} لغت • ${d} آماده مرور`,
    offlineTr: "آفلاین هستید — معنی را دستی وارد کنید.", noCards: "در دسته‌های فعال الان کارتی برای مرور نیست.",
    langMismatchContent: (decks) => `تضاد لهجه و متن در دسته(های) ${decks.join("، ")} شناسایی شد (زبان ثبت‌شده با متن کارت همخوانی ندارد).`,
    langMismatchMeta: (decks) => `زبان انتخابی بالا با زبان دسته‌های فعال متفاوت است: ${decks.join("، ")}`,
    inputMismatchMsg: "متن تایپ‌شده با زبان انتخابی (لغت/ترجمه) همخوانی ندارد!",
    voiceBlockedMsg: (lang) => `هشدار لهجه: متن با زبان «${lang}» همخوانی ندارد. ابتدا زبان را اصلاح یا جابه‌جا کنید.`,
    swapLangQuick: "جابه‌جایی زبان‌ها",
    autoFixBtn: "اصلاح خودکار لهجه", fixDeckLangBtn: "همگام‌سازی زبان ویس", swapSidesBtn: "جابه‌جایی کلمه و معنی",
    autoFixedMsg: (n) => n > 0 ? `لهجه و زبان ${n} لغت به صورت خودکار اصلاح شد.` : "تضاد معکوس پیدا نشد — از دکمه همگام‌سازی زبان ویس استفاده کنید.",
    syncedMsg: (n) => `زبان و ویس ${n} لغت به‌روزرسانی شد.`,
    swappedMsg: (n) => `جای کلمه و معنی در ${n} لغت اصلاح شد.`,
    boxNames: ["۱ · تازه", "۲ · آشنا", "۳ · در حال یادگیری", "۴ · مسلط", "۵ · ماندگار", "۶ · حفظ کامل"],
    boxRangesFsrs: (md) => {
      const m = md >= 360 ? "۱ سال" : (md >= 260 ? "۹ ماه" : "۶ ماه");
      return ["زیر ۳ روز", "۳ تا ۱۰ روز", "۱۰ تا ۳۰ روز", "۱ تا ۳ ماه", `۳ تا ${m}`, `بالای ${m}`];
    },
    classicUnit: (v) => `${v} روز`,
    dueShort: (n) => `${n} مرور`,
    leitnerTitleFsrs: "جعبه‌های حافظه (لایتنر هوشمند)",
    leitnerTitleClassic: "جعبه لایتنر کلاسیک",
    chips: { all: "همه", due: "آماده مرور", at_risk: "در حال فراموشی", leech: "چالش‌برانگیز", new: "تازه", mastered: "حفظ کامل", suspended: "بایگانی" },
    metricToday: (n) => `امروز: ${n}`, metricStreak: (d) => `تداوم: ${d} روز`, metricTrueR: (p) => `موفقیت ماهانه: ${p}٪`,
    workloadTxt: (rev, min, dr) => `برآورد مرور روزانه در دقت ${dr}٪: حدود ${rev} کارت (~${min} دقیقه)`,
    boxBadge: (b, sTxt) => `جعبه ${b} · ${sTxt}`,
    stabZero: "تازه", stabDays: (v) => `${v} روز`, stabMonths: (v) => `${v} ماه`,
    recallLbl: (v) => `یادآوری: ${v}`, diffLbl: (v) => `سختی: ${v}`,
    dueNow: "آماده مرور", inDays: (d) => `${d} روز دیگر`, inHrs: (h) => `${h} ساعت دیگر`,
    actArchive: "بایگانی", actRestore: "بازگردانی", actReset: "شروع مجدد", leechTag: "چالش‌برانگیز",
    manualMoved: (b) => `به جعبه ${b} منتقل شد.`,
    cardResetMsg: "کارت به حالت تازه برگردانده شد.",
    guideHtml: `<b>راهنمای ۳ مرحله‌ای افزودن لغت:</b><ol>
      <li>تعداد لغات و موضوع دلخواه را وارد کنید، دکمه <b>کپی پرامپت</b> را بزنید و در ChatGPT، Gemini یا Claude بفرستید.</li>
      <li>خروجی را مستقیم در باکس پایین پیست کنید — <b>یا</b> اگر هوش مصنوعی فایل <code>.txt</code> داد، آن را دانلود کنید.</li>
      <li>دکمه <b>ذخیره فایل .txt و افزودن دسته</b> (یا <b>ایمپورت .txt</b>) را بزنید تا مرور شروع شود.</li>
    </ol>`
  }
};

let currentLang = "en";
let currentTheme = "light";
let activeAudio = null;
let inputCheckTimer = null;
let selectedBoxFilter = 0;
let selectedStatusFilter = "all";
let lastSchematic = null;

function openHelp(ev, key) {
  if (ev) ev.stopPropagation();
  const pack = (HELP_TIPS[currentLang] || HELP_TIPS.en)[key];
  if (!pack) return;
  document.getElementById("helpTitle").textContent = pack.title;
  document.getElementById("helpBody").innerHTML = pack.body.replace(/\n/g, "<br>");
  document.getElementById("helpModal").classList.add("open");
}

window.addEventListener("keydown", (ev) => {
  if (ev.key === "Escape") {
    ["helpModal", "importModal", "proModal", "accountModal"].forEach(closeModal);
  }
});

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

function updateMemoryModeUI() {
  const mode = document.getElementById("cfgMemoryMode").value;
  const dict = I18N[currentLang];
  document.getElementById("classicProfRow").style.display = mode === "leitner_classic" ? "flex" : "none";
  document.getElementById("fsrsRetentionRow").style.display = mode === "fsrs6" ? "flex" : "none";
  document.getElementById("workloadPreview").style.display = mode === "fsrs6" ? "flex" : "none";
  document.getElementById("memModeNote").textContent = mode === "fsrs6" ? dict.modeNoteFsrs6 : dict.modeNoteClassic;
}

async function onMemoryModeChanged() {
  updateMemoryModeUI();
  await liveSyncSettings();
  if (document.getElementById("tab-list").classList.contains("active")) refreshListAndLeitner();
}

async function updateWorkloadPreview() {
  if (!window.pywebview || !window.pywebview.api) return;
  const dr = parseFloat(document.getElementById("cfgRetention").value || "0.85");
  const lim = parseInt(document.getElementById("cfgNewLimit").value || "20", 10);
  const est = await window.pywebview.api.estimate_daily_workload(dr, lim);
  if (est) {
    document.getElementById("workloadPreview").textContent =
      I18N[currentLang].workloadTxt(est.est_daily_reviews, est.est_minutes, est.desired_retention_pct);
  }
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
  const filterSel = document.getElementById("filterDeck");
  if (filterSel && filterSel.options.length > 0 && filterSel.options[0].value === "") {
    filterSel.options[0].textContent = dict.allLevels;
  }
  document.getElementById("cfgLang").value = currentLang;
  ["en", "de", "fa"].forEach(l => document.getElementById("lp-" + l).classList.toggle("active", l === currentLang));
  updateDynamicExamples();
  updateMemoryModeUI();
  updateWorkloadPreview();
  checkLangMismatchUI();
  runInputMismatchCheck();
  if (document.getElementById("tab-decks").classList.contains("active")) loadDecks();
  if (document.getElementById("tab-list").classList.contains("active")) populateDeckFilter().then(refreshListAndLeitner);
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
  if (name === "list") populateDeckFilter().then(refreshListAndLeitner);
  if (name === "settings") updateWorkloadPreview();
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

  document.getElementById("cfgInterval").value = cfg.interval_min || "8";
  document.getElementById("cfgReadSec").value = cfg.read_sec || "3";
  document.getElementById("cfgCardOrder").value = cfg.card_order || "bidirectional";
  document.getElementById("cfgPersona").value = cfg.voice_persona || "female";
  document.getElementById("cfgAutoHide").checked = (cfg.auto_hide ?? "1") === "1";
  document.getElementById("cfgAutostart").checked = !!cfg.autostart;
  // Positive toggle: ON (checked) = auto popups active (scheduler_paused !== "1")
  document.getElementById("cfgAutoPopup").checked = (cfg.scheduler_paused || "0") !== "1";

  document.getElementById("cfgMemoryMode").value = cfg.memory_mode || "fsrs6";
  document.getElementById("cfgClassicProfile").value = cfg.classic_profile || "extended";
  const drStr = Number(cfg.desired_retention || 0.85).toFixed(2);
  const retSel = document.getElementById("cfgRetention");
  if ([...retSel.options].some(o => o.value === drStr)) retSel.value = drStr; else retSel.value = "0.85";
  document.getElementById("cfgNewLimit").value = cfg.daily_new_limit || "20";
  document.getElementById("cfgLeechThresh").value = cfg.leech_threshold || "6";
  document.getElementById("cfgLeechAction").value = cfg.leech_action || "flag";
  document.getElementById("cfgMasteryDays").value = cfg.mastery_days || "180";

  const folderName = (cfg.watch_folder || "").split("\\").pop() || "Browse...";
  document.getElementById("cfgFolderBtn").textContent = folderName;

  const uiL = cfg.ui_lang || "en";
  document.getElementById("stAvgR").textContent = st.avg_retrievability_pct > 0
    ? (uiL === "fa" ? `${st.avg_retrievability_pct}٪` : `${st.avg_retrievability_pct}%`)
    : "--";

  applyUiLang(uiL);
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
    // Positive toggle inverted back to backend flag: checked -> "0" (running), unchecked -> "1" (paused)
    scheduler_paused: document.getElementById("cfgAutoPopup").checked ? "0" : "1",
    third_lang_enabled: document.getElementById("chkThirdLang").checked ? "1" : "0",
    default_front_lang: document.getElementById("frontLang").value,
    default_back_lang: document.getElementById("backLang").value,
    default_extra_lang: document.getElementById("extraLang").value,
    memory_mode: document.getElementById("cfgMemoryMode").value || "fsrs6",
    classic_profile: document.getElementById("cfgClassicProfile").value || "extended",
    desired_retention: document.getElementById("cfgRetention").value || "0.85",
    daily_new_limit: document.getElementById("cfgNewLimit").value || "20",
    leech_threshold: document.getElementById("cfgLeechThresh").value || "6",
    leech_action: document.getElementById("cfgLeechAction").value || "flag",
    mastery_days: document.getElementById("cfgMasteryDays").value || "180",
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
  await playSpeech(sample, fl, true, true);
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

/* INTERACTIVE 6-BOX LEITNER SCHEMATIC */
async function refreshListAndLeitner() {
  const deck = document.getElementById("filterDeck").value || "";
  lastSchematic = await window.pywebview.api.get_leitner_schematic(deck);
  renderLeitnerSchematic(lastSchematic);
  await loadCards();
}

function renderLeitnerSchematic(sch) {
  if (!sch) return;
  const d = I18N[currentLang];
  const s = sch.summary || {};
  document.getElementById("leitnerTitle").textContent =
    sch.memory_mode === "leitner_classic" ? d.leitnerTitleClassic : d.leitnerTitleFsrs;

  const metricsEl = document.getElementById("leitnerMetrics");
  metricsEl.innerHTML = `
    <span class="metric-pill">${d.metricToday(s.reviewed_today || 0)}</span>
    <span class="metric-pill">${d.metricStreak(s.streak_days || 0)}</span>
    <span class="metric-pill">${d.metricTrueR(s.true_retention_pct || 0)}</span>
  `;

  const ranges = sch.memory_mode === "leitner_classic"
    ? (sch.classic_days || [1, 3, 7, 14, 30, 90]).map(v => d.classicUnit(v))
    : d.boxRangesFsrs(sch.mastery_days || 180);

  const pctSign = currentLang === "fa" ? "٪" : "%";
  const grid = document.getElementById("leitnerGrid");
  grid.innerHTML = "";
  (sch.boxes || []).forEach((b, idx) => {
    const card = document.createElement("div");
    card.className = "lbox" + (selectedBoxFilter === b.box ? " active" : "");
    card.style.setProperty("--box-clr", b.color);
    card.innerHTML = `
      <div class="lbox-top"><span class="lbox-range">${ranges[idx] || ""}</span><span class="lbox-dot"></span></div>
      <div class="lbox-cnt">${b.total}</div>
      <div class="lbox-sub">${d.boxNames[idx]}</div>
      ${b.due > 0 ? `<span class="lbox-due">${d.dueShort(b.due)}</span>` : `<span class="lbox-due" style="opacity:.48;">${b.pct}${pctSign}</span>`}
      <div class="lbox-bar"><div class="lbox-fill" style="width:${Math.min(100, b.pct)}%"></div></div>
    `;
    card.addEventListener("click", () => {
      selectedBoxFilter = (selectedBoxFilter === b.box) ? 0 : b.box;
      if (selectedBoxFilter > 0 && selectedStatusFilter === "suspended") selectedStatusFilter = "all";
      renderLeitnerSchematic(lastSchematic);
      loadCards();
    });
    grid.appendChild(card);
  });

  const chipKeys = [
    ["all", s.total || 0],
    ["due", s.due || 0],
    ["at_risk", s.at_risk || 0],
    ["leech", s.leeches || 0],
    ["new", s.new_cards || 0],
    ["mastered", s.mastered || 0],
    ["suspended", s.suspended || 0]
  ];
  const chipsEl = document.getElementById("statusChips");
  chipsEl.innerHTML = "";
  chipKeys.forEach(([key, cnt]) => {
    const btn = document.createElement("button");
    btn.className = "fchip" + (selectedStatusFilter === key ? " active" : "");
    btn.textContent = `${d.chips[key]} (${cnt})`;
    btn.addEventListener("click", () => {
      selectedStatusFilter = key;
      if (key === "suspended") selectedBoxFilter = 0;
      renderLeitnerSchematic(lastSchematic);
      loadCards();
    });
    chipsEl.appendChild(btn);
  });
}

function buildSparklineSvg(pts, color) {
  if (!pts || pts.length < 2) return "";
  const w = 42, h = 15;
  const poly = pts.map(([x, y]) => `${(x * w).toFixed(1)},${(h - y * (h - 2) - 1).toFixed(1)}`).join(" ");
  return `<svg class="spark-svg" viewBox="0 0 ${w} ${h}" title="Memory Curve"><polyline fill="none" stroke="${color}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" points="${poly}"/></svg>`;
}

function formatDueText(dueInSec, isDue) {
  const d = I18N[currentLang];
  if (isDue || dueInSec <= 0) return d.dueNow;
  if (dueInSec < 86400) return d.inHrs(Math.max(1, Math.round(dueInSec / 3600)));
  return d.inDays(Math.max(1, Math.round(dueInSec / 86400)));
}

function formatStabilityText(s) {
  const d = I18N[currentLang];
  if (!s || s <= 0) return d.stabZero;
  if (s >= 60) return d.stabMonths((s / 30).toFixed(1));
  return d.stabDays(s < 10 ? s.toFixed(1) : Math.round(s));
}

async function playSpeech(text, lang, force = false, isSentence = false) {
  stopActiveAudio();
  const res = await window.pywebview.api.speak(text, lang, !!force, !!isSentence);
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
  if (word) await playSpeech(word, document.getElementById("frontLang").value, false, false);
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
  const q = document.getElementById("inpSearch").value || "";
  const deck = document.getElementById("filterDeck").value || "";
  const cards = await window.pywebview.api.list_cards(q, deck, selectedBoxFilter, selectedStatusFilter);
  const box = document.getElementById("cardList");
  box.innerHTML = "";
  const d = I18N[currentLang];
  const boxColors = ["#ef4444", "#f59e0b", "#eab308", "#10b981", "#0ea5e9", "#8b5cf6"];
  const extraLang = document.getElementById("extraLang").value || "de";
  const pctSign = currentLang === "fa" ? "٪" : "%";

  cards.forEach(c => {
    const bIdx = Math.max(1, Math.min(6, c.box || 1));
    const bColor = boxColors[bIdx - 1];
    const item = document.createElement("div");
    item.className = "word-item" + (c.is_suspended ? " suspended" : "");

    const top = document.createElement("div"); top.className = "word-top";
    const info = document.createElement("div"); info.style.cssText = "flex:1;min-width:0;";

    const wfRow = document.createElement("div"); wfRow.className = "word-line-voice";
    const wf = document.createElement("span"); wf.className = "word-front"; wf.textContent = c.front;
    const bSpkW = document.createElement("button"); bSpkW.className = "mini-spk"; bSpkW.innerHTML = SPK_SVG; bSpkW.title = d.listen;
    bSpkW.addEventListener("click", () => playSpeech(c.front, c.front_lang || "en", false, false));
    wfRow.appendChild(wf); wfRow.appendChild(bSpkW); info.appendChild(wfRow);

    const wb = document.createElement("div"); wb.className = "word-back"; wb.textContent = c.back; info.appendChild(wb);

    if (c.extra) {
      const weRow = document.createElement("div"); weRow.className = "word-extra word-line-voice";
      const sp = document.createElement("span"); sp.textContent = c.extra;
      const bSpk3 = document.createElement("button"); bSpk3.className = "mini-spk"; bSpk3.innerHTML = SPK_SVG; bSpk3.title = d.extraLbl;
      bSpk3.addEventListener("click", () => playSpeech(c.extra, extraLang, false, false));
      weRow.appendChild(sp); weRow.appendChild(bSpk3); info.appendChild(weRow);
    }
    if (c.synonyms) {
      const ws = document.createElement("div"); ws.className = "word-extra"; ws.textContent = "≈ " + c.synonyms;
      info.appendChild(ws);
    }
    if (c.example) {
      const exRow = document.createElement("div"); exRow.className = "word-extra word-line-voice";
      const sp = document.createElement("span"); sp.textContent = "“" + c.example + "”";
      const bSpkEx = document.createElement("button"); bSpkEx.className = "mini-spk"; bSpkEx.innerHTML = SPK_SVG; bSpkEx.title = d.listen;
      bSpkEx.addEventListener("click", () => playSpeech(c.example, c.front_lang || "en", false, true));
      exRow.appendChild(sp); exRow.appendChild(bSpkEx); info.appendChild(exRow);
    }

    const deckBadge = document.createElement("span"); deckBadge.className = "lang-chip";
    deckBadge.style.marginInlineStart = "0";
    const fullTag = `${c.tag || "General"} · ${c.front_lang || "en"}→${c.back_lang || "fa"}`;
    deckBadge.textContent = fullTag;
    deckBadge.title = fullTag;
    top.appendChild(info); top.appendChild(deckBadge);
    item.appendChild(top);

    const memBar = document.createElement("div"); memBar.className = "word-mem-bar";
    const badges = document.createElement("div"); badges.className = "mem-badges";
    const rTxt = c.stability > 0 ? `${c.retrievability_pct}${pctSign}` : "--";
    badges.innerHTML = `
      <span class="mbadge box-pill" style="background:${bColor};">${d.boxBadge(bIdx, formatStabilityText(c.stability))}</span>
      <span class="mbadge${c.is_at_risk ? " risk-pill" : ""}">${d.recallLbl(rTxt)}</span>
      <span class="mbadge">${d.diffLbl(Number(c.difficulty || 5).toFixed(1))}</span>
      <span class="mbadge">${formatDueText(c.due_in_sec, c.is_due)}</span>
      ${c.is_leech ? `<span class="mbadge leech-pill">${d.leechTag} (${c.lapses})</span>` : ""}
      ${buildSparklineSvg(c.curve_points, bColor)}
    `;

    const mActs = document.createElement("div"); mActs.className = "mem-actions";
    const bDn = document.createElement("button"); bDn.className = "mact"; bDn.textContent = "-1";
    bDn.disabled = bIdx <= 1; bDn.addEventListener("click", () => adjustBox(c.id, -1));
    const bUp = document.createElement("button"); bUp.className = "mact"; bUp.textContent = "+1";
    bUp.disabled = bIdx >= 6; bUp.addEventListener("click", () => adjustBox(c.id, 1));
    const bArc = document.createElement("button"); bArc.className = "mact"; bArc.textContent = c.is_suspended ? d.actRestore : d.actArchive;
    bArc.addEventListener("click", () => toggleSuspendCard(c.id, !c.is_suspended));
    const bRst = document.createElement("button"); bRst.className = "mact"; bRst.textContent = d.actReset;
    bRst.addEventListener("click", () => resetOneCard(c.id));
    const bDel = document.createElement("button"); bDel.className = "mact del"; bDel.textContent = "✕";
    bDel.addEventListener("click", () => delCard(c.id));

    mActs.appendChild(bDn); mActs.appendChild(bUp); mActs.appendChild(bArc); mActs.appendChild(bRst); mActs.appendChild(bDel);
    memBar.appendChild(badges); memBar.appendChild(mActs);
    item.appendChild(memBar);
    box.appendChild(item);
  });
}

async function adjustBox(id, delta) {
  const res = await window.pywebview.api.manual_adjust_card_box(id, delta);
  if (res && res.ok) toast(I18N[currentLang].manualMoved(res.box));
  refreshAll();
  refreshListAndLeitner();
}
async function resetOneCard(id) {
  await window.pywebview.api.reset_single_card(id);
  toast(I18N[currentLang].cardResetMsg);
  refreshAll();
  refreshListAndLeitner();
}
async function toggleSuspendCard(id, susp) {
  await window.pywebview.api.set_card_suspended(id, susp);
  refreshAll();
  refreshListAndLeitner();
}
async function delCard(id) { await window.pywebview.api.delete_card(id); refreshListAndLeitner(); refreshAll(); }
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
  --pill-bg: rgba(255, 255, 255, 0.88);
  --pill-txt: #5e3ea3;
  --word-txt: #261b40;
  --word-rtl: #7b2d5b;
  --sub-txt: #7e3d6b;
  --hint-txt: #755b99;
  --ex-bg: rgba(255, 255, 255, 0.76);
  --ex-txt: #4a3c6b;
  --warn-bg: rgba(245, 158, 11, 0.16);
  --warn-border: rgba(245, 158, 11, 0.48);
  --confirm-bg: #faf8ff;
}
[data-theme="dark"] {
  --win-bg: #141026;
  --face-bg:
    radial-gradient(circle at 14% 16%, rgba(168, 85, 247, 0.30) 0%, transparent 55%),
    radial-gradient(circle at 86% 84%, rgba(45, 212, 191, 0.22) 0%, transparent 55%),
    radial-gradient(circle at 84% 14%, rgba(236, 72, 153, 0.25) 0%, transparent 54%),
    #141026;
  --face-border: rgba(196, 181, 253, 0.26);
  --pill-bg: rgba(34, 28, 62, 0.90);
  --pill-txt: #d8c8ff;
  --word-txt: #f8f6ff;
  --word-rtl: #f9a8d4;
  --sub-txt: #fbcfe8;
  --hint-txt: #c4b5fd;
  --ex-bg: rgba(30, 24, 56, 0.84);
  --ex-txt: #e9d5ff;
  --warn-bg: rgba(245, 158, 11, 0.20);
  --warn-border: rgba(251, 191, 36, 0.48);
  --confirm-bg: #141026;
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
.ico-xs { width: 11px; height: 11px; display: block; }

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
.head-left { display: flex; align-items: center; gap: 5px; min-width: 0; }
.drag-grip { color: var(--hint-txt); opacity: 0.65; flex-shrink: 0; display: flex; align-items: center; }

.pill-tag {
  background: var(--pill-bg);
  border: 1px solid var(--face-border);
  color: var(--pill-txt); font-size: 11px; font-weight: 800;
  padding: 3.5px 9px; border-radius: 999px; max-width: 145px;
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}
.box-chip {
  font-size: 10px; font-weight: 800; color: #fff;
  padding: 2.5px 7px; border-radius: 999px; flex-shrink: 0;
}
.icon-row { display: flex; gap: 4.5px; flex-shrink: 0; }
.icon-btn {
  border: 1px solid transparent; border-radius: 999px; width: 27px; height: 27px;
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
  padding: 6px 18px; text-align: center; cursor: pointer;
  overflow-y: auto;
}
.word-main { font-size: 25px; font-weight: 800; color: var(--word-txt); line-height: 1.3; word-break: break-word; }
.word-main.rtl-word {
  font-family: 'YekanBakhFull', 'YekanBakhFA', 'Yekan Bakh', Tahoma, sans-serif;
  direction: rtl; font-size: 27px; font-weight: 800; color: var(--word-rtl);
}
body.expanded .word-main { font-size: 36px; }
body.expanded .word-main.rtl-word { font-size: 38px; }

.meta-row { display: flex; flex-wrap: wrap; gap: 5px; justify-content: center; margin-top: 8px; }
.meta-pill {
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 11.4px; font-weight: 700; color: var(--pill-txt);
  background: var(--pill-bg); border: 1px solid var(--face-border);
  padding: 3px 9px; border-radius: 999px;
}
body.expanded .meta-pill { font-size: 14px; padding: 4.5px 12px; }

.meta-example {
  margin-top: 7px; font-size: 11.8px; font-weight: 600; color: var(--ex-txt);
  background: var(--ex-bg); border: 1px solid var(--face-border);
  padding: 5.5px 10px; border-radius: 11px; max-width: 100%; line-height: 1.45;
  display: inline-flex; align-items: center; gap: 7px; text-align: start;
}
body.expanded .meta-example { font-size: 15px; padding: 8px 14px; }

.inline-spk {
  border: none; width: 22px; height: 22px; border-radius: 999px; flex-shrink: 0;
  background: rgba(124, 92, 230, 0.16); color: var(--pill-txt);
  display: inline-grid; place-items: center; cursor: pointer; transition: 0.15s;
}
.inline-spk:hover { background: #7c5ce6; color: #fff; }

.mem-strip {
  display: none; margin-top: 8px; font-size: 11px; font-weight: 700; color: var(--hint-txt);
  background: var(--pill-bg); border: 1px solid var(--face-border);
  padding: 3px 10px; border-radius: 999px;
}
body.expanded .mem-strip { display: inline-block; }

.hint-tap { margin-bottom: 13px; font-size: 11.6px; font-weight: 700; color: var(--hint-txt); text-align: center; cursor: pointer; padding: 0 12px; }
body.expanded .hint-tap { font-size: 13.5px; }

.back-footer { padding: 4px 13px 12px; text-align: center; }
.cute-msg { font-size: 12px; font-weight: 800; color: var(--sub-txt); margin-bottom: 7px; min-height: 17px; }
body.expanded .cute-msg { font-size: 14px; }
.rate-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; }
.rate-btn {
  border: none; border-radius: 12px; padding: 8px 4px;
  font-size: 12.2px; font-weight: 800; cursor: pointer; transition: 0.16s;
  box-shadow: 0 3px 9px rgba(80, 60, 120, 0.09);
}
body.expanded .rate-btn { padding: 11px 6px; font-size: 14px; }
.rate-btn:disabled { opacity: 0.42; cursor: not-allowed; transform: none !important; }
.rate-btn:not(:disabled):hover { transform: translateY(-1.5px); filter: brightness(0.98); }

.r-again { background: #ffe0ea; color: #9c2f53; }
.r-hard  { background: #fff0d4; color: #945d14; }
.r-good  { background: #e8e4ff; color: #4a3b96; }
.r-easy  { background: #daf7ec; color: #1d6e52; }

.confirm-overlay {
  position: absolute; inset: 0; border-radius: 14px; z-index: 30;
  background: var(--confirm-bg);
  border: 1px solid var(--face-border);
  display: none; flex-direction: column; align-items: center; justify-content: center;
  padding: 22px; text-align: center;
}
.confirm-overlay.open { display: flex; }
.confirm-title { font-size: 15px; font-weight: 800; color: var(--word-txt); margin-bottom: 8px; }
.confirm-msg { font-size: 12.2px; font-weight: 600; color: var(--hint-txt); line-height: 1.6; margin-bottom: 16px; max-width: 350px; }
.confirm-btns { display: flex; gap: 8px; width: 100%; justify-content: center; flex-wrap: wrap; }
.c-btn { border: none; border-radius: 11px; padding: 8.5px 14px; font-size: 12.2px; font-weight: 800; cursor: pointer; }
.c-exit { background: #e11d48; color: #fff; }
.c-pause { background: #7c5ce6; color: #fff; }
.c-cancel { background: var(--pill-bg); color: var(--word-txt); border: 1px solid var(--face-border); }
</style>
</head>
<body>
  <div class="stage" id="stage">
    <div class="scene">
      <div class="card-3d" id="card3d">

        <!-- FRONT FACE -->
        <div class="face face-front">
          <div class="card-head" onmousedown="beginHeaderDrag(event)" ondblclick="toggleExpand(event)">
            <div class="head-left">
              <span class="drag-grip" title="Drag card">
                <svg class="ico" viewBox="0 0 24 24" fill="currentColor"><circle cx="9" cy="6" r="1.6"/><circle cx="15" cy="6" r="1.6"/><circle cx="9" cy="12" r="1.6"/><circle cx="15" cy="12" r="1.6"/><circle cx="9" cy="18" r="1.6"/><circle cx="15" cy="18" r="1.6"/></svg>
              </span>
              <span class="pill-tag" id="tagFront">FlipPop</span>
              <span class="box-chip" id="boxChipF" style="background:#7c5ce6;">Box 1</span>
            </div>
            <div class="icon-row">
              <button class="icon-btn nav-btn" id="btnPrevF" style="display:none;" onclick="goPrev(event)" title="Previous">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>
              </button>
              <button class="icon-btn nav-btn" id="btnNextF" style="display:none;" onclick="goNext(event)" title="Next">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>
              </button>
              <button class="icon-btn" onclick="speakTargetWord(event)" title="Pronounce Word">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
              </button>
              <button class="icon-btn" onclick="toggleExpand(event)" title="Expand / Compact (Double-Click)">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 3 21 3 21 9"/><polyline points="9 21 3 21 3 15"/><line x1="21" y1="3" x2="14" y2="10"/><line x1="3" y1="21" x2="10" y2="14"/></svg>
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
          <div class="card-center" onmousedown="beginBodyDrag(event)" onclick="handleCenterClick(event)" ondblclick="handleCenterDblClick(event)">
            <div class="word-main" id="frontWord"></div>
            <div class="mem-strip" id="memStripF"></div>
          </div>
          <div class="hint-tap" id="tapHint" onclick="handleCenterClick(event)">Tap card to reveal meaning</div>
        </div>

        <!-- BACK FACE -->
        <div class="face face-back">
          <div class="card-head" onmousedown="beginHeaderDrag(event)" ondblclick="toggleExpand(event)">
            <div class="head-left">
              <span class="drag-grip" title="Drag card">
                <svg class="ico" viewBox="0 0 24 24" fill="currentColor"><circle cx="9" cy="6" r="1.6"/><circle cx="15" cy="6" r="1.6"/><circle cx="9" cy="12" r="1.6"/><circle cx="15" cy="12" r="1.6"/><circle cx="9" cy="18" r="1.6"/><circle cx="15" cy="18" r="1.6"/></svg>
              </span>
              <span class="pill-tag" id="tagBack">Meaning</span>
              <span class="box-chip" id="boxChipB" style="background:#7c5ce6;">Box 1</span>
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
              <button class="icon-btn" onclick="speakTargetWord(event)" title="Pronounce Word">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
              </button>
              <button class="icon-btn" onclick="toggleExpand(event)" title="Expand / Compact (Double-Click)">
                <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 3 21 3 21 9"/><polyline points="9 21 3 21 3 15"/><line x1="21" y1="3" x2="14" y2="10"/><line x1="3" y1="21" x2="10" y2="14"/></svg>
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
          <div class="card-center" onmousedown="beginBodyDrag(event)" onclick="handleCenterClick(event)" ondblclick="handleCenterDblClick(event)">
            <div class="word-main" id="backWord"></div>
            <div class="meta-row" id="metaRow"></div>
            <div class="meta-example" id="exampleBox" style="display:none;"></div>
            <div class="mem-strip" id="memStripB"></div>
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

      <!-- Close & Stop Scheduler Confirmation (Opaque, Bidi-Safe) -->
      <div class="confirm-overlay" id="confirmOverlay">
        <div class="confirm-title" id="confTitle">Stop FlipPop Scheduler?</div>
        <div class="confirm-msg" id="confMsg"></div>
        <div class="confirm-btns">
          <button class="c-btn c-pause" id="confPause" onclick="confirmPauseOnly()">Pause Only</button>
          <button class="c-btn c-exit" id="confYes" onclick="confirmStopAndExit()">Stop & Exit</button>
          <button class="c-btn c-cancel" id="confNo" onclick="cancelCloseConfirm()">Cancel</button>
        </div>
      </div>
    </div>
  </div>

<script>
const RTL_LANGS = new Set(["fa", "ar", "ur", "he"]);
const BOX_COLORS = ["#ef4444", "#f59e0b", "#eab308", "#10b981", "#0ea5e9", "#8b5cf6"];
const SPK_XS = `<svg class="ico-xs" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>`;

const PROMPTS = {
  en: ["How well did you remember this?", "Easy or tricky this time?", "Did you recall it clearly?", "Rate your recall below:"],
  de: ["Wie gut konntest du dich erinnern?", "Leicht oder noch etwas knifflig?", "Hast du es sicher gewusst?", "Bewerte deine Erinnerung:"],
  fa: ["این یکی تو ذهنت مونده بود؟", "آسون بود یا هنوز تمرین می‌خواد؟", "چقدر راحت یادت اومد؟", "به یادآوریت چه امتیازی می‌دی؟"]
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
    boxShort: (b) => `Box ${b}`,
    memLine: (b, s, r, d) => `Box ${b} · Memory: ${s} · Recall: ${r} · Diff: ${d}`,
    stabZero: "New", stabD: (v) => `${v}d`, stabM: (v) => `${v}m`,
    tapToMeaning: "Tap to flip • Double-click to resize",
    tapToWord: "Tap for word • Double-click to resize",
    waitWord: (s) => `Focus on this word... (${s}s)`,
    allDone: "All due cards done.",
    voiceWarn: "Voice language doesn't match card text.",
    fixAccent: "Fix Accent",
    confTitleHtml: `Pause or exit <bdi>FlipPop</bdi>?`,
    confMsg: "Your memory boxes and order stay completely saved and resume when Windows starts.",
    confPause: "Pause Only", confYes: "Exit App", confNo: "Cancel"
  },
  de: {
    wordTag: "Wort", meaningTag: "Bedeutung",
    boxShort: (b) => `Box ${b}`,
    memLine: (b, s, r, d) => `Box ${b} · Dauer: ${s} · Abruf: ${r} · Schwer: ${d}`,
    stabZero: "Neu", stabD: (v) => `${v}T`, stabM: (v) => `${v}M`,
    tapToMeaning: "Tippen zum Wenden • Doppelklick zum Vergrößern",
    tapToWord: "Tippen für Wort • Doppelklick zum Vergrößern",
    waitWord: (s) => `Kurz einprägen... (${s} Sek.)`,
    allDone: "Alle fälligen Karten erledigt.",
    voiceWarn: "Sprachakzent passt nicht zum Kartentext.",
    fixAccent: "Korrigieren",
    confTitleHtml: `<bdi>FlipPop</bdi> pausieren oder beenden?`,
    confMsg: "Deine Lernboxen und dein Fortschritt bleiben vollständig erhalten und starten nach Neustart automatisch.",
    confPause: "Nur pausieren", confYes: "Beenden", confNo: "Abbrechen"
  },
  fa: {
    wordTag: "کلمه", meaningTag: "معنی",
    boxShort: (b) => `جعبه ${b}`,
    memLine: (b, s, r, d) => `جعبه ${b} · ماندگاری: ${s} · یادآوری: ${r} · سختی: ${d}`,
    stabZero: "تازه", stabD: (v) => `${v} روز`, stabM: (v) => `${v} ماه`,
    tapToMeaning: "برای دیدن معنی بزن • دابل‌کلیک برای بزرگ‌نمایی",
    tapToWord: "برای دیدن کلمه بزن • دابل‌کلیک برای بزرگ‌نمایی",
    waitWord: (s) => `یه لحظه روی کلمه تمرکز کن... (${s} ثانیه)`,
    allDone: "همه کارت‌های الان تموم شدن.",
    voiceWarn: "زبان ویس با متن کارت همخوانی ندارد.",
    fixAccent: "اصلاح لهجه",
    confTitleHtml: `توقف یا خروج از <bdi>FlipPop</bdi>؟`,
    confMsg: "ترتیب جعبه‌های لایتنر و پیشرفت حافظه‌تان کاملاً محفوظ می‌ماند و با روشن شدن مجدد ویندوز ادامه می‌یابد.",
    confPause: "توقف موقت", confYes: "خروج کامل", confNo: "انصراف"
  }
};

let currentCard = null;
let uiLang = "en";
let readSec = 3;
let autoHide = true;
let thirdLangEnabled = false;
let extraLang = "de";
let showBackFirst = false;
let voiceMismatch = false;
let canPrev = false;
let isExpanded = false;
let timerHandle = null;
let countdownLeft = 0;
let wordTimerCompleted = false;
let isFlipped = false;
let isRated = false;
let promptIdx = 0;
let cardLoadedAt = 0;
let activeAudio = null;

let bodyDragPending = false;
let bodyDragStart = { x: 0, y: 0 };
let suppressNextFlip = false;
let clickTimer = null;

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
    clearTimeout(clickTimer);
    if (window.pywebview && window.pywebview.api) {
      window.pywebview.api.start_popup_drag();
    }
  }
});

window.addEventListener("mouseup", () => {
  bodyDragPending = false;
});

function handleCenterClick(ev) {
  if (ev && ev.target.closest("button")) return;
  if (suppressNextFlip) {
    suppressNextFlip = false;
    return;
  }
  clearTimeout(clickTimer);
  clickTimer = setTimeout(() => { flipCard(); }, 205);
}

function handleCenterDblClick(ev) {
  if (ev && ev.target.closest("button")) return;
  clearTimeout(clickTimer);
  toggleExpand(ev);
}

async function toggleExpand(ev) {
  if (ev) ev.stopPropagation();
  if (!window.pywebview || !window.pywebview.api) return;
  const res = await window.pywebview.api.toggle_popup_expand();
  if (res && typeof res.expanded === "boolean") {
    isExpanded = res.expanded;
    document.body.classList.toggle("expanded", isExpanded);
  }
}

function setRatingButtonsEnabled(enabled) {
  for (let i = 1; i <= 4; i++) {
    document.getElementById("btn" + i).disabled = !enabled;
  }
}

function updateCountdownVisual() {
  const t = TEXTS[uiLang];
  const tapEl = document.getElementById("tapHint");
  const msgEl = document.getElementById("cuteMsg");

  if (!showBackFirst) {
    if (!wordTimerCompleted && countdownLeft > 0) {
      tapEl.textContent = t.waitWord(countdownLeft);
      msgEl.textContent = t.waitWord(countdownLeft);
      setRatingButtonsEnabled(false);
    } else {
      tapEl.textContent = t.tapToMeaning;
      if (!isRated) {
        const list = PROMPTS[uiLang];
        msgEl.textContent = list[promptIdx % list.length];
        setRatingButtonsEnabled(true);
      }
    }
  } else {
    tapEl.textContent = t.tapToWord;
    if (!isFlipped) {
      setRatingButtonsEnabled(false);
    } else if (!wordTimerCompleted && countdownLeft > 0) {
      msgEl.textContent = t.waitWord(countdownLeft);
      setRatingButtonsEnabled(false);
    } else if (!isRated) {
      const list = PROMPTS[uiLang];
      msgEl.textContent = list[promptIdx % list.length];
      setRatingButtonsEnabled(true);
    }
  }
}

function startWordReadCountdown() {
  clearInterval(timerHandle);
  wordTimerCompleted = false;
  countdownLeft = readSec;
  updateCountdownVisual();
  timerHandle = setInterval(() => {
    countdownLeft--;
    if (countdownLeft <= 0) {
      clearInterval(timerHandle);
      countdownLeft = 0;
      wordTimerCompleted = true;
    }
    updateCountdownVisual();
  }, 1000);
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

  const boxNum = Math.max(1, Math.min(6, currentCard.box || 1));
  const bColor = BOX_COLORS[boxNum - 1];
  ["boxChipF", "boxChipB"].forEach(id => {
    const el = document.getElementById(id);
    el.textContent = t.boxShort(boxNum);
    el.style.background = bColor;
  });

  const sVal = Number(currentCard.stability || 0);
  const sLabel = sVal <= 0 ? t.stabZero : (sVal >= 60 ? t.stabM((sVal / 30).toFixed(1)) : t.stabD(sVal < 10 ? sVal.toFixed(1) : Math.round(sVal)));
  const pctSign = uiLang === "fa" ? "٪" : "%";
  const rLabel = sVal > 0 ? `${currentCard.retrievability_pct || 0}${pctSign}` : "--";
  const memText = t.memLine(boxNum, sLabel, rLabel, Number(currentCard.difficulty || 5).toFixed(1));
  ["memStripF", "memStripB"].forEach(id => {
    const el = document.getElementById(id);
    el.textContent = memText;
    el.style.direction = uiLang === "fa" ? "rtl" : "ltr";
  });

  const fw = document.getElementById("frontWord");
  fw.innerHTML = "";
  const fb = document.createElement("b"); fb.textContent = fText; fw.appendChild(fb);
  fw.className = "word-main" + (RTL_LANGS.has(fLang) ? " rtl-word" : "");

  const bw = document.getElementById("backWord");
  bw.innerHTML = "";
  const bb = document.createElement("b"); bb.textContent = bText; bw.appendChild(bb);
  bw.className = "word-main" + (RTL_LANGS.has(bLang) ? " rtl-word" : "");

  const metaRow = document.getElementById("metaRow");
  metaRow.innerHTML = "";
  if (thirdLangEnabled && currentCard.extra) {
    const pill = document.createElement("span"); pill.className = "meta-pill";
    const tx = document.createElement("span"); tx.textContent = currentCard.extra;
    const spk = document.createElement("button"); spk.className = "inline-spk"; spk.innerHTML = SPK_XS; spk.title = "Pronounce 3rd language";
    spk.addEventListener("click", (e) => speakCustom(e, currentCard.extra, extraLang, false));
    pill.appendChild(tx); pill.appendChild(spk); metaRow.appendChild(pill);
  }
  if (currentCard.synonyms) {
    const pill = document.createElement("span"); pill.className = "meta-pill";
    const tx = document.createElement("span"); tx.textContent = "≈ " + currentCard.synonyms;
    const spk = document.createElement("button"); spk.className = "inline-spk"; spk.innerHTML = SPK_XS; spk.title = "Pronounce synonyms";
    spk.addEventListener("click", (e) => speakCustom(e, currentCard.synonyms, currentCard.front_lang || "en", false));
    pill.appendChild(tx); pill.appendChild(spk); metaRow.appendChild(pill);
  }

  const exBox = document.getElementById("exampleBox");
  exBox.innerHTML = "";
  if (currentCard.example) {
    const sp = document.createElement("span"); sp.textContent = "“" + currentCard.example + "”";
    const spk = document.createElement("button"); spk.className = "inline-spk"; spk.innerHTML = SPK_XS; spk.title = "Pronounce example sentence";
    spk.addEventListener("click", (e) => speakCustom(e, currentCard.example, currentCard.front_lang || "en", true));
    exBox.appendChild(sp); exBox.appendChild(spk);
    exBox.style.display = "inline-flex";
  } else {
    exBox.style.display = "none";
  }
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
  document.body.classList.toggle("expanded", isExpanded);
  const showNav = !autoHide ? "grid" : "none";
  ["btnPrevF", "btnNextF", "btnPrevB", "btnNextB"].forEach(id => {
    document.getElementById(id).style.display = showNav;
  });
  ["btnPrevF", "btnPrevB"].forEach(id => { document.getElementById(id).disabled = !canPrev; });

  const t = TEXTS[uiLang];
  document.getElementById("confTitle").innerHTML = t.confTitleHtml;
  document.getElementById("confMsg").textContent = t.confMsg;
  document.getElementById("confPause").textContent = t.confPause;
  document.getElementById("confYes").textContent = t.confYes;
  document.getElementById("confNo").textContent = t.confNo;
  document.getElementById("confirmOverlay").style.direction = uiLang === "fa" ? "rtl" : "ltr";

  const labels = BTNS[uiLang];
  const grid = document.getElementById("rateGrid");
  grid.style.direction = uiLang === "fa" ? "rtl" : "ltr";
  for (let i = 1; i <= 4; i++) document.getElementById("btn" + i).textContent = labels[i - 1];

  renderCardSides();
  updateVoiceWarnUI(voiceMismatch);
  updateCountdownVisual();
}

window.applyLiveSettings = function(cfg) {
  if (!cfg) return;
  if (cfg.ui_lang && ["en", "de", "fa"].includes(cfg.ui_lang)) uiLang = cfg.ui_lang;
  if (cfg.theme) document.documentElement.setAttribute("data-theme", cfg.theme === "dark" ? "dark" : "light");
  if (cfg.read_sec) readSec = Math.max(1, parseInt(cfg.read_sec, 10));
  if (typeof cfg.auto_hide === "boolean") autoHide = cfg.auto_hide;
  if (typeof cfg.third_lang_enabled === "boolean") thirdLangEnabled = cfg.third_lang_enabled;
  if (cfg.extra_lang) extraLang = cfg.extra_lang;
  if (typeof cfg.expanded === "boolean") isExpanded = cfg.expanded;
  if (typeof cfg.can_prev === "boolean") canPrev = cfg.can_prev;
  if (cfg.card_order === "front_first") showBackFirst = false;
  else if (cfg.card_order === "back_first") showBackFirst = true;
  refreshControlsVisual();
};

window.loadCard = function(payload) {
  clearInterval(timerHandle);
  clearTimeout(clickTimer);
  stopActiveAudio();
  currentCard = payload.card;
  uiLang = ["en", "de", "fa"].includes(payload.ui_lang) ? payload.ui_lang : "en";
  document.documentElement.setAttribute("data-theme", payload.theme === "dark" ? "dark" : "light");
  readSec = Math.max(1, parseInt(payload.read_sec || 3, 10));
  autoHide = payload.auto_hide !== false;
  thirdLangEnabled = !!payload.third_lang_enabled;
  extraLang = payload.extra_lang || "de";
  showBackFirst = !!payload.show_back_first;
  voiceMismatch = !!payload.voice_mismatch;
  isExpanded = !!payload.expanded;
  canPrev = !!payload.can_prev;
  isFlipped = false;
  isRated = false;
  wordTimerCompleted = false;
  countdownLeft = 0;
  cardLoadedAt = Date.now();
  promptIdx = Math.floor(Math.random() * 4);

  document.getElementById("confirmOverlay").classList.remove("open");
  document.getElementById("card3d").classList.remove("flipped");
  document.getElementById("cuteMsg").textContent = "";
  setRatingButtonsEnabled(false);

  refreshControlsVisual();

  if (!showBackFirst) {
    startWordReadCountdown();
  }
};

function flipCard(ev) {
  if (ev) ev.stopPropagation();
  if (!currentCard || isRated) return;
  isFlipped = !isFlipped;
  document.getElementById("card3d").classList.toggle("flipped", isFlipped);

  if (isFlipped && showBackFirst && !wordTimerCompleted && countdownLeft === 0) {
    startWordReadCountdown();
  } else {
    updateCountdownVisual();
  }
}

async function speakCustom(ev, text, lang, isSentence) {
  if (ev) ev.stopPropagation();
  if (!text) return;
  stopActiveAudio();
  const res = await window.pywebview.api.speak(text, lang || "en", false, !!isSentence);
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

async function speakTargetWord(ev) {
  if (!currentCard) return;
  await speakCustom(ev, currentCard.front, currentCard.front_lang || "en", false);
}

async function fixCardAccent(ev) {
  if (ev) ev.stopPropagation();
  if (!currentCard) return;
  const res = await window.pywebview.api.auto_fix_voice_languages(currentCard.tag || "");
  if (res && res.fixed > 0) {
    voiceMismatch = false;
    updateVoiceWarnUI(false);
    setTimeout(() => speakTargetWord(), 220);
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

async function confirmPauseOnly() {
  stopActiveAudio();
  await window.pywebview.api.set_scheduler_paused(true);
  await window.pywebview.api.finish_popup();
}

function confirmStopAndExit() {
  stopActiveAudio();
  window.pywebview.api.quit_app();
}

async function rate(score) {
  if (!currentCard || isRated) return;
  isRated = true;
  clearInterval(timerHandle);
  setRatingButtonsEnabled(false);
  document.getElementById("cuteMsg").textContent = BYE[uiLang][score];
  const durMs = Math.max(0, Date.now() - (cardLoadedAt || Date.now()));
  const res = await window.pywebview.api.submit_review(currentCard.id, score, durMs);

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