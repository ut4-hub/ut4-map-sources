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
const PV_SRC = {"author-screenshot": "Preview: the map's own level-summary screenshot", "ue59-client": "Preview: screenshot from our UE 5.9 client check", "utcc": "Preview: from the utcustomcontent.com map page", "stevelois": "Preview: from the map author's own page (stevelois.com), linked on this card", "map-version": "Preview: the same map in another version or mode", "map-overview": "Drawn from the map's geometry"};
// UE 5.9 state per catalog entry. Derived in match59() from status-59.json (pipeline) and
// releases-59.json (paks on the maps-*-v2 releases); every entry gets exactly one state.
const K = {
  published: {label: "Published",      cls: "p", color: "var(--p59)"},
  converted: {label: "Waiting for final build", cls: "c", color: "var(--conv)"},
  pending:   {label: "Pending",        cls: "w", color: "var(--warn)"},
  broken:    {label: "Broken, fixing later", cls: "b", color: "var(--broken)"},
  failed:    {label: "Failed",         cls: "f", color: "var(--bad)"},
  source:    {label: "Source ready, 5.9 build not started", cls: "s", color: "var(--src)"},
  todo:      {label: "Not started",    cls: "t", color: "var(--todo)"}
};
const K_ORDER = ["published", "converted", "pending", "broken", "failed", "source", "todo"];
const S59_PLAT = [["linux", "Linux"], ["win", "Windows"], ["mac", "Mac"]];
const REC_LABEL = {cooked: "Published", converted: "Waiting for final build", pending: "Pending", failed: "Failed"};
const isPub = v => /^published/i.test(String(v));
const ORIG_TIP = {epic: "Epic's own editable source exists (Unreal Tournament editor)", community: "The author's own editable source was found"};
const $ = id => document.getElementById(id);
const state = {q: "", gt: "", sort: "status", prev: false, orig: false, status: new Set(), s59: new Set(), shown: PAGE};
let sizes59 = null;
let all = [], meta = {}, list = [], has59 = false, unmatched59 = [], n59 = null;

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

