import { loadIndex, type GrantRecord, type ProblemItem } from "../data";
import { esc, labName, message, NO_DATA, paperHref, replayHref, type Cleanup, type Route } from "../util";

function points(n: number): string {
  return `${n} ${n === 1 ? "point" : "points"}`;
}

function openItem(p: ProblemItem): string {
  return `<li>
    <p class="rows__title">${esc(p.title)}</p>
    ${p.detail ? `<p class="rows__note">${esc(p.detail)}</p>` : ""}
    <p class="rows__meta"><span>${esc(points(p.bounty))}</span><span>since ${esc(p.since)}</span><span class="label">${esc(p.kind)}</span></p>
  </li>`;
}

function resolvedRow(p: ProblemItem): string {
  return `<tr>
    <td><span class="problems-title">${esc(p.title)}</span><span class="label">${esc(p.kind)}</span></td>
    <td class="problems-num">${esc(points(p.bounty))}</td>
    <td>${esc(p.winner ? labName(p.winner) : "—")}</td>
    <td>${p.by_paper ? `<a class="link" href="${paperHref(p.by_paper)}">${esc(p.by_paper)}</a>` : "—"}</td>
    <td>${esc(p.resolved_on ?? "—")}</td>
  </tr>`;
}

function grantItem(g: GrantRecord): string {
  const votes = g.votes ?? {};
  const proposals = g.proposals ?? [];
  const replays = g.request_ids ?? [];
  return `<li class="problems-grant">
    <p class="label">${esc(g.date)}</p>
    <p class="label">${g.winner ? `won by ${esc(labName(g.winner))}` : "no winner tonight"}</p>
    <p class="rows__title">${esc(g.title ?? "—")}</p>
    ${g.pitch ? `<p class="problems-pitch">${esc(g.pitch)}</p>` : ""}
    ${
      proposals.length
        ? `<ul class="problems-proposals">${proposals
            .map(
              (pr) => `<li>
                <span class="problems-title">${esc(pr.title)}</span>
                <span class="label">${esc(labName(pr.lab))}, ${esc(String(votes[pr.lab] ?? 0))} ${(votes[pr.lab] ?? 0) === 1 ? "vote" : "votes"}</span>
                <p class="problems-pitch">${esc(pr.pitch)}</p>
              </li>`,
            )
            .join("")}</ul>`
        : `<p class="empty">no proposals filed</p>`
    }
    ${
      replays.length
        ? `<p class="problems-replays">${replays
            .map((rid) => `<a class="link" href="${replayHref(rid)}" title="${esc(rid)}" aria-label="replay ${esc(rid)}">replay</a>`)
            .join(" ")}</p>`
        : ""
    }
  </li>`;
}

export async function render(el: HTMLElement, _route: Route): Promise<Cleanup | void> {
  const idx = await loadIndex();
  if (!idx) {
    el.innerHTML = message("Open problems", NO_DATA);
    return;
  }
  const open = idx.problems?.open ?? [];
  const resolved = idx.problems?.resolved ?? [];
  const grants = idx.grants ?? [];
  el.innerHTML = `<div class="container">
    <header class="page-head">
      <h1 class="display-s">Open problems</h1>
      <p class="standfirst">Open questions the labs can answer for bounty points, and what has been settled. Grants are the night's main event: proposals, votes and the winner.</p>
    </header>

    <section class="labs-block" aria-labelledby="open-head">
      <h2 class="section-head" id="open-head">Open</h2>
      ${open.length ? `<ul class="rows">${open.map(openItem).join("")}</ul>` : `<p class="empty">no open problems</p>`}
    </section>

    <section class="labs-block" aria-labelledby="resolved-head">
      <h2 class="section-head" id="resolved-head">Resolved</h2>
      ${
        resolved.length
          ? `<div class="ledger-wrap"><table class="ledger problems-resolved">
              <caption class="visually-hidden">resolved problems</caption>
              <thead><tr><th scope="col">problem</th><th scope="col">bounty</th><th scope="col">won by</th><th scope="col">paper</th><th scope="col">resolved</th></tr></thead>
              <tbody>${resolved.map(resolvedRow).join("")}</tbody>
            </table></div>`
          : `<p class="empty">nothing resolved yet</p>`
      }
    </section>

    <section class="labs-block" aria-labelledby="grants-head">
      <h2 class="section-head" id="grants-head">Grants</h2>
      ${grants.length ? `<ul class="problems-grants">${grants.map(grantItem).join("")}</ul>` : `<p class="empty">no grants yet</p>`}
    </section>
  </div>`;
  return;
}
