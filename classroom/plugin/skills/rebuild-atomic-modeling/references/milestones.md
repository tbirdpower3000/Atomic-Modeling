# Rebuild milestones

Reference repo: https://github.com/tbirdpower3000/Atomic-Modeling. "Reference files" are the files in that repo to check science and approach against. Times are for Student level: Explorer needs more time, Advanced less.

Each milestone lists:
- **Science:** the main idea
- **Build:** what to make
- **Done means:** checks for the QC agent
- **Explain-back prompt:** the question the learner answers in their own words

---

## Setup (milestone 0, ~1 period)

There are two ways to work:
- **Claude app only:** Claude builds a single-page app and publishes it as an artifact the learner can open and share. This is the easiest start.
- **GitHub + editor:** the learner creates a repository (an empty one, or a copy of the reference with "Use this template"), serves it locally with `python3 -m http.server 8000`, and publishes with GitHub Pages. This is closer to how real software is made.

**Build:** an empty page with a title, a 3D canvas using three.js r128 (the version the reference uses), and the start of `REBUILD_LOG.md`.
**Done means:** the page loads with no errors in the browser console and shows a slowly rotating test cube. The log exists with the learner's level.
**Explain-back:** What is the difference between the page's HTML, CSS and JavaScript?

## 1. The compass frame (~1-2 periods)

**Science:** Symmetry. A compass rosette of 32 rays at 11.25° steps (360 ÷ 32) has 32-fold rotational symmetry plus mirror lines. The square has side 8 (corners at ±4). The circle of radius 4 touches the square's sides, and the circle through its corners has radius 4√2 ≈ 5.66, the "5.7" circle of the original hand drawing.
**Build:** In 3D, on the floor plane: 32 rays (every 8th solid, the rest dashed), the square, the circles r = 4 and r = 4√2, and an optional 8-circle rosette (radius-2 circles centred 2 from the middle, every 45°). Each layer can be toggled on and off. Camera orbit with mouse and touch. Add the trust-label helper now (Measured / Exact / Computed / Rough guess), since every later number needs one.
**Reference files:** `src/js/00-core.js` (helpers, trust labels), `src/js/10-scene-orbitals.js` (`buildFrame`).
**Done means:** there are exactly 32 rays, 11.25° apart. The outer circle passes through the square's corners. The layer toggles work. Drawing a ray once and rotating it repeatedly makes all 32; nothing is copy-pasted.
**Explain-back:** Why is the outer circle's radius 4 × √2 and not 4?

## 2. Shells and electron configuration (~2 periods)

**Science:** Electrons fill subshells in order of increasing energy (Aufbau: 1s 2s 2p 3s 3p 4s 3d …), with capacity 2(2l+1) per subshell and 2n² per shell. There are real exceptions (Cr, Cu, and others). Slater's rules estimate shell size as n*² ÷ the effective nuclear charge.
**Build:** element data (symbols, names), an electron-configuration function, and shells drawn as spheres scaled with Slater's rules and normalized so carbon's outer shell sits on r = 4. Show full, partly filled and empty shells.
**Reference files:** `src/js/20-element-data.js` (`config`, `shorthand`, `slaterOuter`), `src/js/10-scene-orbitals.js` (`slaterR`, `buildShells`).
**Done means:** the configurations of H, C, Ne, K, Fe, Cr and Cu match the reference, exceptions included. Shell capacities are 2, 8, 18 and 32. Slater radii are labelled Rough guess.
**Explain-back:** Why does potassium start filling 4s before 3d?

## 3. Hydrogen orbitals (~2-3 periods)

**Science:** Hydrogen's electron states are solved exactly. The wavefunction is ψ = R_nl(r) · Y_lm(θ, φ). There are three quantum numbers: n (size and energy), l (shape: s, p, d, f) and m (orientation). The number of nodes is n − 1. In hydrogen, the energy is −13.6 eV ÷ n², whatever l is.
**Build:** an orbital picker (n, l, m), with orbitals shown three ways: a surface shape (coloured by the sign of ψ), a dot cloud sampled from |ψ|², and a radial-probability graph. Add a "Load a subshell" element card that opens the outermost orbital.
**Reference files:** `src/js/40-element-card.js` (`showEl`, `buildShape`, `buildCloud`, `drawRadial`), `src/js/81-spectra-export-share.js` (`psi`).
**Done means:** 1s is a sphere. 2p has two lobes of opposite sign. 3d_z² has a ring. The node counts match n − l − 1 radial and l angular. The radial graph peaks at 1 bohr for 1s. Energies are labelled Exact.
**Explain-back:** What does the dot cloud actually show, and why isn't it an electron's path?