// Match status records and release paks to catalog entries. Names match exactly (case-insensitive) against
// the catalog name or its recorded variants; there is no prefix/suffix guessing. A pak is
// <Map>-<Plat>NoEditor.pak or <Map>-Recovered-<Plat>NoEditor.pak, so "-Recovered" is dropped from the key.
// Each name goes to exactly one entry (duplicate catalog names: stock/repo entry first, then non-"todo").
function match59(st, rel) {
  all = all.filter(m => !m.synth);
  all.forEach(m => { delete m.s59; delete m.k59; delete m.stock; });
  unmatched59 = [];
  const recs = st && typeof st.maps === "object" && st.maps ? st.maps : null;
  const pls = rel && typeof rel.platforms === "object" && rel.platforms ? rel.platforms : null;
  if (!recs && !pls) return false;
  const by = new Map();
  const add = (k, m) => { k = k.toLowerCase(); if (!by.has(k)) by.set(k, []); const a = by.get(k); if (!a.includes(m)) a.push(m); };
  all.forEach(m => { add(m.name, m); (m.variants || []).forEach(v => add(v, m)); });
  const rank = m => (m.bucket === "epic" || m.bucket === "repo" ? 0 : 2) + (m.status === "todo" ? 1 : 0);
  const pick = name => { const c = by.get(name.toLowerCase()); return c ? c.slice().sort((a, b) => rank(a) - rank(b))[0] : null; };
  const info = new Map();
  const get = m => { if (!info.has(m)) info.set(m, {recs: [], paks: new Map()}); return info.get(m); };
  if (pls) for (const [plat, p] of Object.entries(pls)) {
    for (const key of Object.keys((p && p.maps) || {})) {
      const name = key.replace(/-Recovered$/i, "");
      let m = pick(name);
      if (!m) {
        // a published pak with no catalog entry: list it rather than drop it
        m = {id: "pak-" + name.toLowerCase(), name, gametypes: [name.split("-")[0].toUpperCase()], bucket: "pak",
             status: "todo", synth: true, variants: [name], note: "Not in the catalog list; found on the release"};
        all.push(m); add(name, m);
      }
      const e = get(m);
      if (!e.paks.has(plat)) e.paks.set(plat, new Set());
      e.paks.get(plat).add(key);
    }
  }
  if (recs) for (const [name, e] of Object.entries(recs)) {
    if (!e || typeof e !== "object" || !REC_LABEL[e.status]) continue;
    const m = pick(name);
    if (!m) { unmatched59.push(name); continue; }
    get(m).recs.push({name, e});
  }
  n59 = {published: 0, converted: 0, pending: 0, broken: 0, failed: 0, source: 0, todo: 0, stock: 0, community: 0, done: 0, src: 0};
  for (const m of all) {
    const i = info.get(m) || {recs: [], paks: new Map()};
    const hasPak = pls ? i.paks.size > 0 : i.recs.some(r => Object.values(r.e.platforms || {}).some(isPub));
    const bad = i.recs.filter(r => r.e.status === "pending" || r.e.status === "failed");
    const good = i.recs.filter(r => r.e.status === "cooked");
    const conv = i.recs.filter(r => r.e.status === "converted");
    let k;
    if (good.length || (hasPak && !bad.length)) k = "published";
    else if (conv.length) k = "converted";
    else if (bad.length) k = bad.some(r => r.e.status === "pending") ? "pending" : "failed";
    else k = m.mapsrc || m.extracted || m.status === "source" ? "source" : "todo";
    // parked on purpose (broken-59.json): a known fault, picked up again later; a map that got published is never shown as broken
    delete m.broken59;
    if (k !== "published") { const t = [m.name, ...(m.variants || [])].map(v => broken[v.toLowerCase()]).find(Boolean); if (t) { k = "broken"; m.broken59 = t; } }
    m.k59 = k;
    if (m.mapsrc || m.extracted || m.status === "source") n59.src++;   // first pass: editable source recovered, whatever came after
    // "total converted": everything past the 5.9 conversion step, whatever its state now (a map that failed AT conversion does not count)
    if (k === "published" || k === "converted" || k === "pending" || ((k === "failed" || k === "broken") && bad.some(r => /^OK/.test(String((r.e.checks || {}).convert))))) n59.done++;
    m.stock = m.bucket === "epic" || (m.synth && !i.recs.length);
    n59[k]++;
    if (k === "published") n59[m.stock ? "stock" : "community"]++;
    if (!i.recs.length && !hasPak) continue;
    // rows for the detail panel: each status record with release platforms overlaid, plus unmatched pak names
    const rows = i.recs.map(r => ({name: r.name, state: r.e.status, e: {...r.e, platforms: {...(r.e.platforms || {})}}}));
    for (const [plat, keys] of i.paks) for (const key of keys) {
      const base = key.replace(/-Recovered$/i, "").toLowerCase();
      let row = rows.find(r => r.name.toLowerCase() === base);
      if (!row) { row = {name: key, state: "cooked", e: {platforms: {}}, pak: true}; rows.push(row); }
      const old = String(row.e.platforms[plat] || "");
      row.e.platforms[plat] = isPub(old) ? old : "published";
    }
    m.s59 = {rows, older: hasPak && k !== "published"};
  }
  try { sizes59 = computeSizes(all, info, pls); } catch (e) { sizes59 = null; console.error(e); }
  if (n59.published + n59.converted + n59.pending + n59.broken + n59.failed + n59.source + n59.todo !== all.length)
    console.warn("5.9 summary does not reconcile", n59, all.length);
  return true;
}

