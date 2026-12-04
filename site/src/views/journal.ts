import "@ui-sdk/web/segmented-control";
import { loadIndex, type PaperSummary } from "../data";
import { badge, esc, labName, message, NO_DATA, num, paperHref, labHref, type Cleanup, type Route } from "../util";

const FILTERS = ["all", "submitted", "accepted", "contested", "retracted", "superseded"];

/** Calibration at or above 100 reads as ">99"; the exact value stays in the title attribute. */
function calibration(v: number | null): string {
  if (typeof v === "number" && v >= 100) return `<span title="${esc(num(v))}">&gt;99</span>`;
  return esc(num(v));
}

function row(p: PaperSummary): string {
  return `<tr>
    <td data-label="id" class="journal-id">${esc(p.id)}</td>
    <td class="journal-title"><a class="link" href="${paperHref(p.id)}" title="${esc(p.title)}">${esc(p.title)}</a></td>
    <td data-label="lab"><a class="link" href="${labHref(p.lab)}">${esc(labName(p.lab))}</a></td>
    <td data-label="status">${badge(p.status)}</td>
    <td data-label="skill" class="journal-num">${esc(num(p.skill))}</td>
    <td data-label="calibration" class="journal-num">${calibration(p.calibration)}</td>
  </tr>`;
}

export async function render(el: HTMLElement, _route: Route): Promise<Cleanup | void> {
  const idx = await loadIndex();
  if (!idx) {
    el.innerHTML = message("Journal", NO_DATA);
    return;
  }
  const papers = idx.papers;
  el.innerHTML = `<div class="container">
    <header class="page-head">
      <h1 class="display-s">Journal</h1>
      <p class="standfirst">Every paper the labs have submitted, with its status. Acceptance and retraction are mechanical, see the timeline.</p>
    </header>
    <ui-segmented-control class="journal-filter" aria-label="filter by status" default-value="all" data-filter>
      <ui-segmented-control-indicator></ui-segmented-control-indicator>
      ${FILTERS.map((f) => `<ui-segmented-control-item value="${f}">${f}</ui-segmented-control-item>`).join("")}
    </ui-segmented-control>
    <div class="ledger-wrap journal-wrap">
      <table class="ledger journal-table">
        <caption class="visually-hidden">papers by status</caption>
        <thead><tr><th scope="col">id</th><th scope="col">title</th><th scope="col">lab</th><th scope="col">status</th><th scope="col" class="journal-num">skill</th><th scope="col" class="journal-num">calibration</th></tr></thead>
        <tbody data-body></tbody>
      </table>
    </div>
    <p class="empty" data-empty hidden></p>
  </div>`;

  const body = el.querySelector<HTMLElement>("[data-body]")!;
  const empty = el.querySelector<HTMLElement>("[data-empty]")!;
  const filterGroup = el.querySelector<HTMLElement & { value: string }>("[data-filter]")!;
  const markEnd = () => filterGroup.toggleAttribute("data-end", filterGroup.scrollLeft + filterGroup.clientWidth >= filterGroup.scrollWidth - 2);
  filterGroup.addEventListener("scroll", markEnd, { passive: true });
  requestAnimationFrame(markEnd);

  const draw = (filter: string): void => {
    const list = filter === "all" ? papers : papers.filter((p) => p.status === filter);
    body.innerHTML = list.map(row).join("");
    empty.hidden = list.length > 0;
    empty.textContent = papers.length === 0 ? "no papers yet" : "no papers with this status";
  };
  // valuechange also fires for our own programmatic writes (reason "imperative"); draw() is idempotent, so no guard is needed
  filterGroup.addEventListener("valuechange", (e) => {
    draw((e as CustomEvent<{ value: string }>).detail.value || "all");
  });
  draw("all");
  return;
}
