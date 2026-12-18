# SLAB-18 — Apply to Seoyeon Lab

Copy the `src`, `public`, and `architecture-assets` folders into the root of the **public website repository** `seoyeonlab.github.io`, merging folders without replacing existing unrelated files. This package does not modify the private engine. The article uses the previously supplied ArticleLayout frontmatter; an episode number is intentionally omitted until the series numbering is settled.

The SVG figures are ready to display without a Mermaid plugin. PNG variants and Mermaid/DOT source files live under `architecture-assets/content-versioning`. Graphviz DOT is the actual rendering source; Mermaid is a portable companion representation. Keep both in sync when revising the figures. To regenerate, in an authorized environment with Graphviz `dot` and Python CairoSVG installed, run `python architecture-assets/content-versioning/render.py` (optional, not needed to publish).

Run a local Astro build if permitted and inspect the resulting page and figure sizes. Check the existing Data Lifecycle Management link. Review the article, then stage only the new article and image/source folders, commit and push. Public deployment and Notion publication status are not updated by this package.

The public article records the observed initial v001 result without exposing its local path or actual hash; repeat-run and stored-file verification remain pending.