// Download-size estimate. Published = exact bytes of the paks on the maps-*-v2 releases. Estimated = for each
// map with no pak on that OS, its original UTCC pak size times the measured (5.9 pak / UTCC pak) ratio on
// maps that have both on that OS. Maps with neither a pak nor a UTCC size get no estimate (counted in skipped).
function computeSizes(maps, info, pls) {
  if (!pls) return null;
  const plats = S59_PLAT.map(p => p[0]).filter(p => pls[p] && pls[p].maps);
  const cat = m => (m.gametypes && m.gametypes[0]) || "Other";
  const byType = {}, os = {};
  const typ = c => byType[c] || (byType[c] = {pub: 0, est: 0, n: 0});
  const key = k => k.replace(/-Recovered$/i, "").toLowerCase();
  // UTCC bytes by every name a community map is known under (stock maps are excluded: they can share a name with an unrelated community map)
  const ub = new Map();
  for (const m of maps) if (m.utcc_bytes && m.bucket !== "epic") for (const n of [m.name, ...(m.variants || [])]) if (!ub.has(n.toLowerCase())) ub.set(n.toLowerCase(), m.utcc_bytes);
  const stockN = new Set(maps.filter(m => m.bucket === "epic").map(m => m.name.toLowerCase()));
  for (const n of stockN) ub.delete(n);   // a stock pak may share its name with an unrelated community map
  const paks = p => { const o = new Map(); for (const [k, v] of Object.entries(pls[p].maps)) o.set(key(k), (o.get(key(k)) || 0) + (+v || 0)); return o; };
  const P = {}; plats.forEach(p => { P[p] = paks(p); });
  // ratio = SUM(5.9 pak bytes) / SUM(UTCC bytes) over maps published on that OS that have a UTCC size
  const own = {};
  for (const p of plats) {
    let ps = 0, us = 0, n = 0;
    for (const [k, v] of P[p]) if (ub.has(k)) { ps += v; us += ub.get(k); n++; }
    own[p] = {r: us ? ps / us : null, n};
  }
  // with few comparable maps on an OS, derive it from Linux x (sum OS / sum Linux over maps published on both)
  const MIN = 20, base = plats.includes("linux") && own.linux.r != null ? "linux" : null;
  for (const p of plats) {
    let r = own[p].r, n = own[p].n, how = "measured on " + n + " maps that have both";
    if (base && p !== base && n < MIN) {
      let a = 0, b = 0, c = 0;
      for (const [k, v] of P[p]) if (P[base].has(k)) { a += v; b += P[base].get(k); c++; }
      if (b) { r = own[base].r * a / b; how = `derived: Linux ratio ${own[base].r.toFixed(2)} x ${(a / b).toFixed(2)} (${PLAT[p]}/Linux size on ${c} identical maps); only ${n} maps have both`; }
    } else if (n < MIN) how += " (small sample)";
    const per = new Map();
    for (const m of maps) {
      const keys = (info.get(m) || {paks: new Map()}).paks.get(p);
      if (!keys) continue;
      let bt = 0; keys.forEach(k => { bt += +pls[p].maps[k] || 0; });
      per.set(m, bt);
    }
    os[p] = {pub: 0, est: 0, ratio: r, how};
    for (const [m, bt] of per) { os[p].pub += bt; typ(cat(m)).pub += bt; }
    for (const m of maps) {
      if (per.has(m) || !m.utcc_bytes || r == null) continue;
      const e = m.utcc_bytes * r;
      os[p].est += e; typ(cat(m)).est += e;
    }
  }
  let skipped = 0;
  for (const m of maps) {
    const has = info.get(m) && info.get(m).paks.size;
    if (!m.utcc_bytes && !has) skipped++;
    else typ(cat(m)).n++;
  }
  const tot = {pub: 0, est: 0};
  plats.forEach(p => { tot.pub += os[p].pub; tot.est += os[p].est; });
  return {plats, os, byType, tot, skipped};
}