## 4. The periodic table and trends (~2 periods)

**Science:** Periodic trends in atomic size, ionization energy, electronegativity and electron affinity come from effective nuclear charge and shells.
**Build:** an interactive table that colours elements by a chosen property, with a what/why panel for each property. Copy the property data from the reference with its sources. Clicking an element loads it in the Atom view.
**Reference files:** `src/js/20-element-data.js`, `src/js/21-periodic-table.js`.
**Done means:** all 118 elements are in their correct positions, including the lanthanide and actinide rows. Colouring by ionization energy peaks at the noble gases. Every value shows its trust label and source.
**Explain-back:** Why does atomic size shrink across a period even though electrons are being added?

## 5. Light and spectra (~1-2 periods)

**Science:** Electrons jumping between levels emit light at set wavelengths. For hydrogen, 1/λ = R(1/n₁² − 1/n₂²), which gives the Balmer lines (656, 486, 434, 410 nm). Every element has its own fingerprint of lines.
**Build:** a spectrum bar that converts wavelength to colour, with exact hydrogen-like lines and measured lines for other elements copied from the reference (NIST Atomic Spectra Database).
**Reference files:** `src/js/81-spectra-export-share.js` (`nmRGB`, `hLines`, `drawSpec`).
**Done means:** hydrogen's lines come out within 0.1 nm of 656.3, 486.1, 434.0 and 410.2 nm, and are drawn in the right colours. Getting this close needs two corrections: the reduced mass (the nucleus isn't infinitely heavy) and the change from vacuum to air wavelengths (÷ 1.000277), as in the reference's `hLines`. Without them, Hα comes out about 0.2 nm off. That makes a good "predict, then explain" moment.
**Explain-back:** Why does each element give off only certain colours?

## 6. Isotopes and the chart of nuclides (~2 periods)

**Science:** Isotopes have the same Z but a different number of neutrons N. Stable nuclei lie along a "valley of stability", and the rest decay (β−, β+/EC, α, and others). Magic numbers 2, 8, 20, 28, 50, 82 and 126 give extra stability.
**Build:** an isotope selector, a chart of nuclides (N across, Z up) coloured by half-life or decay mode, and the stable-isotope map. Copy the NUBASE2020 and AME2020 data from the reference with its citations.
**Reference files:** `src/js/30-isotope-data.js`, `src/js/31-nuclide-chart.js`, `src/js/32-stability.js`.
**Done means:** carbon-12, carbon-13 and carbon-14 show as stable, stable, and β− with a 5,700-year half-life. Stable nuclei form the valley. Data citations are visible.
**Explain-back:** Why do heavy stable nuclei need more neutrons than protons?

## 7. Inside the nucleus (~1-2 periods)

**Science:** Nuclear radius ≈ 1.2 · A^(1/3) fm. The Woods–Saxon density profile has a soft edge. In the shell model, nucleons fill levels much as electrons do, which explains the magic numbers. Nuclei near magic numbers are spherical; others are deformed.
**Build:** a 3D nucleus of protons and neutrons sampled from a Woods–Saxon profile, with size and shape that change with the isotope.
**Reference files:** `src/js/60-nucleus.js`.
**Done means:** the nucleon count equals A. Radius grows roughly as A^(1/3). Lead-208 (doubly magic) is spherical. The model is labelled Rough guess.
**Explain-back:** How is the nuclear shell model like the electron shell model, and how is it different?

## 8. Fusion, fission and transmutation (~2 periods)

