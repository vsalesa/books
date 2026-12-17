# Pilot: learning painting techniques from tutorials

Status: preflight and local integration trial; **no video distillation or promotion into the main skill**. No keys, paid APIs, or GitHub Actions were used.

## What Microsoft publishes

[Resource2Skill](https://microsoft.github.io/Resource2Skill/) turns human-created resources into cards with text, visual evidence, and executable code where applicable. The [official repository](https://github.com/microsoft/Resource2Skill/tree/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866) publishes the engine and five example domains; none covers Krita, GIMP, or painting. At that commit, [the analyzer](https://github.com/microsoft/Resource2Skill/blob/1d562f932f65a7fe7ecfc40f946ad97b4b4dc866/core/analyzer.py) submits the URL and a prompt to Gemini. Results reported for other domains do not demonstrate improvement in painting.

| Primary source | What we want to observe | Current evidence |
|---|---|---|
| [Rusty Nelson: folds and cloth in watercolor](https://www.youtube.com/watch?v=tXaSSnGctJg) | Sequence of washes, valley shape, reserved ridge lights, finishes; distinguishing fold from weave. | Video description checked. Frames and timestamps not yet checked. |
| [Paul Clark: dark shadows and dappled light](https://www.youtube.com/watch?v=Eea_Qe75HgE) | Different edge sharpnesses, grouped shadows, and irregular lights. | Video description checked. Frames and timestamps not yet checked. |
| [Matthew White: dappled shadows, written demonstration and video](https://www.learntopaintwatercolor.com/blog/dappled-shadows-in-watercolor) | Light wash, broad continuous shadow, then darks and accents. | Procedure verified in the artist's own text; do not attribute it to the other two videos. |

## Reproducible result without credentials

With `google-genai`, `python-dotenv`, and `pyyaml` in a temporary environment:

```bash
env -u GEMINI_API_KEY python cli.py batch --domain blender \
  --urls 'https://www.youtube.com/watch?v=tXaSSnGctJg' \
         'https://www.youtube.com/watch?v=Eea_Qe75HgE' \
  --output-dir /tmp/r2s-preflight --dry-run
```

Result: two entries recognized and both marked `skipped`; zero extractions. Blender was used only to check the CLI, not as a painting technique. I also ran the official analyzer without credentials: it requires `GEMINI_API_KEY` before making a call. With a local mock provider, I confirmed that it packages the URL, segment, and prompt and returns text. The 15s–45s values were synthetic integration data, not lesson timestamps.

## Candidate technique and transfer test

**Separate mass, edge, and texture.** First establish a patch of light and a large shadow; then model the valleys without turning each edge into an outline; finally add grain or weave that follows the surface. This is a proposed adaptation of White's written tutorial, not an automatic extraction from the videos.

1. Freeze geometry, rope path, and scale. A: current method. B: separate value masses from contact and weave layers.
2. Compare at page size and in a crop. The form must read at thumbnail size even with the grain layer off. Inspect valleys and transitions: do not soften the contact edge in the same way as the turn of the cloth.
3. Transfer the technique to a different fabric. Do not retain a peak pattern or assume it reproduces the example blanket. Promote it to the central skill only if it works in both cases and can be repeated.
4. If a no-cost audiovisual backend is enabled, start by distilling a short Nelson excerpt: minute/frame, action, purpose, contrast between states, conditions of use, and counterexample. Save our own rules and links; do not add video, frames, or transcripts to the repository.


## Continuing without Gemini: painters' methods and validation

- [Thomas W. Schaller, *Shadows and Light*](https://www.thomaswschaller.com/workshop/29214/shadows-and-light): in transparent watercolor, the brightest light is the reserved paper; darks structure how that light reads. Digital adaptation: set the lights before painting shadows; do not restore a fold by drawing white lines or lifting an entire layer.
- [Joseph Zbukvic, artist statement](https://www.josephzbukvic.com/about-1/): he emphasizes the balance of values, design, color, and atmosphere. I use it as a whole-scene check: a higher-contrast crop is not an improvement if it monopolizes attention in the composition. Checking thumbnails is our adaptation, not a procedure attributed to the artist.
- [Matthew White, written demonstration](https://www.learntopaintwatercolor.com/blog/dappled-shadows-in-watercolor): arrange the lights and a connected shadow shape first; add accents afterward. We apply this to raised wool as a hypothesis, not a literal foliage recipe.

### Trial M2a: front ridge of the blanket

[Comparison of original / A / B with reduced microdetail · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/manta/pliegues-y-volumen/imagenes/MANTA_M2A_MASAS_COMPARATIVA.jpg`) · [Code · ZIP](https://github.com/vsalesa/books/archive/aaefdca3783e81946e144be977d55ebefbd66432.zip) (`escuela-agentes/dibujo/common/ejemplos/cuenco/pruebas/composicion/estudio-global/scripts/prueba_masas_m2a.py`).

B adds a short curved value mass to the cloth layer; it does not change grain, alpha, perimeter, the rest of the drawing, or global contrast. In the measurement window, luminance percentiles P10/P50/P90 go from 131,0/166,5/194,0 to 128,2/161,3/192,9. The crest stays light and the local valley becomes clearer, but the falloff remains too uniform compared with the original, even when detail is reduced. **Kept as a test; M2a remains at 2/4.** A second fabric still needs to be checked before promotion.