function sizesHtml() {
  const z = sizes59;
  if (!z || !z.plats.length) return "";
  const gb = b => (b / 1e9).toFixed(1);
  const card = (label, v, tip, wide) =>
    `<div class="sz${wide ? " sz-tot" : ""}" title="${esc(tip)}" tabindex="0"><span class="szl">${esc(label)}</span><b>${gb(v.pub + v.est)} GB</b>` +
    `<span class="szs">${gb(v.pub)} published + ${gb(v.est)} est.</span></div>`;
  const osCards = z.plats.map(p => {
    const o = z.os[p], r = o.ratio;
    const tip = r == null ? "No UTCC size pairs, so no estimate for this OS." :
      `Estimate = original UTCC pak size x ${r.toFixed(2)} (5.9 pak / UTCC pak, ${o.how}), for maps not yet published on ${PLAT[p]}.`;
    return card(PLAT[p], o, tip);
  }).join("");
  const pri = c => ({CTF: 0, DM: 1, FR: 2}[c] ?? 3);
  const HIDE = new Set(["OTHER", "U1", "TSD"]);   // not shown as cards (still counted in the totals)
  const order = Object.keys(z.byType).filter(c => !HIDE.has(String(c).toUpperCase())).sort((a, b) => pri(a) - pri(b) || (z.byType[b].pub + z.byType[b].est) - (z.byType[a].pub + z.byType[a].est));
  const typeCards = order.map(c => card(c, z.byType[c],
    `${c}: ${z.byType[c].n} maps with a pak or a UTCC size, all OSes summed. Estimates scale the original UTCC pak size by the per-OS 5.9/UTCC ratio.`)).join("");
  return `<div class="szrow">${card("Total, all OSes", z.tot, "Published paks plus estimates for unbuilt maps, summed over the OSes. Estimates use the per-OS ratio of 5.9 pak size to original UTCC pak size.", true)}${osCards}</div>` +
    `<div class="szrow">${typeCards}</div>` +
    `<p class="szn">Compressed download sizes. ${z.skipped} maps have neither a published pak nor a known UTCC size and are not estimated.</p>`;
}

function s59Html(m) {
  if (!has59 || !m.k59) return {badge: "", detail: "", note: ""};
  if (!m.s59) { const k = K[m.k59]; return {badge: k ? `<span class="b59 b59-${k.cls}">5.9 ${k.label}</span>` : "", detail: "", note: ""}; }
  const b = K[m.k59];
  const badRow = m.s59.rows.find(r => r.state === m.k59 && r.e.reason);
  const tip = m.broken59 ? ` title="${esc(m.broken59)}" tabindex="0"` : badRow ? ` title="${esc(badRow.e.reason)}" tabindex="0"` : "";
  const badge = `<span class="b59 b59-${b.cls}"${tip}>5.9 ${b.label}</span>`;
  const known = m.k59 === "published" ? [...new Set(m.s59.rows.map(x => issues[String(x.name).replace(/-Recovered$/i, "").toLowerCase()]).filter(Boolean))] : [];
  const note = (m.s59.older ? `<div class="older59">An older build is published</div>` : "") +
    (m.broken59 ? `<div class="known59">Not playable yet: ${esc(m.broken59)}</div>` : "") + known.map(t => `<div class="known59">Known issue: ${esc(t)}</div>`).join("");
  const rows = m.s59.rows.map(x => {
    const pl = x.e.platforms || {};
    const plats = S59_PLAT.map(([k, label]) => {
      const v = pl[k] != null ? pl[k] : (k === "win" ? pl.windows : undefined);
      const txt = v == null ? "not built" : String(v);
      const cls = isPub(txt) ? "ok" : v == null ? "none" : "mid";
      const nt = /not client-tested/i.test(txt) ? `<span class="nt">not client-tested</span>` : "";
      return `<li class="${cls}"><b>${label}</b> ${esc(txt.replace(/\s*\(not client-tested\)/i, ""))}${nt}</li>`;
    }).join("");
    const head = m.s59.rows.length > 1 || x.name.toLowerCase() !== m.name.toLowerCase() ? `<div class="v59">${esc(x.name)} &middot; ${REC_LABEL[x.state]}</div>` : "";
    return `${head}<ul class="pl59">${plats}</ul>` +
      (x.e.reason ? `<div class="r59">${esc(x.e.reason)}</div>` : "") +
      (x.e.origin ? `<div class="r59">Origin: ${esc(x.e.origin)}</div>` : "");
  }).join("");
  return {badge, note, detail: `<details class="d59"><summary>UE 5.9: ${b.label}</summary>${rows}</details>`};
}

