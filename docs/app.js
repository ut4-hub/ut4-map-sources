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
const $ = id => document.getElementById(id);
const state = {q: "", gt: "", sort: "status", prev: false, status: new Set(), shown: PAGE};
let all = [], meta = {}, list = [];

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

function card(m) {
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
  <div class="shot">${shot}<span class="badge">${st.label}</span></div>
  <div class="body">
    <h2 class="name">${esc(m.name)}</h2>
    <div class="gts">${gts}</div>
    <div class="meta">${m.author ? "by " + esc(m.author) : "Author unknown"}${m.note ? " &middot; " + esc(m.note.slice(0, 90)) : ""}</div>
    ${extra}
    <div class="act">${act}<span class="meta">${links.join(" &middot; ")}</span></div>
  </div></article>`;
}

function apply() {
  const q = state.q.trim().toLowerCase();
  list = all.filter(m =>
    (!state.status.size || state.status.has(m.status)) &&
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

function toggleStatus(s) {
  state.status.has(s) ? state.status.delete(s) : state.status.add(s);
  document.querySelectorAll("[data-s]").forEach(b => b.setAttribute("aria-pressed", state.status.has(b.dataset.s)));
  apply();
}

fetch("data/maps.json").then(r => r.json()).then(d => {
  all = d.maps; meta = d.meta;
  const gts = [...new Set(all.flatMap(m => m.gametypes))].sort();
  $("gt").insertAdjacentHTML("beforeend", gts.map(g => `<option>${esc(g)}</option>`).join(""));
  summary();
  document.querySelectorAll("[data-s]").forEach(b => b.addEventListener("click", () => toggleStatus(b.dataset.s)));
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
