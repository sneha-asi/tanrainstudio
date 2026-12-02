# HTML template

The shotlist is one self-contained HTML file: `shotlist/shotlist.html`. English UI, Chinese (or English) prompts, a copy button on every prompt, search and plan filters, printable.

**CSS and JS.** Use the CSS and JS at the end of this file; they implement every class and behaviour below (search, plan filter, copy buttons, print).

## Page structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Shotlist — Scenes {SCOPE}</title>
  <style>{HOUSE_CSS}</style>
</head>
<body>
<div class="container">
  <header class="top">
    <h1>Shotlist — <span>Scenes {SCOPE}</span></h1>
    <div class="sub">{FILM_TITLE} · Prepared for {NAME} · {N_SHOTS} shots across {N_SCENES} scenes · {N_PROMPTS} prompts · timed to the radio cut</div>
    <div class="stats">
      <div class="stat"><div class="v">{N_SCENES}</div><div class="l">scenes</div></div>
      <div class="stat"><div class="v">{N_SHOTS}</div><div class="l">shots</div></div>
      <div class="stat"><div class="v">{N_PROMPTS}</div><div class="l">prompts</div></div>
      <div class="stat"><div class="v">{TOTAL_RUNTIME}</div><div class="l">runtime</div></div>
    </div>
  </header>

  <div class="toolbar">
    <input type="text" id="search" placeholder="Search text, dialogue, locations...">
    <select id="planFilter">
      <option value="">All plans</option>
      {PLAN_OPTIONS}
    </select>
    <button onclick="window.print()">Print / PDF</button>
    <button class="clear" onclick="resetFilters()">Reset</button>
  </div>

  <div class="toc">
    <div class="toc-row"><span class="toc-label">Scenes</span>{TOC_LINKS}</div>
  </div>

  {SCENE_BLOCKS}

  <div class="empty-state" id="emptyState" style="display:none;">Nothing found. Try resetting the filters.</div>
</div>
<script>{HOUSE_JS}</script>
</body>
</html>
```

`{TOC_LINKS}`: one `<a href="#sc{N}">{N}</a>` per scene. `{PLAN_OPTIONS}`: one option per plan code actually used ([plan-types.md](../references/plan-types.md)).

## Scene block

```html
<section class="scene pal-red" id="sc{N}">
  <div class="scene-head">
    <div class="scene-num-row"><span class="scene-num">SCENE {N}</span></div>
    <h2 class="scene-title">{INT_EXT_HEADER}</h2>
    <div class="scene-meta">
      <span><b>Location:</b> {LOCATION} · plate <code>{LOCATION_PLATE_FILE}</code></span>
      <span><b>Mood:</b> <i>{MOOD}</i></span>
      <span><b>Cue:</b> {SCENE_START}–{SCENE_END} ({SCENE_DURATION})</span>
      <span class="shot-count">{N_SHOTS} shots</span>
    </div>
  </div>
  <div class="table-wrap">
    <table class="shotlist">
      <colgroup>
        <col style="width:72px"><col style="width:130px"><col style="width:130px"><col style="width:auto"><col style="width:28%"><col style="width:36%">
      </colgroup>
      <thead>
        <tr><th>#</th><th>Plan</th><th>Camera</th><th>Action</th><th>Scene text</th><th>Prompt</th></tr>
      </thead>
      {PROMPT_GROUPS}
    </table>
  </div>
</section>
```

## Prompt group

Each prompt group is its own `<tbody>`, so filters show or hide a whole group without breaking the row-spanning cells. The first row carries the spanning Scene text and Prompt cells; the rest carry only the four left cells.

```html
<tbody class="group" data-scene="{N}">
  <tr data-plan="{PLAN_CODE}" data-beat="{BEAT_ID}">
    <td class="c-num">{SHOT_NUM}<span class="dur">{DURATION}s · {BEAT_ID}</span></td>
    <td class="c-plan"><span class="badge p-{PLAN_CLASS}">{PLAN_LABEL}</span></td>
    <td class="c-cam">{CAMERA_NOTE}</td>
    <td class="c-act">{ACTION_EN}<div class="plates">{PLATE_FILES}</div></td>
    <td class="c-script" rowspan="{GROUP_SIZE}"><div class="script-inner">{SCENE_TEXT_EN}</div></td>
    <td class="c-prompt" rowspan="{GROUP_SIZE}">{PROMPT_BLOCK}</td>
  </tr>
  <tr data-plan="{PLAN_CODE}" data-beat="{BEAT_ID}">
    <td class="c-num">{SHOT_NUM}<span class="dur">{DURATION}s · {BEAT_ID}</span></td>
    <td class="c-plan"><span class="badge p-{PLAN_CLASS}">{PLAN_LABEL}</span></td>
    <td class="c-cam">{CAMERA_NOTE}</td>
    <td class="c-act">{ACTION_EN}<div class="plates">{PLATE_FILES}</div></td>
  </tr>
</tbody>
```

## Prompt block

One per prompt group.

```html
<div class="prompt-head">
  <b>Prompt {N}</b> <span class="tag">[{TAG}]</span> <span class="tag">{PROMPT_DURATION}s</span>
  <button class="copy" onclick="copyPrompt(this)">Copy</button>