// videos-59.json: {"<FR-MapName>": {"mp4", "poster", "pak_sha256"}}, short preview clips; may be missing.
// A <video> only exists while its clip plays, so no video bytes are fetched before that.
let clips = new Map(), clipSeen = null;
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const hovers = matchMedia("(hover: hover) and (pointer: fine)");
const clipFor = m => clips.size ? [m.name, ...(m.variants || [])].map(v => clips.get(v.toLowerCase())).find(Boolean) : null;

function readClips(d) {
  clips = new Map();
  for (const [name, c] of Object.entries(d || {})) {
    if (!c || typeof c.mp4 !== "string") continue;
    const v = c.pak_sha256 ? "?v=" + encodeURIComponent(String(c.pak_sha256).slice(0, 8)) : "";   // new pak, new clip
    clips.set(name.toLowerCase(), {mp4: encodeURI(c.mp4) + v, poster: typeof c.poster === "string" ? encodeURI(c.poster) + v : ""});
  }
}

function playClip(shot) {
  if (calm.matches || shot.querySelector("video")) return;
  const v = document.createElement("video");
  v.muted = v.loop = v.playsInline = true;
  v.setAttribute("muted", ""); v.setAttribute("playsinline", ""); v.setAttribute("aria-hidden", "true");
  v.addEventListener("playing", () => v.classList.add("on"));
  v.addEventListener("error", () => v.remove());
  v.src = shot.dataset.clip;
  shot.firstElementChild.after(v);   // above the picture, below the badges
  const p = v.play();
  if (p) p.catch(() => v.remove());   // playback refused (e.g. battery saver): keep the picture
}
function stopClip(shot) {
  const v = shot.querySelector("video");
  if (v) { v.pause(); v.removeAttribute("src"); v.load(); v.remove(); }
}

// mouse: play while the pointer is on the card; touch: while the picture is mostly on screen
function hookClips(reset) {
  if (reset && clipSeen) clipSeen.disconnect();
  for (const shot of $("grid").querySelectorAll(".shot[data-clip]:not([data-hooked])")) {
    shot.dataset.hooked = "1";
    const img = shot.querySelector("img[data-still]");
    if (img) img.addEventListener("error", () => { img.src = img.dataset.still; }, {once: true});   // poster missing
    if (hovers.matches) {
      const el = shot.closest(".card");
      el.addEventListener("pointerenter", () => playClip(shot));
      el.addEventListener("pointerleave", () => stopClip(shot));
    } else {
      clipSeen = clipSeen || new IntersectionObserver(es => es.forEach(e => e.intersectionRatio >= 0.6 ? playClip(e.target) : stopClip(e.target)), {threshold: [0, 0.6]});
      clipSeen.observe(shot);
    }
  }
}
calm.addEventListener("change", () => {
  if (calm.matches) document.querySelectorAll(".shot[data-clip]").forEach(stopClip);
  else if (all.length) apply();
});

