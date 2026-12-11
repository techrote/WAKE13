# Artwork intake and production contract

The Dot's existing entsta-maps workflows are upstream and remain untouched. Treat the collection as an independent stream of environment concepts, cutouts, backing reconstruction, and alternate-state experiments. WAKE13 selects and adapts copies or local pinned inputs in its own workstream.

The initial exact snapshot is [entsta-maps 948e30e4b10892b59e7ea07709ff48aeee9af4a7](https://github.com/techrote/entsta-maps/tree/948e30e4b10892b59e7ea07709ff48aeee9af4a7), tree 878f25bdffb69be94b29cf82f3b98c0c14563c9e. The six inputs in [assets/manifest.json](../../assets/manifest.json) carry their exact relative path, Git blob SHA, byte count, native dimensions and maturity status. Do not replace them with mutable branch URLs.

Run `python tools/assets.py` from the repository root to retrieve the exact original files locally. The script validates the Git blob SHA (including the Git object header), size and PNG header before publishing a local file. It refuses unexpected or invalid source metadata and does not modify the art repository.

## Qualification gates for a playable environment

1. Preserve source art, prompt and transformation history. Record rights status.
2. Establish consistent perspective and a real room plan; define connections, view directions, scale and permitted paths.
3. Author object variants against a common registered backing; isolate shadows and verify partial opacity with contrasting mattes.
4. Define stable layer origin, pixel bounds, object pivot, interaction polygons and state transitions.
5. Verify visually at native scale and game viewport; examine halos, ghosting, clipping, occlusion, transition discontinuities and lighting changes.
6. Author independent physical geometry for any drone-accessible region. Test that remote manipulation changes the human view.
7. Package qualified derived assets and record export hydration and licence evidence. Do not commit unreviewed raw images or invent missing normals/depth.

The Cartographer’s Wake pair is a useful optical-state demonstration; it is not a calibrated physical transmission model or an in-scene registered fixture. The White Keel Yard crane, Quiet Aperture yoke and Fossil Exchange bridge are useful future interaction candidates, not currently implemented mechanisms.
