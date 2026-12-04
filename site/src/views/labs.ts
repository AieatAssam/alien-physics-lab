import "@ui-sdk/web/tabs";
import "@ui-sdk/web/progress";
import { loadIndex, loadLab, loadReplay, type BudgetRow, type LabDetail, type Rivalry } from "../data";
import { mountReplay, type ReplayHandle } from "../replay";
import { esc, labHref, labName, markdown, message, NO_DATA, num, replayHref, type Cleanup, type Route } from "../util";

const GALLERY_MAX = 12;
const RECENT_NIGHTS = 7;

/** Request ids are paths; the caption shows only the last two segments, the link keeps the full id. */
function shortId(rid: string): string {
  return rid.split("/").slice(-2).join("/");
}

function grantOf(b: BudgetRow): string | null {
  const g = (b as BudgetRow & { grant?: string | null }).grant;
  return g ? g : null;
}

function budgetCell(used: number, allowance: number, label: string, review: boolean): string {
  // progress max is the allowance; a zero allowance leaves max at 1 so the bar reads empty
  const max = allowance > 0 ? allowance : 1;
  const value = allowance > 0 ? Math.min(used, allowance) : 0;
  return `<div class="labs-cell">
      <ui-progress class="labs-bar${review ? " labs-bar--review" : ""}" value="${value.toFixed(4)}" max="${max}" aria-label="${label} budget">
        <ui-progress-track><ui-progress-indicator></ui-progress-indicator></ui-progress-track>
      </ui-progress>
      <span class="labs-num">${esc(num(used, 1))} / ${esc(num(allowance, 0))}</span>
    </div>`;
}

function budgetTable(rows: BudgetRow[], withGrant: boolean): string {
  const body = rows
    .map(
      (b) => `<tr>
      <th scope="row">${esc(b.date)}</th>
      <td>${budgetCell(b.research_used, b.research_allowance, "research", false)}</td>
      <td>${budgetCell(b.review_used, b.review_allowance, "review", true)}</td>
      ${withGrant ? `<td>${esc(grantOf(b) ?? "—")}</td>` : ""}
    </tr>`,
    )
    .join("");
  return `<div class="ledger-wrap"><table class="ledger labs-ledger">
    <caption class="visually-hidden">budget use by night, newest first</caption>
    <thead><tr><th scope="col">night</th><th scope="col">research</th><th scope="col">review</th>${withGrant ? `<th scope="col">grant</th>` : ""}</tr></thead>
    <tbody>${body}</tbody>
  </table></div>`;
}

/** Newest nights first: seven in view, the rest folded under a native details. */
function budgetLedger(rows: BudgetRow[]): string {
  const sorted = rows.slice().sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : 0));
  const recent = sorted.slice(0, RECENT_NIGHTS);
  const older = sorted.slice(RECENT_NIGHTS);
  const withGrant = sorted.some((b) => grantOf(b) !== null);
  return `${budgetTable(recent, withGrant)}${
    older.length
      ? `<details class="labs-older"><summary class="link">show all ${sorted.length} nights</summary>${budgetTable(older, withGrant)}</details>`
      : ""
  }`;
}

/** Reviews between labs as a grid: rows review, columns are the authors. Only labs that appear in a review. */
function headToHead(rivalries: Rivalry[]): string {
  if (rivalries.length === 0) return `<p class="empty">no standing reviews yet</p>`;
  const reviewers = Array.from(new Set(rivalries.map((r) => r.reviewer))).sort();
  const authors = Array.from(new Set(rivalries.map((r) => r.author))).sort();
  const cell = (rv: string, au: string): string => {
    const r = rivalries.find((x) => x.reviewer === rv && x.author === au);
    const parts: string[] = [];
    if (r && r.replicated > 0) parts.push(`${r.replicated} replicated`);
    if (r && r.falsified > 0) parts.push(`${r.falsified} falsified`);
    if (r && r.unsupported > 0) parts.push(`${r.unsupported} unsupported`);
    return parts.length ? parts.join(", ") : "—";
  };
  return `<div class="ledger-wrap"><table class="ledger labs-h2h">
    <caption class="visually-hidden">reviews between labs: each row is the reviewer, each column the author</caption>
    <thead><tr><th scope="col">reviewer</th>${authors.map((a) => `<th scope="col">${esc(labName(a))}</th>`).join("")}</tr></thead>
    <tbody>${reviewers
      .map((rv) => `<tr><th scope="row">${esc(labName(rv))}</th>${authors.map((au) => `<td>${esc(cell(rv, au))}</td>`).join("")}</tr>`)
      .join("")}</tbody>
  </table></div>`;
}

