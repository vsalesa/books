# Blanket: folds around the bowl · pre-drawing worksheet

**Objective:** check whether the ridges and valleys organise the volume of the cloth around the bowl without redrawing the rest. A learning exercise; it does not replace the book illustration.

## What to take from the skill before drawing

| Order | Internal source | What to apply and where | Check |
|---|---|---|---|
| 1 | PLAN_TECNICAS.md and ANALISIS_PREVIO_CUENCO.md | Read the entire scene first, then the crops at the same width. Set anchors on the edge of the bowl and the blanket. | Do not adjust the silhouette or position in this test. |
| 2 | TECNICAS_PICTORICAS.md, value masses and glazing | A light ridge and the adjacent midtone, with a darker valley on one side. Broaden the transitions towards the base rather than drawing lines. | It must read in the whole scene as well; a map or zoomed view is not enough. |
| 3 | Upper-tip test: 41b87c9 | Preserve the earlier treatment of that tip without cloning it across every fold. | Not a single pixel may change in that area between before and after. |

## Map observed in the original

- **In front of the bowl:** an oblique ridge opens up as it nears the lower edge. A long hollow appears to its right; the highlight dissolves into the lower plane rather than closing with an edge.
- **Left, inside the arc of the cord:** two lower, oblique, staggered ridges; they are not perfectly parallel. The cord passes in front and hides part of the relief.
- **Behind, towards the right side of the bowl neck:** a wider, softer ridge with a short highlight and a long falloff into shadow. It does not compete with the foreground relief.
- Test the **light and shadow masses** as one variable; keep the grain, outline, front tip and other objects fixed. The area of weave beneath the sole is out of scope. Do not trace reference pixels.

## What was checked afterwards

The first test marked the ridges with bands that were too narrow and bright. The faces were broadened and the brightest values lowered; the front ridge and the valley to its right read better without being underlined. The folds near the cord are still smoother and more regular than in the original; the study is not considered finished and is not included in the base composite. The result has 51,975 differing pixels confined to the cloth in the work area; the front-tip crop and alpha channel were verified as identical.

**Portable rule:** with a cluster of folds, first designate a dominant ridge, secondary ridges and their valleys. Draw faces of different widths, contrasts and falloffs. If the crest shines like a stripe, broaden the midtone plane and reduce the white; do not compensate with more weave. Check the result at reduced size, with no guides, next to the reference.

## Second pass · depth of the valleys

**Before painting:** use the value-mass/glazing recipe in `TECNICAS_PICTORICAS.md`, not the texture recipe. In the original, the valley that starts in front of the bowl is darker than the cloth plane to its right; the valley inside the cord is shorter and shallower. In the first test, the dark side fades too soon and the highlight dominates. Keep the drawing and light of the ridges; test only the intensity of the deepest shadows. Compare at the same width and in the whole scene. If they resemble black cuts, reduce the darkness at the bottom of the valley without moving the falloff.

**Result:** increasing the centre of the valley by a factor of 1.8 without widening its nominal width makes the ridge below the bowl and the falloff to its right easier to distinguish. The test preserves the existing texture and does not add highlights. Comparison with the first-pass layer: the earlier base is unchanged; 31,228 visible pixels get darker in the composite, with a 95th-percentile mean absolute RGB delta of 18/255. The tip and transparency remain unchanged. The shadows in the crop still lack the undulations and breaks of the original fabric; the test was not promoted to the base composite. For comparison, read the floor and edge of the valley separately: reinforce the floor first and keep a gradual transition into the midtone.
