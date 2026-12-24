(() => {
const REPO = "ut4-hub/ut4-map-sources";
const STATUS = {
  ported:    {label: "Ported",               color: "var(--ported)", cls: "done"},
  converted: {label: "Converted (unreleased)", color: "var(--conv)",  cls: "conv"},
  source:    {label: "Source in repo",       color: "var(--src)",    cls: "src"},
  todo:      {label: "Not started",          color: "var(--todo)",   cls: ""}
};
const ORDER = ["ported", "converted", "source", "todo"];
const PLAT = {linux: "Linux", mac: "macOS", win: "Windows"};
const PAGE = 120;
// UE 5.9 conversion status (docs/data/status-59.json); optional, the site works without it.
const S59 = {
  published: {label: "Published", cls: "p"},
  cooked:    {label: "Cooked",    cls: "k"},
  converted: {label: "Converted", cls: "c"},
  pending:   {label: "Pending",   cls: "w"},
  failed:    {label: "Failed",    cls: "f"}
};
const S59_ORDER = ["published", "cooked", "converted", "pending", "failed"];
const S59_PLAT = [["linux", "Linux"], ["win", "Windows"], ["mac", "Mac"]];
const VERSION_RE = /^(v?\d+[a-z]?|wip\d*|beta\d*[a-z]*|alpha\d*[a-z]*|stock|uc|cup|mmt|ut4|final|fix|test|team|xl|classic)+$/;
const nkey = s => String(s).toLowerCase().replace(/[^a-z0-9]/g, "");
const $ = id => document.getElementById(id);
const state = {q: "", gt: "", sort: "status", prev: false, status: new Set(), s59: new Set(), shown: PAGE};
let all = [], meta = {}, list = [], st59 = null, unmatched59 = [];

const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

function requestUrl(m) {
  const p = new URLSearchParams({
    template: "conversion-request.yml",
    labels: "conversion-request",
    title: "Convert: " + m.name,
    map_name: m.name,
    utcc_id: m.utcc ? String(m.utcc) : "",
    utcc_url: m.utcc ? "https://utcustomcontent.com/map/" + m.utcc : (m.stevelois_url || ""),
    gametype: (m.gametypes || []).join("/")
  });
  return `https://github.com/${REPO}/issues/new?` + p.toString();
}

// Per status entry: published beats the file's own "cooked" when any platform string starts with "published".
function s59State(e) {
  const pl = e.platforms || {};
  if (Object.values(pl).some(v => /^published/i.test(String(v)))) return "published";
  return S59[e.status] ? e.status : null;
}

// Attach status entries to catalog maps. Catalog names are base names ("FR-Cheops") while status keys
// can be pak/dir names ("FR-Cheops-v01"), so match like tools/build_catalog.py: normalized exact name
// or catalog "variants", else longest catalog-name prefix followed by a version-like suffix.
function match59(d) {
  all.forEach(m => { delete m.s59; });
  unmatched59 = [];
  if (!d || typeof d.maps !== "object" || !d.maps) return;
  const byKey = new Map();
  const add = (k, m) => { if (!byKey.has(k)) byKey.set(k, []); const a = byKey.get(k); if (!a.includes(m)) a.push(m); };
  all.forEach(m => { add(nkey(m.name), m); (m.variants || []).forEach(v => add(nkey(v), m)); });
  const prefixKeys = [...byKey.keys()].sort((a, b) => b.length - a.length);
  for (const [name, e] of Object.entries(d.maps)) {
    if (!e || typeof e !== "object") continue;
    const k = nkey(name);
    let targets = byKey.get(k);
    if (!targets) {
      const pk = prefixKeys.find(p => k.startsWith(p) && VERSION_RE.test(k.slice(p.length) || "x"));
      if (pk) targets = byKey.get(pk);
    }
    const state = s59State(e);
    if (!targets || !state) { if (!targets) unmatched59.push(name); continue; }
    targets.forEach(m => (m.s59 = m.s59 || []).push({name, e, state}));
  }
  all.forEach(m => {
    if (!m.s59) return;
    m.s59.sort((a, b) => S59_ORDER.indexOf(a.state) - S59_ORDER.indexOf(b.state));
    m.s59best = m.s59[0].state;
  });
}

function s59Html(m) {
  if (!m.s59) return {badge: "", detail: ""};
  const best = m.s59[0], b = S59[m.s59best];
  const tip = (m.s59best === "pending" || m.s59best === "failed") && best.e.reason ? ` title="${esc(best.e.reason)}" tabindex="0"` : "";
  const badge = `<span class="b59 b59-${b.cls}"${tip}>5.9 ${b.label}</span>`;
  const rows = m.s59.map(x => {
    const pl = x.e.platforms || {};
    const plats = S59_PLAT.map(([k, label]) => {
      const v = pl[k] != null ? pl[k] : (k === "win" ? pl.windows : undefined);
      const txt = v == null ? "not built" : String(v);
      const cls = /^published/i.test(txt) ? "ok" : v == null ? "none" : "mid";
      const nt = /not client-tested/i.test(txt) ? `<span class="nt">not client-tested</span>` : "";
      return `<li class="${cls}"><b>${label}</b> ${esc(txt.replace(/\s*\(not client-tested\)/i, ""))}${nt}</li>`;
    }).join("");
    const head = m.s59.length > 1 || x.name.toLowerCase() !== m.name.toLowerCase() ? `<div class="v59">${esc(x.name)} &middot; ${S59[x.state].label}</div>` : "";
    return `${head}<ul class="pl59">${plats}</ul>` +
      (x.e.reason ? `<div class="r59">${esc(x.e.reason)}</div>` : "") +
      (x.e.origin ? `<div class="r59">Origin: ${esc(x.e.origin)}</div>` : "");
  }).join("");
  return {badge, detail: `<details class="d59"><summary>UE 5.9: ${b.label}</summary>${rows}</details>`};
}

function card(m) {
  const s9 = s59Html(m);
  const st = STATUS[m.status];
  const gts = (m.gametypes || []).map(g => `<span class="gt">${esc(g)}</span>`).join("");
  const shot = m.preview
    ? `<img src="${encodeURI(m.preview)}" alt="Screenshot of ${esc(m.name)}" loading="lazy" decoding="async" width="480" height="320">`
    : `<div class="ph" role="img" aria-label="No preview available for ${esc(m.name)}">${esc((m.gametypes && m.gametypes[0]) || "UT4")}</div>`;
  let extra = "";
  if (m.downloads) {
    extra += `<div class="dl">` + Object.entries(m.downloads).map(([p, d]) =>
      `<a href="https://github.com/ut4-hub/ut4-install/releases/download/${d.tag}/${encodeURIComponent(d.asset)}" aria-label="Download ${esc(m.name)} for ${PLAT[p]}">${PLAT[p]} ${(d.size/1048576).toFixed(0)} MB</a>`).join("") + `</div>`;
  }
  if (m.verdict && m.status === "converted") {
    extra += `<div class="verdict v-${esc(m.verdict)}">Self-audit: ${esc(m.verdict)}</div>`;
  }
  if (m.mapsrc) {
    const o = m.mapsrc.origin === "uncooked-source" ? "from original source" : "reconstructed from the cooked pak";
    extra += `<div class="mapsrc">Source (mapsrc v${esc(String(m.mapsrc.version))}): ${o}` +
      (m.mapsrc.lossless ? ", round trip lossless" : "") +
      (m.mapsrc.oracle_score != null ? `, oracle ${esc(String(m.mapsrc.oracle_score))}` : "") + `</div>`;
  }
  const links = [];
  if (m.mapsrc) links.push(`<a href="https://github.com/${REPO}/tree/main/${m.mapsrc.path.split("/").map(encodeURIComponent).join("/")}">mapsrc</a>`);
  if (m.utcc) links.push(`<a href="https://utcustomcontent.com/map/${m.utcc}">UTCC #${m.utcc}</a>`);
  if (m.stevelois_url) links.push(`<a href="${esc(m.stevelois_url)}">stevelois.com</a>`);
  const act = (m.status === "todo" || (m.status === "converted"))
    ? `<a class="req" href="${esc(requestUrl(m))}" rel="noopener" aria-label="Request conversion of ${esc(m.name)}">${m.status === "todo" ? "Request conversion" : "Request release"}</a>` : "";
  return `<article class="card ${st.cls}" style="--c:${st.color}">
  <div class="shot">${shot}<span class="badge">${st.label}</span>${s9.badge}</div>
  <div class="body">
    <h2 class="name">${esc(m.name)}</h2>
    <div class="gts">${gts}</div>
    <div class="meta">${m.author ? "by " + esc(m.author) : "Author unknown"}${m.note ? " &middot; " + esc(m.note.slice(0, 90)) : ""}</div>
    ${extra}
    ${s9.detail}
    <div class="act">${act}<span class="meta">${links.join(" &middot; ")}</span></div>
  </div></article>`;
}

function apply() {
  const q = state.q.trim().toLowerCase();
  list = all.filter(m =>
    (!state.status.size || state.status.has(m.status)) &&
    (!state.s59.size || (m.s59best && state.s59.has(m.s59best))) &&
    (!state.gt || m.gametypes.includes(state.gt)) &&
    (!state.prev || m.preview) &&
    (!q || m.name.toLowerCase().includes(q) || (m.author || "").toLowerCase().includes(q)));
  if (state.sort === "status") list.sort((a, b) => ORDER.indexOf(a.status) - ORDER.indexOf(b.status) || a.name.localeCompare(b.name));
  else list.sort((a, b) => a.name.localeCompare(b.name));
  state.shown = PAGE;
  render(true);
}

function render(reset) {
  const grid = $("grid");
  const slice = list.slice(0, state.shown);
  if (reset) grid.innerHTML = slice.map(card).join("");
  else grid.insertAdjacentHTML("beforeend", list.slice(grid.children.length, state.shown).map(card).join(""));
  $("count").textContent = `${list.length} of ${all.length} maps` + (list.length > state.shown ? `, showing ${state.shown}` : "");
  $("more").hidden = list.length <= state.shown;
  $("more").textContent = `Show more (${list.length - state.shown} left)`;
}

function summary() {
  const c = meta.counts, t = meta.total;
  $("summary").innerHTML = ORDER.map(s => `<button class="stat" type="button" data-s="${s}" aria-pressed="false" style="--c:${STATUS[s].color}"><b>${c[s]}</b><span>${STATUS[s].label}</span></button>`).join("") +
    `<div class="bar" role="img" aria-label="Progress bar">${ORDER.map(s => `<i style="width:${c[s]/t*100}%;background:${STATUS[s].color}"></i>`).join("")}</div>`;
  $("status").innerHTML = ORDER.map(s => `<button class="chip" type="button" data-s="${s}" aria-pressed="false" style="--c:${STATUS[s].color}">${STATUS[s].label}</button>`).join("");
  $("foot").innerHTML = `${t} maps. Catalog from the <a href="https://github.com/${REPO}#map-catalog--port-backlog-ue-58">README</a> (updated ${esc(meta.readme_updated || "?")}); converted-map snapshot ${esc(meta.converted_snapshot || "n/a")}; release snapshot ${esc(meta.releases_snapshot || "n/a")}. Screenshots are downscaled thumbnails from utcustomcontent.com map pages (${meta.with_preview} available). Request approval is manual (<code>approved</code> label).`;
}

function summary59(d) {
  const el = $("s59"), fl = $("f59");
  el.hidden = fl.hidden = true;
  if (!st59) return;
  const n = {published: 0, cooked: 0, converted: 0, pending: 0, failed: 0};
  Object.values(d.maps).forEach(e => { const s = e && typeof e === "object" ? s59State(e) : null; if (s) n[s]++; });
  let t = `UE ${esc(d.engine || "5.9")}: ${n.published} published &middot; ${n.converted} converted &middot; ${n.pending} pending`;
  if (n.cooked) t += ` &middot; ${n.cooked} cooked`;
  if (n.failed) t += ` &middot; ${n.failed} failed`;
  if (d.generated_utc) {
    const g = new Date(d.generated_utc);
    t += ` <span class="gen">(updated ${isNaN(g) ? esc(d.generated_utc) : esc(g.toISOString().slice(0, 16).replace("T", " ")) + " UTC"})</span>`;
  }
  el.innerHTML = t;
  const present = S59_ORDER.filter(s => n[s]);
  fl.innerHTML = `<span class="lbl">UE 5.9</span>` + present.map(s => `<button class="chip c59 c59-${S59[s].cls}" type="button" data-s59="${s}" aria-pressed="${state.s59.has(s)}">${S59[s].label} (${n[s]})</button>`).join("");
  fl.querySelectorAll("[data-s59]").forEach(b => b.addEventListener("click", () => {
    const s = b.dataset.s59;
    state.s59.has(s) ? state.s59.delete(s) : state.s59.add(s);
    b.setAttribute("aria-pressed", state.s59.has(s));
    apply();
  }));
  el.hidden = false; fl.hidden = false;
  if (unmatched59.length) console.info(`status-59: ${unmatched59.length} status entries not matched to a catalog map`, unmatched59);
}

function toggleStatus(s) {
  state.status.has(s) ? state.status.delete(s) : state.status.add(s);
  document.querySelectorAll("#summary [data-s], #status [data-s]").forEach(b => b.setAttribute("aria-pressed", state.status.has(b.dataset.s)));
  apply();
}

const getJson = u => fetch(u).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(() => null);

// status-59.json (pipeline status) + releases-59.json (paks on the maps-*-v2 releases), either may be missing.
// A published pak sets that platform to "published" and wins over the status file's platform string,
// except that a "(not client-tested)" note from the status file is kept.
function merge59(st, rel) {
  const okSt = st && typeof st.maps === "object" && st.maps;
  const pls = rel && typeof rel.platforms === "object" && rel.platforms;
  if (!pls) return okSt ? st : null;
  const d = okSt ? st : {engine: rel.engine || "5.9", maps: {}};
  const idx = new Map(Object.keys(d.maps).map(k => [nkey(k), k]));
  let any = false;
  for (const [plat, p] of Object.entries(pls)) {
    for (const name of Object.keys((p && p.maps) || {})) {
      any = true;
      let k = idx.get(nkey(name));
      if (!k) { k = name; idx.set(nkey(name), k); d.maps[k] = {status: "cooked", platforms: {}, origin: "release " + (p.tag || "")}; }
      const e = d.maps[k]; e.platforms = e.platforms || {};
      const old = String(e.platforms[plat] || "");
      e.platforms[plat] = /^published/i.test(old) ? old : "published";
    }
  }
  if (!any && !okSt) return null;
  d.generated_utc = [st && st.generated_utc, rel.generated_utc].filter(Boolean).sort().pop() || d.generated_utc;
  return d;
}
const load59 = () => Promise.all([getJson("data/status-59.json"), getJson("data/releases-59.json")]).then(([a, b]) => merge59(a, b)).catch(() => null);

Promise.all([fetch("data/maps.json").then(r => r.json()), load59()]).then(([d, s9]) => {
  all = d.maps; meta = d.meta;
  try { st59 = s9; match59(s9); summary59(s9); } catch (e) { st59 = null; all.forEach(m => { delete m.s59; delete m.s59best; }); }
  const gts = [...new Set(all.flatMap(m => m.gametypes))].sort();
  $("gt").insertAdjacentHTML("beforeend", gts.map(g => `<option>${esc(g)}</option>`).join(""));
  summary();
  document.querySelectorAll("#summary [data-s], #status [data-s]").forEach(b => b.addEventListener("click", () => toggleStatus(b.dataset.s)));
  let t;
  $("q").addEventListener("input", e => { clearTimeout(t); t = setTimeout(() => { state.q = e.target.value; apply(); }, 120); });
  $("gt").addEventListener("change", e => { state.gt = e.target.value; apply(); });
  $("sort").addEventListener("change", e => { state.sort = e.target.value; apply(); });
  $("prev").addEventListener("change", e => { state.prev = e.target.checked; apply(); });
  $("more").addEventListener("click", () => { state.shown += PAGE; render(false); });
  new IntersectionObserver(es => { if (es[0].isIntersecting && !$("more").hidden) { state.shown += PAGE; render(false); } },
    {rootMargin: "600px"}).observe($("more"));
  apply();
}).catch(e => { $("count").textContent = "Failed to load catalog: " + e; });
})();