function card(m) {
  const s9 = s59Html(m);
  const st = STATUS[m.status];
  const gts = (m.stock ? `<span class="gt stock">Stock</span>` : "") + (m.orig ? `<span class="gt orig" title="${esc(ORIG_TIP[m.orig.by] || "")}">Original source</span>` : "") + (m.gametypes || []).map(g => `<span class="gt">${esc(g)}</span>`).join("");
  const clip = clipFor(m);
  const still = m.preview ? encodeURI(m.preview) : "";
  const pic = (clip && clip.poster) || still;
  const shot = pic
    ? `<img src="${esc(pic)}"${still && pic !== still ? ` data-still="${esc(still)}"` : ""}${m.preview_src && PV_SRC[m.preview_src] ? ` title="${esc(PV_SRC[m.preview_src] + (m.preview_from ? ": " + m.preview_from : ""))}"` : ""} alt="Screenshot of ${esc(m.name)}" loading="lazy" decoding="async" width="480" height="320">`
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
  else if (m.extracted) links.push(`<a href="${esc(m.extracted.url)}">extracted source</a>`);
  if (m.orig && m.orig.path) links.push(`<a href="https://github.com/${REPO}/tree/main/${m.orig.path.split("/").map(encodeURIComponent).join("/")}">original source</a>`);
  if (m.utcc) links.push(`<a href="https://utcustomcontent.com/map/${m.utcc}">UTCC #${m.utcc}</a>`);
  if (m.stevelois_url) links.push(`<a href="${esc(m.stevelois_url)}">stevelois.com</a>`);
  const act = (m.status === "todo" || (m.status === "converted"))
    ? `<a class="req" href="${esc(requestUrl(m))}" rel="noopener" aria-label="Request conversion of ${esc(m.name)}">${m.status === "todo" ? "Request conversion" : "Request release"}</a>` : "";
  return `<article class="card ${st.cls}" style="--c:${st.color}">
  <div class="shot"${clip ? ` data-clip="${esc(clip.mp4)}"` : ""}>${shot}${has59 ? "" : `<span class="badge">${st.label}</span>`}${s9.badge}</div>
  <div class="body">
    <h2 class="name">${esc(m.name)}</h2>
    <div class="gts">${gts}</div>
    <div class="meta">${m.author ? "by " + esc(m.author) : "Author unknown"}${m.note ? " &middot; " + esc(m.note.slice(0, 90)) : ""}</div>
    ${s9.note}${extra}
    ${s9.detail}
    <div class="act">${act}<span class="meta">${links.join(" &middot; ")}</span></div>
  </div></article>`;
}

function apply() {
  const q = state.q.trim().toLowerCase();
  list = all.filter(m =>
    (!state.status.size || state.status.has(m.status)) &&
    (!state.s59.size || state.s59.has(m.k59)) &&
    (!state.gt || m.gametypes.includes(state.gt)) &&
    (!state.prev || m.preview) &&
    (!state.orig || m.orig) &&
    (!q || m.name.toLowerCase().includes(q) || (m.author || "").toLowerCase().includes(q)));
  if (state.sort === "status" && has59) list.sort((a, b) => K_ORDER.indexOf(a.k59) - K_ORDER.indexOf(b.k59) || a.name.localeCompare(b.name));
  else if (state.sort === "status") list.sort((a, b) => ORDER.indexOf(a.status) - ORDER.indexOf(b.status) || a.name.localeCompare(b.name));
  else list.sort((a, b) => a.name.localeCompare(b.name));
  state.shown = PAGE;
  render(true);
}

function render(reset) {
  const grid = $("grid");
  const slice = list.slice(0, state.shown);
  if (reset) grid.innerHTML = slice.map(card).join("");
  else grid.insertAdjacentHTML("beforeend", list.slice(grid.children.length, state.shown).map(card).join(""));
  hookClips(reset);
  $("count").textContent = `${list.length} of ${all.length} maps` + (list.length > state.shown ? `, showing ${state.shown}` : "");
  $("more").hidden = list.length <= state.shown;
  $("more").textContent = `Show more (${list.length - state.shown} left)`;
}

