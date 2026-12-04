import "@ui-sdk/web/button";
import { loadPaper, loadReplay, type Claim, type ReplayData, type Review } from "../data";
import { mountReplay, type ReplayHandle } from "../replay";
import { badge, esc, labHref, labName, markdown, message, NO_DATA, num, replayHref, type Cleanup, type Route } from "../util";

function domainText(c: Claim): string {
  const d = c.domain ?? {};
  const parts: string[] = [];
  if (d.species?.length) parts.push(`species ${d.species.join(" ")}`);
  if (d.r_range?.length === 2) parts.push(`r ${num(d.r_range[0], 1)}–${num(d.r_range[1], 1)}`);
  if (typeof d.max_particles === "number") parts.push(`max particles ${d.max_particles}`);
  return parts.length ? parts.join(", ") : "domain —";
}

/** The page h1 already shows the title, so a paper.md whose first element is an h1 drops it. */
function dropLeadingH1(src: string): string {
  return src.replace(/^\s*#[ \t]+[^\n]*\n?/, "");
}

function evidenceLinks(ids: string[]): string {
  return ids.map((e) => `<a class="link" href="${replayHref(e)}">${esc(e)}</a>`).join(" ");
}

function reviewHtml(r: Review, i: number): string {
  const first = r.evidence[0];
  const more = r.evidence.length || first;
  return `<li class="paper-review">
    <div class="rows__title paper-review__head">
      <a class="link" href="${labHref(r.lab)}">${esc(labName(r.lab))}</a>
      ${badge(r.verdict)}
    </div>
    <p class="rows__note paper-review__comment">${esc(r.comment || "no comment")}</p>
    <div class="rows__meta">${badge(r.standing)}</div>
    ${
      more
        ? `<div class="paper-review__more">
      ${r.evidence.length ? `<p class="paper-ids">${evidenceLinks(r.evidence)}</p>` : ""}
      ${
        first
          ? `<div class="paper-counter"><ui-button><button type="button" class="btn btn-secondary" data-counter="${i}" data-rid="${esc(first)}">play counter-experiment</button></ui-button><div data-counter-host="${i}"></div></div>`
          : ""
      }
    </div>`
        : ""
    }
  </li>`;
}

export async function render(el: HTMLElement, route: Route): Promise<Cleanup | void> {
  const id = route.params[0];
  if (!id) {
    el.innerHTML = message("Paper", "no paper selected.");
    return;
  }
  const paper = await loadPaper(id);
  if (!paper) {
    el.innerHTML = message("Paper", NO_DATA);
    return;
  }

  // the embedded replay is the first evidence id that has a published replay
  const evidence = paper.claims.flatMap((c) => c.evidence);
  let keyReplay: ReplayData | null = null;
  for (const rid of evidence) {
    keyReplay = await loadReplay(rid);
    if (keyReplay) break;
  }

  const longTitle = paper.title.length > 80;

  el.innerHTML = `<div class="container paper">
    <header class="paper-head">
      <h1 class="display-s paper-title${longTitle ? " paper-title--long" : ""}">${esc(paper.title)}</h1>
      <div class="paper-byline">
        <span class="label">${esc(paper.id)}</span>
        <a class="link" href="${labHref(paper.lab)}">${esc(labName(paper.lab))}</a>
        ${badge(paper.status)}
        <span class="label paper-num">Skill ${esc(num(paper.skill))}</span>
        <span class="label paper-num">Calibration ${esc(num(paper.calibration))}</span>
      </div>
    </header>

    <div class="paper-grid">
      <div class="paper-prose">${markdown(dropLeadingH1(paper.markdown || ""))}</div>

      <aside class="paper-rail">
        <section class="opens paper-section" aria-labelledby="ev-head">
          <h2 class="section-head" id="ev-head">Key evidence</h2>
          <div data-key-replay></div>
        </section>

        <section class="opens paper-section" aria-labelledby="claims-head">
          <h2 class="section-head" id="claims-head">Claims</h2>
          ${
            paper.claims.length
              ? `<div class="ledger-wrap"><table class="ledger paper-claims">
              <thead><tr><th scope="col">Claim</th><th scope="col">Domain</th><th scope="col">Predicted error</th><th scope="col">Evidence</th></tr></thead>
              <tbody>${paper.claims
                .map(
                  (c) => `<tr>
                    <td class="paper-claim__statement">${esc(c.statement)}</td>
                    <td class="paper-claim__domain">${esc(domainText(c))}</td>
                    <td class="paper-num">${esc(num(c.predicted_error, 3))}</td>
                    <td class="paper-ids">${c.evidence.length ? evidenceLinks(c.evidence) : "—"}</td>
                  </tr>`,
                )
                .join("")}</tbody>
            </table></div>`
              : `<p class="empty">No claims filed</p>`
          }
        </section>

        <section class="opens paper-section" aria-labelledby="rev-head">
          <h2 class="section-head" id="rev-head">Review thread</h2>
          ${paper.reviews.length ? `<ul class="rows paper-reviews">${paper.reviews.map(reviewHtml).join("")}</ul>` : `<p class="empty">No reviews yet</p>`}
        </section>
      </aside>
    </div>
  </div>`;

  const handles: ReplayHandle[] = [];
  const keyHost = el.querySelector<HTMLElement>("[data-key-replay]");
  if (keyHost) {
    if (keyReplay) {
      keyHost.innerHTML = `<div class="plate paper-plate"><div data-host></div></div><p class="paper-caption">${esc(keyReplay.purpose)}</p>`;
      const host = keyHost.querySelector<HTMLElement>("[data-host]")!;
      handles.push(mountReplay(host, keyReplay, { label: keyReplay.purpose, overlay: true, paper: paper.id }));
    } else {
      keyHost.innerHTML = `<p class="empty">No published replay for this paper's evidence yet</p>`;
    }
  }

  el.querySelectorAll<HTMLButtonElement>("[data-counter]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const rid = btn.dataset.rid ?? "";
      const host = el.querySelector<HTMLElement>(`[data-counter-host="${btn.dataset.counter}"]`);
      if (!host || host.childElementCount > 0) return;
      btn.disabled = true;
      const data = await loadReplay(rid);
      if (!data) {
        host.innerHTML = `<p class="empty">No published replay for ${esc(rid)}</p>`;
        btn.disabled = false;
        return;
      }
      host.className = "paper-counter__host";
      host.innerHTML = `<div class="plate paper-plate"><div data-inner></div></div><p class="paper-caption">${esc(data.purpose)}</p>`;
      handles.push(mountReplay(host.querySelector<HTMLElement>("[data-inner]")!, data, { label: data.purpose, autoplay: true, overlay: false }));
      btn.textContent = "counter-experiment";
    });
  });

  return () => handles.forEach((h) => h.destroy());
}
