import { loadReveal, type RevealItem } from "../data";
import { esc, num, type Cleanup, type Route } from "../util";

const TAGS = ["discovered", "partly", "missed"];

function row(it: RevealItem): string {
  const tag = TAGS.includes(it.status) ? it.status : "unknown";
  return `<tr>
    <th scope="row">${esc(it.name)}</th>
    <td><span class="reveal-tag" data-tag="${esc(tag)}">${esc(tag)}</span></td>
    <td class="reveal-law">${esc(it.true_law)}</td>
    <td class="reveal-law">${esc(it.believed_law || "none recorded")}</td>
  </tr>`;
}

export async function render(el: HTMLElement, _route: Route): Promise<Cleanup | void> {
  const reveal = await loadReveal();
  if (!reveal) {
    el.innerHTML = `<div class="container reveal">
      <header class="reveal-head">
        <h1 class="display-s">Reveal</h1>
        <p class="standfirst">The laws stay sealed until the season ends.</p>
      </header>
      <div class="reveal-sealed">
        <p class="muted">Once the season is revealed, the true laws appear here beside what each lab believed, term by term.</p>
      </div>
    </div>`;
    return;
  }
  el.innerHTML = `<div class="container reveal">
    <header class="reveal-head">
      <h1 class="display-s">Reveal</h1>
      <p class="standfirst">The true laws beside what each lab believed, term by term.</p>
    </header>
    <div class="figures reveal-score">
      <div class="figure">
        <span class="figure__num">${esc(num(reveal.structural_score, 3))}</span>
        <span class="figure__label">Structural score</span>
      </div>
    </div>
    ${
      reveal.items.length
        ? `<div class="ledger-wrap"><table class="ledger reveal-ledger">
        <thead><tr><th scope="col">Term</th><th scope="col">Status</th><th scope="col">True law</th><th scope="col">Believed law</th></tr></thead>
        <tbody>${reveal.items.map(row).join("")}</tbody>
      </table></div>`
        : `<p class="empty">No terms listed</p>`
    }
  </div>`;
  return;
}