function summary() {
  const c = meta.counts, t = meta.total;
  const oe = all.filter(m => m.orig && m.orig.by === "epic").length, oc = all.filter(m => m.orig && m.orig.by !== "epic").length;
  const origCard = oe + oc ? `<button class="stat" type="button" data-orig aria-pressed="${state.orig}" title="Maps whose author's own editable source exists, not rebuilt from the released pak" style="--c:var(--orig)"><b>${oe + oc}</b><span>Original source found</span><span class="sub">${oe} Epic + ${oc} community</span></button>` : "";
  const legacyChips = ORDER.map(s => `<button class="chip" type="button" data-s="${s}" aria-pressed="false" style="--c:${STATUS[s].color}">${STATUS[s].label}</button>`).join("");
  if (has59) {
    const n = n59, tot = all.length;
    $("summary").innerHTML = `<div class="stat total" style="--c:var(--src)"><b>${n.src}</b><span>Converted to source code</span><span class="sub">first pass, ${Math.round(n.src / tot * 100)}% of ${tot} maps</span></div>` + origCard +
      `<div class="stat total" style="--c:var(--tx)"><b>${n.done}</b><span>Rebuilt for UE 5.9</span><span class="sub">second pass, in any state below</span></div>` +
      K_ORDER.map(k => `<button class="stat" type="button" data-k="${k}" aria-pressed="${state.s59.has(k)}" style="--c:${K[k].color}"><b>${n[k]}</b><span>${k === "published" ? "UE 5.9 published" : K[k].label}</span>` +
        (k === "published" ? `<span class="sub">${n.stock} stock + ${n.community} community</span>` : "") + `</button>`).join("") +
      `<div class="bar" role="img" aria-label="UE 5.9 progress bar">${K_ORDER.map(k => `<i style="width:${n[k] / tot * 100}%;background:${K[k].color}"></i>`).join("")}</div>`;
    $("status").innerHTML = ""; $("status").hidden = true; state.status.clear();   // 5.9 only: no old-port status on the page
    $("legacy").hidden = true;
  } else {
    $("summary").innerHTML = ORDER.map(s => `<button class="stat" type="button" data-s="${s}" aria-pressed="false" style="--c:${STATUS[s].color}"><b>${c[s]}</b><span>${STATUS[s].label}</span></button>`).join("") +
      `<div class="bar" role="img" aria-label="Progress bar">${ORDER.map(s => `<i style="width:${c[s]/t*100}%;background:${STATUS[s].color}"></i>`).join("")}</div>`;
    $("status").innerHTML = legacyChips;
  }
  try { $("sizes").innerHTML = sizesHtml(); } catch (e) { console.error(e); $("sizes").innerHTML = ""; }
  $("foot").innerHTML = `${all.length} maps. Catalog from the <a href="https://github.com/${REPO}#map-catalog--port-backlog-ue-58">README</a> (updated ${esc(meta.readme_updated || "?")}); converted-map snapshot ${esc(meta.converted_snapshot || "n/a")}. ` +
    (has59 ? `UE 5.9 state comes from the pipeline status file and the published paks on the maps-*-v2 releases; each map counts once. ` : "") +
    `Screenshots are downscaled thumbnails from utcustomcontent.com map pages (${meta.with_preview} available). Request approval is manual (<code>approved</code> label).`;
}

function summary59(d) {
  const el = $("s59"), fl = $("f59");
  el.hidden = fl.hidden = true;
  if (!has59) return;
  const n = n59;
  let t = `UE ${esc((d && d.engine) || "5.9")}: ${n.src} converted to source code &middot; ${n.done} rebuilt for 5.9 &middot; ${n.published} published (${n.stock} stock + ${n.community} community) &middot; ${n.converted} waiting for final build &middot; ${n.pending} pending &middot; ${n.broken} broken, fixing later &middot; ${n.failed} failed &middot; ${n.source} source ready &middot; ${n.todo} not started (${all.length} maps)`;
  if (d && d.generated_utc) {
    const g = new Date(d.generated_utc);
    t += ` <span class="gen">(updated ${isNaN(g) ? esc(d.generated_utc) : esc(g.toISOString().slice(0, 16).replace("T", " ")) + " UTC"})</span>`;
  }
  el.innerHTML = t;
  fl.innerHTML = `<span class="lbl">UE 5.9</span>` + K_ORDER.filter(k => n[k]).map(k => `<button class="chip c59 c59-${K[k].cls}" type="button" data-s59="${k}" aria-pressed="${state.s59.has(k)}">${K[k].label} (${n[k]})</button>`).join("");
  el.hidden = false; fl.hidden = false;
  if (unmatched59.length) console.info(`status-59: ${unmatched59.length} status entries not matched to a catalog map`, unmatched59);
}