**Science:** Binding energy per nucleon peaks near iron and nickel. Fusing light nuclei or splitting heavy ones releases energy: Q = (mass before − mass after) · c². Elements can be turned into other elements by nuclear reactions; lead to gold is possible but very expensive.
**Build:** a binding-energy curve, a fuse-and-split explorer, and a transmutation route finder (cheapest path between two nuclides through allowed moves), with energy units eV, J, cal and kJ/mol.
**Reference files:** `src/js/61-transmutation.js`, the fission and fusion parts of `src/js/81-spectra-export-share.js` (`Btot`, `Qof`, `fissility`, `fragments`).
**Done means:** the binding-energy curve peaks near A ≈ 56-62. D + T → He-4 + n gives Q ≈ 17.6 MeV. A lead-to-gold route is found and its energy is shown.
**Explain-back:** Why do both fusion and fission release energy?

## 9. Fundamental particles (~1 period)

**Science:** The Standard Model has quarks, leptons and bosons. A proton is uud and a neutron is udd. In beta decay, a down quark changes into an up quark.
**Build:** a particle table with cards, and a view of what is inside a nucleon.
**Reference files:** `src/js/50-particles.js`.
**Done means:** the charges add up (uud = +1, udd = 0), and masses and charges match the reference.
**Explain-back:** What happens to the quarks when a neutron beta-decays?

## 10. Modes, quiz, share and export (~1-2 periods)

**Science:** none new. This milestone covers good software: state in the address so views can be shared, exports for other tools, and checks.
**Build:** mode switching, a short quiz, "copy link to this view" (`#z=11&mode=cloud&n=3&l=0&m=0`), save picture, and CSV export. If using GitHub, add the tests and CI workflow pattern from the reference (`tests/`, `.github/workflows/test.yml`).
**Reference files:** `src/js/80-modes.js`, `src/js/81-spectra-export-share.js` (`viewState`, `applyState`).
**Done means:** opening a copied link restores the same view. The CSV opens in a spreadsheet. Tests run and pass.
**Explain-back:** Why is it useful for the address to store the view?

## 11. Optional, Advanced: GPU Schrödinger solver (~3+ periods)

**Science:** Solving −½∇²ψ + Vψ = Eψ on a 3D grid. Imaginary-time relaxation finds the ground state; real-time evolution shows dynamics. A grid can't capture the cusp at a bare nucleus, so hydrogen comes out a few percent high (−13.4 eV at 128³ against −13.6 eV exact). Richardson extrapolation reduces grid error.
**Build:** a WebGL 2 solver on 64³ and 128³ grids, with volume rendering and an energy readout.
**Reference files:** `src/js/70-gpu-solver.js`, and `python/atomic_modeling/grid3d.py` (the same method in Python, on NumPy, or CuPy on an NVIDIA GPU).
**Done means:** hydrogen 1s at 128³ comes out within 3% of −13.6 eV. The page falls back gracefully without WebGL 2. Results are labelled Computed with the error.
**Explain-back:** Why does a finer grid get closer to the exact answer, and why doesn't it get all the way?

## 12. Optional, Advanced: Quantum Monte Carlo (~3+ periods)

**Science:** Variational and diffusion Monte Carlo estimate many-electron energies with statistical error bars. Helium's exact energy is −2.9037 hartree.
**Build:** VMC and fixed-node DMC for He, Li and Be, with live error bars and ionization energies.
**Reference files:** `src/js/71-monte-carlo.js`, `tests/qmc.test.cjs`.
**Done means:** the DMC helium energy is within 2 error bars of −2.9037 Ha, and the error bar shrinks as samples are added.
**Explain-back:** Why does the answer come with an error bar, and what makes it smaller?

## 13. Optional, Advanced: Python radial solver (~3+ periods)

**Science:** Density-functional theory (LDA, then spin-polarized LSD) on a radial grid gives atoms from hydrogen to krypton. It is checked against the NIST reference tables.
**Build:** the radial solver, the NIST checks with pytest, and a JSON export the web app reads.
**Reference files:** `python/atomic_modeling/radial.py`, `python/tests/test_radial.py`, `python/atomic_modeling/export.py`.
**Done means:** the krypton LDA total energy is within 0.01 Ha of −2750.148, and the tests pass.
**Explain-back:** Why are ionization energies computed as E(ion) − E(atom) rather than read from the top orbital?
