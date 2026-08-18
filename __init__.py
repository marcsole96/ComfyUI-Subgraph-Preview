"""ComfyUI-Subgraph-Preview

Front-end only extension. Draws live sampler previews (and, optionally, the
final output image) on subgraph nodes in the parent graph, on the classic
litegraph canvas renderer.

The frontend already broadcasts every preview frame to all ancestor execution
ids, but only the Vue Nodes renderer ever draws them on the host node. This
package supplies the missing drawing step for the canvas renderer.
"""

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
WEB_DIRECTORY = "./web"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
