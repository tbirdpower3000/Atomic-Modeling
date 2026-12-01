# Teaching with Atomic Modeling

This kit lets students rebuild the [Atomic Modeling](https://tbirdpower3000.github.io/Atomic-Modeling/) atom explorer with Claude, one milestone at a time. Students act as the product owner: they describe what each part should do, and Claude writes, tests and explains the code. The science (orbitals, the periodic table, spectra, nuclei, particles) is the main subject. Software practice (specs, tests, version control) comes along with it.

## What's in the kit

- **`classroom/REBUILD.md`**: the student guide, covering setup, levels and the milestone table.
- **`classroom/atomic-modeling-classroom.zip`**: the Claude plugin students install.
- **`classroom/plugin/`**: the plugin's source. Read `skills/rebuild-atomic-modeling/references/milestones.md` for every milestone's science, build, "done means" checks and explain-back question.
- **The finished app** (this repository): the reference that every milestone is checked against.

## Requirements

- Every student needs their own Claude account with access to plugins in the Claude desktop app. Check what your school's plan allows.
- GitHub is optional. With GitHub, students can work in their own repositories and publish with GitHub Pages. Without it, they work in the Claude app only.
- A modern browser. WebGL 2 is needed only for the optional GPU milestone. Milestones 0-10 use ordinary WebGL, which should run on most school laptops and Chromebooks; try milestone 1 on your devices first.

## Pacing (Student level)

| Weeks | Milestones | Fits with |
|---|---|---|
| 1 | 0-1 | Geometry and symmetry, intro to web pages |
| 2-3 | 2-3 | Electron configuration, quantum numbers |
| 4 | 4-5 | Periodic trends, emission spectra |
| 5-6 | 6-8 | Isotopes, radioactivity, nuclear energy |
| 7 | 9-10 | The Standard Model, sharing and testing |
| Extension | 11-13 | Computational physics and chemistry (advanced or university) |

That assumes about two class periods per week. Explorer level (about ages 10-13) works well on milestones 0-5 alone.

## Assessment

Each milestone leaves evidence in the student's `REBUILD_LOG.md`:

1. **A prediction** made before building.
2. **"Done means" checks** that passed an independent QC review.
3. **An explain-back** in the student's own words. The plugin won't write it for them.

A simple rubric per milestone:

| | 1 | 2 | 3 |
|---|---|---|---|
| Science explanation | Restates words | Correct idea | Correct, and connects to another milestone |
| Prediction vs. result | Missing | Compared | Compared, and explained the difference |
| Product decisions | Accepted defaults | Made some choices | Clear spec with their own acceptance examples |

A short conversation ("show me the 2p orbital and tell me why it has two lobes") checks understanding better than the code does.

## Differentiation

- **Explorer:** fewer milestones, more pictures, more predicting. Claude keeps the explanations short and concrete.
- **Student:** the full path from 0 to 10.
- **Advanced:** students write parts of the code themselves, add the tests and CI, and take on milestones 11-13.

## Academic honesty

The design keeps the thinking with the student: predictions and explain-backs are theirs, and the plugin is told not to write graded reflections. It still can't stop a determined student from getting help elsewhere. Explain-backs done aloud or on paper are the most reliable check.

## Data and credits

Isotope data comes from NUBASE2020 and AME2020, element properties from the mendeleev database (NIST, CRC Handbook, Pyykkö radii), and spectral lines from the NIST Atomic Spectra Database. Full citations are in the main README. Students should keep these credits in their own versions.

## Updating the plugin

After editing anything in `classroom/plugin/`, run `python3 tools/pack_plugin.py` to rebuild the .zip, and raise the version in `classroom/plugin/.claude-plugin/plugin.json`.
