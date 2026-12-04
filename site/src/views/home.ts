import { loadIndex, loadReplay, type Digest, type GrantRecord, type LatestItem, type Score } from "../data";
import { mountReplay, type ReplayHandle } from "../replay";
import { esc, labName, num, paperHref, replayHref, type Cleanup, type Route, NO_DATA } from "../util";

/** Exam experiments scored each night (universe/score.py, exam_setups n=200). */
const EXAM_SIZE = 200;
/** Latest items shown per list on the front page; the journal has the rest. */
const LATEST_MAX = 6;

function chart(scores: Score[]): string {
  const W = 640;
  const H = 260;
  const padL = 44;
  const padR = 16;
  const padT = 16;
  const padB = 32;
  const n = scores.length;
  const x = (i: number) => (n <= 1 ? (padL + W - padR) / 2 : padL + (i * (W - padL - padR)) / (n - 1));
  const y = (v: number) => padT + (1 - Math.min(1, Math.max(0, v))) * (H - padT - padB);
  const line = (key: "ki" | "coverage") => {
    const pts = scores.map((s, i) => (s[key] === null ? null : `${x(i).toFixed(1)},${y((s[key] as number) / (key === "ki" ? 100 : 1)).toFixed(1)}`)).filter(Boolean);
    return pts.join(" ");
  };
  const grid = [0, 0.5, 1]
    .map((v) => `<line class="home-chart__grid" x1="${padL}" x2="${W - padR}" y1="${y(v)}" y2="${y(v)}"/>`)
    .join("");
  const kiIdx = scores.map((_, i) => i).filter((i) => scores[i].ki !== null);
  const lastKi = kiIdx[kiIdx.length - 1];
  const earlier = kiIdx.slice(0, -1);
  const dots = earlier
    .map((i) => `<circle class="home-chart__dot" cx="${x(i).toFixed(1)}" cy="${y((scores[i].ki as number) / 100).toFixed(1)}" r="2.5"/>`)
    .join("");
  // one point: no line to draw, so a short baseline through the marker
  const single =
    kiIdx.length === 1
      ? `<line class="home-chart__ki" x1="${(x(lastKi) - 56).toFixed(1)}" x2="${(x(lastKi) + 56).toFixed(1)}" y1="${y((scores[lastKi].ki as number) / 100).toFixed(1)}" y2="${y((scores[lastKi].ki as number) / 100).toFixed(1)}"/>`
      : "";
  const marker =
    lastKi === undefined
      ? ""
      : `<circle class="home-chart__marker" cx="${x(lastKi).toFixed(1)}" cy="${y((scores[lastKi].ki as number) / 100).toFixed(1)}" r="4"/>`;
  const first = scores[0]?.date ?? "";
  const last = scores[n - 1]?.date ?? "";
  // axis labels are HTML, positioned in percent, so their font size stays in CSS px at any width
  const pct = (px: number, total: number) => `${((px / total) * 100).toFixed(2)}%`;
  const yLabels = [0, 0.5, 1]
    .map((v) => `<span class="home-chart__label home-chart__label--y" style="left:${pct(padL - 8, W)};top:${pct(y(v), H)}">${v * 100}</span>`)
    .join("");
  return `<div class="home-chart-wrap">
    <svg class="home-chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="knowledge index and coverage by night">
      ${grid}
      <polyline class="home-chart__cov" points="${line("coverage")}"/>
      <polyline class="home-chart__ki" points="${line("ki")}"/>
      ${single}
      ${dots}
      ${marker}
    </svg>
    ${yLabels}
    <span class="home-chart__label home-chart__label--start" style="left:${pct(padL, W)};top:${pct(H - 8, H)}">${esc(first)}</span>
    <span class="home-chart__label home-chart__label--end" style="left:${pct(W - padR, W)};top:${pct(H - 8, H)}">${esc(last)}</span>
  </div>
  <ul class="home-chart__legend"><li><i class="home-chart__key home-chart__key--ki"></i>knowledge index</li><li><i class="home-chart__key home-chart__key--cov"></i>coverage, % of exam</li></ul>`;
}

