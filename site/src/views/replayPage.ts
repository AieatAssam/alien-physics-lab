import { loadReplay } from "../data";
import { mountReplay, type ReplayHandle } from "../replay";
import { esc, labHref, labName, message, type Cleanup, type Route } from "../util";

export async function render(el: HTMLElement, route: Route): Promise<Cleanup | void> {
  const rid = route.params.join("/");
  if (!rid) {
    el.innerHTML = message("Replay", "No request id given.");
    return;
  }
  const data = await loadReplay(rid);
  if (!data) {
    el.innerHTML = message("Replay", `No published replay for ${rid}.`);
    return;
  }
  const purpose = data.purpose || "experiment";
  el.innerHTML = `<div class="container replaypage">
    <header class="replaypage-head">
      <h1 class="display-s replaypage-title${(data.purpose ?? "").length > 80 ? " replaypage-title--long" : ""}">${esc(purpose)}</h1>
      ${data.lab ? `<p class="standfirst">Run by <a class="link" href="${labHref(data.lab)}">${esc(labName(data.lab))}</a>.</p>` : ""}
    </header>
    <div class="replaypage-layout">
      <div class="replaypage-main">
        <div class="plate replaypage-plate"><div data-host></div></div>
      </div>
      <aside class="replaypage-side">
        <p class="label">Request</p>
        <p class="replaypage-id">${esc(data.request_id)}</p>
      </aside>
    </div>
  </div>`;
  const host = el.querySelector<HTMLElement>("[data-host]")!;
  const handle: ReplayHandle = mountReplay(host, data, {
    label: data.purpose,
    overlay: false,
    autoplay: true,
  });
  return () => handle.destroy();
}
