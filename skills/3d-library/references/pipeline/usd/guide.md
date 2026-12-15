# Assemble revisions with OpenUSD

Use a stage when multiple authors, asset variants or large references need independent revision. Keep the source asset’s public prim path stable. Separate the reusable model, assembly placements and shot-specific overrides. Author a small edit in the intended layer, then inspect where the winning opinion came from before editing a weaker layer.

Reference shared assets by a stable prim path or defined default prim. Use payloads when content should be loadable on demand. Variant sets work for mutually exclusive configurations such as a metal or ceramic finish. Avoid multiplying variants for changes that can live in one parameter. Check resolution of relative texture and layer paths from their authoring layers.

Read stage `metersPerUnit` and `upAxis` and verify the assembled measurements. A stage metadata edit alone cannot correct coordinates authored at another scale. Make the conversion explicit at the asset boundary. For a web target, retain the composed source and export only the selected scene state to the delivery format. Document how animation, variants and shader networks are approximated.

## Try it

Reference a window into three bays. Give one a local frame-colour override. Revise the source mullion width and recompose. Export one selected configuration as a GLB for a viewer.

## Check

All three bays should receive the width change while only one keeps its colour override. Reopen from a different working directory. Inspect unloaded payloads, asset paths, physical scale, frame range and variant selection before comparing the runtime export.

[OpenUSD references](https://openusd.org/release/tut_referencing_layers.html) · [Composition terminology](https://openusd.org/release/glossary.html) · [Linear units](https://openusd.org/release/api/group___usd_geom_linear_units__group.html) · [Stage up axis](https://openusd.org/release/api/group___usd_geom_up_axis__group.html)