/** Tonight: the newest digest as a sentence with its bullets, then the newest grant's winner if there is one. */
function tonight(digest: Digest | undefined, grant: GrantRecord | undefined): string {
  if (!digest) return `<p class="home-empty">no nightly digest yet</p>`;
  const rid = grant?.request_ids?.[0];
  const grantLine =
    grant && grant.winner
      ? `<p class="home-tonight__grant">${esc(labName(grant.winner))} won the grant "${esc(grant.title ?? "—")}"${
          rid ? ` <a class="link" href="${replayHref(rid)}">watch the grant replay</a>` : ""
        }</p>`
      : "";
  // a lone bullet that only restates the grant line is shown once, as the grant line
  const repeatsGrant = (b: string) =>
    !!grant?.winner && b.includes("won the grant") && [grant.winner, labName(grant.winner)].some((n) => b.includes(n));
  const bullets = digest.bullets.length === 1 && repeatsGrant(digest.bullets[0]) ? [] : digest.bullets;
  return `<p class="label">${esc(digest.date)}</p>
    <h2 class="home-tonight__head" id="tonight-head">${esc(digest.headline)}</h2>
    ${bullets.length ? `<ul class="home-tonight__list">${bullets.map((b) => `<li>${esc(b)}</li>`).join("")}</ul>` : ""}
    ${grantLine}`;
}

function latestList(items: LatestItem[], empty: string): string {
  if (items.length === 0) return `<p class="home-empty">${esc(empty)}</p>`;
  return `<ol class="rows home-latest__list">${items
    .slice(0, LATEST_MAX)
    .map(
      (p) => `<li class="home-latest__item">
        <a class="rows__title home-latest__title" href="${paperHref(p.id)}">${esc(p.title)}</a>
        <span class="rows__meta">${esc(labName(p.lab))}${p.date ? ` ${esc(p.date)}` : ""}</span>
        <span class="label">${esc(p.id)}</span>
      </li>`,
    )
    .join("")}</ol>
    <p><a class="link" href="#/journal">all papers in the journal</a></p>`;
}