function toggle59(k) {
  state.s59.has(k) ? state.s59.delete(k) : state.s59.add(k);
  document.querySelectorAll("[data-s59], #summary [data-k]").forEach(b => b.setAttribute("aria-pressed", state.s59.has(b.dataset.s59 || b.dataset.k)));
  apply();
}

function toggleStatus(s) {
  state.status.has(s) ? state.status.delete(s) : state.status.add(s);
  document.querySelectorAll("#summary [data-s], #status [data-s]").forEach(b => b.setAttribute("aria-pressed", state.status.has(b.dataset.s)));
  apply();
}

const getJson = u => fetch(u).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }).catch(() => null);

// status-59.json (pipeline status) + releases-59.json (paks on the maps-*-v2 releases); either may be missing.
// known-issues.json: {"<map name>": "<plain sentence>"}, shown on the card once the map is published for 5.9.
let issues = {};
getJson("data/known-issues.json").then(d => { issues = Object.fromEntries(Object.entries(d || {}).map(([k, v]) => [k.toLowerCase(), String(v)])); if (all.length) apply(); });
// broken-59.json: {"<map name>": "<plain sentence>"}, maps set aside with a known fault.
let broken = {};
const load59 = () => Promise.all([getJson("data/status-59.json"), getJson("data/releases-59.json"), getJson("data/broken-59.json"), getJson("data/videos-59.json")]).then(([st, rel, br, vid]) => {
  try { readClips(vid); } catch (e) { clips = new Map(); console.error(e); }
  if (br) broken = Object.fromEntries(Object.entries(br).map(([k, v]) => [k.toLowerCase(), String(v)]));
  return [st, rel];
});

Promise.all([fetch("data/maps.json").then(r => r.json()), load59()]).then(([d, [st, rel]]) => {
  all = d.maps; meta = d.meta;
  try { has59 = match59(st, rel); } catch (e) { has59 = false; all = all.filter(m => !m.synth); all.forEach(m => { delete m.s59; delete m.k59; delete m.stock; }); console.error(e); }
  const gts = [...new Set(all.flatMap(m => m.gametypes))].sort();
  $("gt").insertAdjacentHTML("beforeend", gts.map(g => `<option>${esc(g)}</option>`).join(""));
  summary();
  try { summary59({engine: (st && st.engine) || (rel && rel.engine), generated_utc: [st && st.generated_utc, rel && rel.generated_utc].filter(Boolean).sort().pop()}); } catch (e) { console.error(e); }
  document.querySelectorAll("#summary [data-s], #status [data-s]").forEach(b => b.addEventListener("click", () => toggleStatus(b.dataset.s)));
  document.querySelectorAll("#summary [data-k], #f59 [data-s59]").forEach(b => b.addEventListener("click", () => toggle59(b.dataset.k || b.dataset.s59)));
  let t;
  $("q").addEventListener("input", e => { clearTimeout(t); t = setTimeout(() => { state.q = e.target.value; apply(); }, 120); });
  $("gt").addEventListener("change", e => { state.gt = e.target.value; apply(); });
  $("sort").addEventListener("change", e => { state.sort = e.target.value; apply(); });
  $("prev").addEventListener("change", e => { state.prev = e.target.checked; apply(); });
  const setOrig = v => {
    state.orig = v; $("orig").checked = v;
    document.querySelectorAll("#summary [data-orig]").forEach(b => b.setAttribute("aria-pressed", v));
    apply();
  };
  $("orig").addEventListener("change", e => setOrig(e.target.checked));
  document.querySelectorAll("#summary [data-orig]").forEach(b => b.addEventListener("click", () => setOrig(!state.orig)));
  $("more").addEventListener("click", () => { state.shown += PAGE; render(false); });
  new IntersectionObserver(es => { if (es[0].isIntersecting && !$("more").hidden) { state.shown += PAGE; render(false); } },
    {rootMargin: "600px"}).observe($("more"));
  apply();
}).catch(e => { $("count").textContent = "Failed to load catalog: " + e; });
})();
