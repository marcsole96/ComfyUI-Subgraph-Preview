# ComfyUI-Subgraph-Preview

See your sampler previews on subgraph nodes — without opening the subgraph.

If you collapse a workflow into a subgraph, the live preview disappears: the
subgraph node sits there doing nothing visible while the sampler runs inside
it. This extension draws that preview on the subgraph node itself, and
optionally keeps the final image there after the run finishes.

Front-end only. It adds **no nodes**, no Python dependencies, and no backend
code — just the missing drawing step.

<!-- Add a demo GIF at examples/demo.gif and uncomment:
![Live preview drawn on a subgraph node](examples/demo.gif)
-->

## Why this is needed

ComfyUI's frontend already broadcasts every preview frame to all ancestor
execution ids, so `app.nodePreviewImages[<host locator>]` is *already populated*
while a sampler inside a subgraph runs. The data is there — nothing draws it.

Two things block it on the classic canvas renderer:

- Promoted-preview rendering was only ever implemented in the **Vue Nodes**
  renderer, so canvas users get nothing.
- `showCanvasImagePreview()` bails on subgraph nodes, because
  `SubgraphNode.widgets` is a computed getter that cannot hold a preview widget.

This extension supplies the missing draw step for the canvas renderer.

## Install

**ComfyUI Manager** — search for "Subgraph Preview" and install.

**Manually:**

```bash
git clone https://github.com/marcsole96/ComfyUI-Subgraph-Preview
```

Clone it into `ComfyUI/custom_nodes/`, then restart ComfyUI and refresh the
browser (it ships frontend code, so a hard refresh helps).

## Settings

Under **Settings → LiteGraph → Subgraph**:

| Setting | Default | What it does |
|---|---|---|
| Show generation previews on subgraph nodes | on | Draws the live sampler preview on the subgraph node |
| Keep the final image on subgraph nodes | on | After the run, keeps showing the output image of the deepest interior node that produced one |
| Max preview height on subgraph nodes | 320 | Caps how tall the preview block can grow (96–1024) |

Resize a subgraph node by hand and the extension leaves its height alone from
then on — it only manages a height it set itself.

## Compatibility

Built and tested against **ComfyUI 0.33.0** with **comfyui-frontend-package
1.48.7**, on the classic canvas renderer. In Vue Nodes mode it disables itself,
since that renderer draws promoted previews on its own.

Because it hooks frontend internals rather than a public API, a large frontend
refactor could break it. If that happens, please open an issue.

## How it works

- Hooks `LGraphCanvas.drawNode` rather than `LGraphNode.onDrawBackground`.
  Subgraph node classes define their own `onDrawBackground`, which shadows
  anything installed on `LGraphNode.prototype`, so that hook never fires.
  `drawNode` is a single choke point every node passes through, and the caller
  has already translated the context to the node origin — so the coordinate
  space is exactly what `onDrawBackground` would have received.
- Resolves what to show in three steps: the host node's own fanned-out preview,
  then a walk through interior nodes (up to 8 levels of nesting) for a live
  preview the fan-out missed, then the executed output of the deepest interior
  node that produced images.
- Anchors the preview to the node's *computed* content height, never its current
  height. `node.size` is serialised into the workflow and already includes any
  block that was added, so anchoring to it would fold each preview into the next
  baseline and grow the node without bound across saves and reloads.
- Caches decoded images per node, keyed on the URL set, so the draw loop never
  re-decodes; settings are cached for 250 ms so the settings store isn't hit for
  every node on every frame.
- Dirties only the foreground canvas. Invalidating the background too starves
  the frontend's own preview widget, which defers its `drawImage` into a
  microtask.

## Troubleshooting

Run `__sgpDebug()` in the browser console. It reports whether the draw hook is
installed, and for every subgraph node: its locator id, whether a live preview
is present, how many URLs resolved, draw-call count, decoded image count, and
node size. It then logs every preview frame the backend sends, so you can queue
a run and watch what arrives.

## License

MIT — see [LICENSE](LICENSE).