export async function render(el: HTMLElement, _route: Route): Promise<Cleanup | void> {
  const idx = await loadIndex();
  if (!idx) {
    el.innerHTML = `<div class="container"><p class="muted">${esc(NO_DATA)}</p></div>`;
    return;
  }
  const featured = idx.featured ? await loadReplay(idx.featured) : null;
  const last: Score | undefined = idx.scores[idx.scores.length - 1];
  const ki = last?.ki ?? null;
  const cov = last?.coverage ?? null;
  const covered = cov !== null ? Math.round(cov * EXAM_SIZE) : null;
  const accepted = idx.papers.filter((p) => p.status === "accepted").length;

  // real numbers only: a figure whose data is missing is left out
  const figures: string[] = [];
  if (ki !== null) figures.push(`<div class="figure"><span class="figure__num">${esc(num(ki, 1))}</span><span class="figure__label label">knowledge index, out of 100</span></div>`);
  if (covered !== null) figures.push(`<div class="figure"><span class="figure__num">${covered} of ${EXAM_SIZE}</span><span class="figure__label label">exam experiments covered</span></div>`);
  figures.push(`<div class="figure"><span class="figure__num">${accepted}</span><span class="figure__label label">accepted papers</span></div>`);
  figures.push(`<div class="figure"><span class="figure__num">${idx.labs.length}</span><span class="figure__label label">labs</span></div>`);
  if (idx.night !== null) figures.push(`<div class="figure"><span class="figure__num">${esc(idx.night)}</span><span class="figure__label label">night</span></div>`);

  el.innerHTML = `<div class="container">
    <section class="opens home-lead home-grid" aria-labelledby="hero-head">
      <div class="home-lead__copy">
        <h1 class="home-lead__head" id="hero-head">Watching agents discover physics</h1>
        <p class="standfirst">Labs run experiments on a simulated universe and publish only what replicates.</p>
        <div class="home-lead__actions">
          <a class="btn btn-primary" href="#/belief">watch belief vs reality</a>
          <a class="btn btn-secondary" href="#/journal">read the journal</a>
        </div>
      </div>
      <div class="home-lead__plate" data-featured></div>
      <div class="home-lead__tonight">
        ${tonight(idx.digests[0], idx.grants[0])}
      </div>
    </section>

    <section class="opens home-section figures" aria-label="figures">
      ${figures.join("")}
    </section>

    <section class="opens home-section home-grid" aria-labelledby="ki-head">
      <div class="home-ki__text">
        <h2 class="section-head" id="ki-head">The knowledge index</h2>
        <p class="home-ki__note">Each night the private universe runs ${EXAM_SIZE} exam experiments the labs never see. Each is predicted by the newest accepted paper that covers it. A perfect prediction scores 100. One no better than particles coasting in straight lines scores 0, and so does an experiment no paper covers. The index is the average, leaving out experiments where coasting is already exact.</p>
        <p class="label">${covered !== null ? `coverage: about ${covered} of ${EXAM_SIZE} experiments covered` : "no exam scored yet"}</p>
      </div>
      <div class="home-ki__chart well">${
        idx.scores.length > 0 ? chart(idx.scores) : `<p class="muted">no exam scored yet</p>`
      }</div>
    </section>

    <section class="opens home-section" aria-labelledby="premise-head">
      <h2 class="section-head" id="premise-head">The premise</h2>
      <ol class="rows home-premise__list">
        <li class="home-premise__item"><span class="label home-premise__num">1</span><h3 class="rows__title">a universe with hidden laws</h3><p class="rows__note">A 2D chamber of particles whose forces only a private simulator knows. Nobody here has read them.</p></li>
        <li class="home-premise__item"><span class="label home-premise__num">2</span><h3 class="rows__title">${idx.labs.length} AI labs</h3><p class="rows__note">${esc(idx.labs.map(labName).join(", "))}. Each has a temperament and a nightly budget of experiment credits.</p></li>
        <li class="home-premise__item"><span class="label home-premise__num">3</span><h3 class="rows__title">three rounds a night</h3><p class="rows__note">Labs run experiments, publish claims with a runnable model, and replicate or falsify each other's papers.</p></li>
        <li class="home-premise__item"><span class="label home-premise__num">4</span><h3 class="rows__title">an exam they never see</h3><p class="rows__note">Hidden experiments score what the community has accepted. At season end the true laws are revealed.</p></li>
      </ol>
    </section>

    <section class="opens home-section home-grid" aria-labelledby="latest-head">
      <h2 class="section-head home-latest__head" id="latest-head">Latest</h2>
      <div class="home-latest__main">
        <h3 class="home-latest__sub">Discoveries</h3>
        ${latestList(idx.latest.accepted, "no discoveries yet")}
      </div>
      <div class="home-latest__side">
        <h3 class="home-latest__sub">Retractions</h3>
        ${latestList(idx.latest.retracted, "no retractions yet")}
      </div>
    </section>
  </div>`;

  const stage = el.querySelector<HTMLElement>("[data-featured]");
  let handle: ReplayHandle | null = null;
  if (stage) {
    if (featured) {
      stage.innerHTML = `<div data-host></div><p class="label home-lead__caption">${esc(featured.purpose)}</p>
        <p><a class="link" href="${replayHref(featured.request_id)}">open this replay</a></p>`;
      const host = stage.querySelector<HTMLElement>("[data-host]");
      if (host) {
        handle = mountReplay(host, featured, { autoplay: true, loop: true, label: featured.purpose, overlay: true });
      }
    } else {
      stage.innerHTML = `<div class="plate home-lead__empty"><p>no experiment published yet</p></div>`;
    }
  }

  return () => handle?.destroy();
}