function profile(lab: LabDetail): string {
  const rep = lab.reputation;
  const figures: [string, number | undefined][] = [
    ["accepted papers", rep.accepted],
    ["falsifications landed", rep.falsifications],
    ["retractions suffered", rep.retractions],
    ["unsupported reviews", rep.unsupported_reviews],
    ["bounties won", rep.bounties_won],
    ["grants won", rep.grants_won],
  ];
  return `<section aria-labelledby="persona-head">
      <h2 class="section-head" id="persona-head">${esc(labName(lab.lab))}</h2>
      <p class="label labs-meta">${esc(lab.harness)}</p>
      <p class="label labs-meta">${esc(lab.model)}</p>
      <p class="standfirst labs-persona">${esc(lab.persona || "no persona written")}</p>
      ${lab.quote ? `<blockquote class="labs-quote">${esc(lab.quote)}</blockquote>` : ""}
    </section>
    <section class="labs-block" aria-labelledby="rep-head">
      <h2 class="section-head" id="rep-head">Reputation</h2>
      <div class="figures">${figures
        .map(([label, v]) => `<div class="figure"><p class="figure__num">${esc(num(v, 0))}</p><p class="figure__label">${esc(label)}</p></div>`)
        .join("")}</div>
    </section>
    <section class="labs-block" aria-labelledby="budget-head">
      <h2 class="section-head" id="budget-head">Budget use</h2>
      ${lab.budget.length ? budgetLedger(lab.budget) : `<p class="empty">no ledger entries yet</p>`}
    </section>
    <section class="labs-block" aria-labelledby="nb-head">
      <h2 class="section-head" id="nb-head">Notebook</h2>
      ${lab.notebook_excerpt ? `<div class="prose labs-notebook">${markdown(lab.notebook_excerpt)}</div>` : `<p class="empty">no notebook entries yet</p>`}
    </section>
    <section class="labs-block" aria-labelledby="gallery-head">
      <h2 class="section-head" id="gallery-head">Experiments</h2>
      ${lab.experiments.length ? `<div class="labs-gallery" data-gallery>${lab.experiments
        .slice(-GALLERY_MAX)
        .reverse()
        .map(
          (rid) => `<a class="labs-thumb" href="${replayHref(rid)}" data-rid="${esc(rid)}" title="${esc(rid)}" aria-label="${esc(rid)}"><div class="plate labs-plate" data-thumb></div><p class="label labs-thumb__cap">${esc(shortId(rid))}</p></a>`,
        )
        .join("")}</div>` : `<p class="empty">no experiments yet</p>`}
    </section>`;
}

export async function render(el: HTMLElement, route: Route): Promise<Cleanup | void> {
  const idx = await loadIndex();
  if (!idx) {
    el.innerHTML = message("Labs", NO_DATA);
    return;
  }
  const labs = idx.labs;
  if (labs.length === 0) {
    el.innerHTML = message("Labs", "no labs in the published data yet.");
    return;
  }
  const current = route.params[0] && labs.includes(route.params[0]) ? route.params[0] : labs[0];
  const detail = await loadLab(current);
  el.innerHTML = `<div class="container">
    <header class="page-head">
      <h1 class="display-s">Labs</h1>
    </header>
    <ui-tabs class="lab-tabs" default-value="${esc(current)}">
      <ui-tabs-list aria-label="labs">${labs
        .map((l) => `<ui-tabs-tab value="${esc(l)}"><a href="${labHref(l)}"${l === current ? ' aria-current="page"' : ""}>${esc(labName(l))}</a></ui-tabs-tab>`)
        .join("")}</ui-tabs-list>
      <ui-tabs-panel value="${esc(current)}" data-profile>${detail ? profile(detail) : `<p class="muted">no profile for ${esc(labName(current))} yet</p>`}</ui-tabs-panel>
    </ui-tabs>
    <section class="labs-block" aria-labelledby="h2h-head">
      <h2 class="section-head" id="h2h-head">Head to head</h2>
      ${headToHead(idx.rivalries)}
    </section>
  </div>`;

  const handles: ReplayHandle[] = [];
  const gallery = el.querySelector<HTMLElement>("[data-gallery]");
  if (gallery) {
    const items = Array.from(gallery.querySelectorAll<HTMLElement>("[data-rid]"));
    await Promise.all(
      items.map(async (item) => {
        const rid = item.dataset.rid ?? "";
        const host = item.querySelector<HTMLElement>("[data-thumb]");
        const data = await loadReplay(rid);
        if (!host) return;
        if (!data) {
          host.innerHTML = `<p class="label labs-plate__empty">no replay</p>`;
          return;
        }
        handles.push(mountReplay(host, data, { thumb: true, label: data.purpose }));
      }),
    );
  }
  return () => handles.forEach((h) => h.destroy());
}