</div>
<div class="prompt-block">{PROMPT_TEXT}</div>
```

Escape `<`, `>` and `&` in the prompt text. `{TAG}` is the short bracketed shorthand ([prompt-density.md](../references/prompt-density.md)).

## CSS

```css
:root{--bg:#0f0f11;--panel:#18181b;--line:#2a2a2e;--text:#e4e4e7;--muted:#a1a1aa;--accent:#ef4444;--green:#22c55e}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:14px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
.container{max-width:1600px;margin:0 auto;padding:24px 16px}
.top h1{margin:0 0 4px;font-size:24px}.top h1 span{color:var(--muted);font-weight:500}.sub{color:var(--muted);margin-bottom:16px}
.stats{display:flex;gap:12px;flex-wrap:wrap}.stat{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:10px 16px}.stat .v{font-size:20px;font-weight:700}.stat .l{color:var(--muted);font-size:12px}
.toolbar{position:sticky;top:0;z-index:5;display:flex;gap:8px;flex-wrap:wrap;background:var(--bg);padding:12px 0;margin:16px 0;border-bottom:1px solid var(--line)}
.toolbar input,.toolbar select,.toolbar button{background:var(--panel);color:var(--text);border:1px solid var(--line);border-radius:6px;padding:8px 10px;font:inherit}.toolbar input{flex:1;min-width:200px}.toolbar button{cursor:pointer}
.toc{margin-bottom:20px}.toc-label{color:var(--muted);margin-right:8px}.toc a{color:var(--text);margin-right:8px;text-decoration:none;border:1px solid var(--line);border-radius:4px;padding:2px 8px}
.scene{border:1px solid var(--line);border-radius:10px;margin-bottom:28px;overflow:hidden}.scene.pal-red{border-top:3px solid var(--accent)}
.scene-head{background:var(--panel);padding:14px 16px}.scene-num{color:var(--accent);font-weight:700;letter-spacing:.08em;font-size:12px}.scene-title{margin:4px 0;font-size:18px}
.scene-meta{display:flex;gap:16px;flex-wrap:wrap;color:var(--muted);font-size:13px}.scene-meta b{color:var(--text)}
.table-wrap{overflow-x:auto}table.shotlist{width:100%;border-collapse:collapse;min-width:1100px}
.shotlist th{text-align:left;font-size:12px;color:var(--muted);padding:8px;border-bottom:1px solid var(--line)}
.shotlist td{vertical-align:top;padding:8px;border-bottom:1px solid var(--line)}
.c-num{font-weight:700}.dur{display:block;font-weight:400;color:var(--muted);font-size:11px}.plates{color:var(--muted);font-size:11px;margin-top:4px;font-family:ui-monospace,monospace}
.badge{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:600;background:#3f3f46}
.p-ws{background:#1e3a8a}.p-ms{background:#14532d}.p-cu{background:#7c2d12}.p-ecu{background:#7f1d1d}.p-macro{background:#581c87}.p-pan{background:#134e4a}.p-os{background:#3f3f46}.p-vo{background:#713f12}.p-dis{background:#27272a}
.script-inner{white-space:pre-wrap;font-family:"Courier New",monospace;font-size:12px;max-height:480px;overflow:auto}
.prompt-head{display:flex;align-items:center;gap:8px;border-top:1px solid var(--line);margin-top:8px;padding-top:8px}.prompt-head:first-child{border-top:0;margin-top:0;padding-top:0}.prompt-head b{color:var(--green)}.tag{color:var(--muted);font-size:11px}
.copy{margin-left:auto;background:#27272a;border:1px solid #3f3f46;border-radius:4px;color:var(--muted);font-size:11px;padding:2px 8px;cursor:pointer}
.prompt-block{white-space:pre-wrap;font-size:11px;line-height:1.6;background:#111113;border:1px solid var(--line);border-radius:6px;padding:8px;margin-top:6px;max-height:520px;overflow:auto}
.empty-state{text-align:center;color:var(--muted);padding:40px}
@media print{.toolbar,.copy{display:none}body{background:#fff;color:#000}.prompt-block{max-height:none}.script-inner{max-height:none}}
```

## JS

```js
function copyPrompt(btn){
  const block = btn.closest('.c-prompt').querySelectorAll('.prompt-block');
  const head = btn.closest('.prompt-head');
  let target = head.nextElementSibling;
  while (target && !target.classList.contains('prompt-block')) target = target.nextElementSibling;
  const text = (target || block[0]).textContent;
  navigator.clipboard.writeText(text).then(() => { btn.textContent = 'Copied'; setTimeout(() => btn.textContent = 'Copy', 1200); });
}
function applyFilters(){
  const q = document.getElementById('search').value.trim().toLowerCase();
  const plan = document.getElementById('planFilter').value;
  let shown = 0;
  document.querySelectorAll('tbody.group').forEach(g => {
    const textHit = !q || g.textContent.toLowerCase().includes(q);
    const planHit = !plan || [...g.querySelectorAll('tr')].some(r => r.dataset.plan === plan);
    const visible = textHit && planHit;
    g.style.display = visible ? '' : 'none';
    if (visible) shown++;
  });
  document.querySelectorAll('section.scene').forEach(s => {
    const any = [...s.querySelectorAll('tbody.group')].some(g => g.style.display !== 'none');
    s.style.display = any ? '' : 'none';
  });
  document.getElementById('emptyState').style.display = shown ? 'none' : '';
}
function resetFilters(){
  document.getElementById('search').value = '';
  document.getElementById('planFilter').value = '';
  applyFilters();
}
document.getElementById('search').addEventListener('input', applyFilters);
document.getElementById('planFilter').addEventListener('change', applyFilters);
```
