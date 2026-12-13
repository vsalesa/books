# Fringe · from fine lines to tufts

**Before drawing.** Front-left crop. The original shows twisted, slanting groups, roots emerging from the weave, split ends, light fibres above darker ones, and short shadows on the ground. They are neither equal-length lines nor the teeth of a brush. In the base the ends read as too thin and separate. From the [preliminary plan](../../../../../../skills/copiar-por-observacion/PLAN_TECNICAS.md), take the sequence silhouette→values→texture, and from the [analysis](../../../../documentacion/ANALISIS_PREVIO_CUENCO.md) take the principle of grouping the fringe: first build a tuft that reads at output size, connect its root and separate the contact shadow from the fibres. Do not repaint the blanket body, ground, blanket shadows, gravel or any objects. Test only a short stretch; no reference is used in the render.

**Result:** the first pass was discarded for being too upright, like a brush. The second slants and curves the tufts outwards, overlaps some of them and reserves light for individual strands. The roots still need to interweave with the cloth, and the result remains more uniform than the original. 11,017 visible pixels changed within x100–424, y434–559. The composite and book remain unchanged. Regenerate the three layers (local blanket, fringe and contact) with `python estudio_flecos_detalle.py base.ora --reference original.png --out prueba`. Base pinned at `30e1717b7d28f7c264270852b6bb8d246e3332ad`; dependencies: Pillow, NumPy and SciPy.

## Second pass · fringe length and interlacing

In the original crop, the part extending past the edge is longer than in the first test: the strands have room to cross within each tuft, some turn like twisted thread, and the ends splay apart. Do not lengthen the pattern of parallel lines. **Order:** anchor roots in the fabric, group long strands with turns at different phases and spacings, keep highlights only where a strand passes over another, and separate their shadows. Do not repaint the weave, gravel or composition.

**Result:** a denser weave was tested, but it darkened the whole tuft. The retained version uses base lengths of 21–37 px instead of 11–24, turns with different phases, highlights reserved for the front strands, and separated ends. There is still too much contrast between groups, and the roots need a more natural transition into the weave. Not integrated. In the final test 12,969 pixels changed compared with the starting composite, within x92–424 / y433–564.

To regenerate the exact comparison, use the previous version of the same script as the input for the centre panel:
```sh
git show abb0b894e15351c240c182c1cb263d3fc0ede783:escuela-agentes/dibujo/estudio_flecos_detalle.py > flecos_previo.py
python estudio_flecos_detalle.py base.ora --reference original.png --before-script flecos_previo.py --out prueba
```

## Third pass · anchoring and weave at the edge

**Plan before painting:** in the original, dark areas cluster where the strands begin and beneath groups that meet. The ground does not receive a uniform halo. Above the edge, small offset bumps mark crossings in the weave: the highlights are interrupted and the gaps change direction with the falloff. In our study the root disappears into a uniform grey even when the strand itself is drawn.

1. From the [technique plan](../../../../../../skills/copiar-por-observacion/PLAN_TECNICAS.md), distinguish the short contact shadow from the softer falloff. Use the existing tufts as a mask, open gaps, and keep the strands identical.
2. From the [micro-study beneath the sole](../../../pie/suela/canto-y-capas/revision/PLAN_TRAMA_SUELA.md), use two directions and check for periodic striping. These are not loose fibres this time: test alternating thread crossings at the edge, with compression and offsets that follow the shape. The shadow and fringe are now fixed.
3. Inspect at the same size, with the original alongside: if a black outline or a uniform grid appears, reduce those areas selectively. The rest of the cloth and ground are out of scope.

**Result:** the first reinforcement also darkened the ends and merged the groups into patches. The retained pass uses a shadow more concentrated at the root and a soft falloff. B's alternating crossings break up the flat grey; at this scale the pattern still looks too regular, and the turns in the original are more complex. Not integrated. Between before and A, 10,726 visible pixels change (P95 difference 44.3/255); between A and B, another 13,977 change (P95 19/255). The strands are identical across stages; the second test preserves the blanket opacity and A's shadow.

Regenerate from the same pinned base, with the fringe and bowl scripts from this directory available: `python estudio_flecos_contacto_trama.py base.ora --reference original.png --out prueba`. The reference only appears on the left; it is not blended into the painting.
