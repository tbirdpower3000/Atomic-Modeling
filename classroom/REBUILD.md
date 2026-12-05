# Rebuild Atomic Modeling with Claude: student guide

You're going to rebuild this atom explorer, https://tbirdpower3000.github.io/Atomic-Modeling/, one piece at a time. You're the inventor: you decide what it does and how it looks. Claude writes the code, tests it and explains it, and you learn the science and the software as you go.

## 1. Get set up (10 minutes)

You need a Claude account. A GitHub account is optional but recommended.

**Install the classroom plugin.** Pick one way:

- **From a file:** download [`atomic-modeling-classroom.zip`](atomic-modeling-classroom.zip) from this folder. In the Claude desktop app, open **Customize → Plugins**, choose **Upload plugin**, and pick the .zip.
- **From this repository:** in the Claude desktop app's plugin browser, add a plugin marketplace with the address `tbirdpower3000/Atomic-Modeling`, then install **atomic-modeling-classroom**. In Claude Code, run `/plugin install atomic-modeling-classroom --marketplace tbirdpower3000/Atomic-Modeling`.

The app's menus can change. If a step doesn't match what you see, ask your teacher, or ask Claude how to install a plugin from a file.

**Choose how you'll build:**

- **Claude app only:** Claude builds the page and publishes it for you to open and share. This is the easiest way to start.
- **GitHub (recommended for older students):** make a new empty repository, or click **Use this template** on this repository to start from a copy of the finished app and change it. Turn on GitHub Pages in the repository's settings to get a live link.

## 2. Start

Open a new chat in Claude and say:

> Start the Atomic Modeling rebuild. My level is Student.

The levels are **Explorer** (about ages 10-13), **Student** (high school) and **Advanced** (university or confident coders). Claude starts a `REBUILD_LOG.md` to track your progress. To pick up where you left off next time, say "next milestone".

## 3. The milestones

| # | Milestone | Science |
|---|---|---|
| 0 | Setup | How a web page is built: HTML, CSS and JavaScript |
| 1 | The compass frame | Symmetry: 32 rays at 11.25°, and the circle radius 4√2 ≈ 5.7 |
| 2 | Shells and configuration | The order electrons fill in, and shell sizes from Slater's rules |
| 3 | Hydrogen orbitals | Quantum numbers n, l and m; what the dot cloud means |
| 4 | Periodic table | Trends in size, ionization energy and electronegativity |
| 5 | Light and spectra | Why each element glows in its own colours |
| 6 | Isotopes | The valley of stability, half-lives and magic numbers |
| 7 | Inside the nucleus | Nuclear size and the nuclear shell model |
| 8 | Fusion, fission, transmutation | Binding energy and E = mc² |
| 9 | Fundamental particles | Quarks, leptons, and what happens in beta decay |
| 10 | Share and export | Links that save a view, data export, tests |
| 11-13 | Optional, Advanced | GPU Schrödinger solver, quantum Monte Carlo, Python DFT solver |

Every milestone follows the same loop:

**predict → agree what "done" means → build → run and look → compare with your prediction → explain it back in your own words → QC check → log it.**

A milestone counts as finished only when the QC check passes **and** your own explanation is in the log. Claude won't write that explanation for you, because it's how you (and your teacher) know you learned it.

## Tips

- Say what you want in plain words, like "make the p orbitals glow brighter" or "I want to compare two elements side by side." You don't need to know the code.
- Ask "why?" whenever you like. Claude will explain at your level and point you to something to read.
- If something looks wrong, say so. Checking is part of science.
- Every number in the app says where it came from: Measured, Exact, Computed or Rough guess. Keep that up in your version.
- The data (elements, isotopes, spectra) comes from scientific databases. Claude copies it from this repository with its sources rather than making it up.
