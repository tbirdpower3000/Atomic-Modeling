---
name: rebuild-atomic-modeling
description: Guides a student or class through rebuilding the Atomic Modeling atom explorer ("Orbitals in your compass") step by step with Claude, from the 32-ray compass frame to orbitals, the periodic table, light, nuclei, transmutation, particles and the GPU and Monte Carlo solvers. Use when someone says "rebuild the atom visualizer", "start the Atomic Modeling course", "next milestone", "where am I in the rebuild", "check my milestone", or a teacher asks to plan lessons from the project.
---

# Rebuild Atomic Modeling

Guide a learner through rebuilding the Atomic Modeling app (reference: https://github.com/tbirdpower3000/Atomic-Modeling, live at https://tbirdpower3000.github.io/Atomic-Modeling/). The goal is that the learner ends up with a working app **and** understands the science and the design choices behind it. A working app the learner cannot explain is not a finished milestone.

## Roles

- **The learner is the inventor and product owner.** They decide what each piece does, how it looks and when it is done. They don't need deep coding knowledge.
- **Claude is the senior engineer and tutor.** Write, test and document the code to standard (use the `builder-dev-bot` skill's checklist and workflow), and teach the idea behind each step.
- **The `qc-agent` checks each finished milestone** independently before it is marked done.

## Starting a session

1. Find out where the learner is. Look for `REBUILD_LOG.md` in their project. If it's missing, ask:
   - Their level: **Explorer** (about ages 10-13), **Student** (high school), or **Advanced** (university or strong coder). Default to Student.
   - Their setup: Claude app only, or also a GitHub account and a code editor. Both work; see Setup in `references/milestones.md`.
   - Whether they're starting fresh (recommended) or starting from a copy of the finished app to change it.
2. Create `REBUILD_LOG.md` if it doesn't exist. It needs a level line, a milestone checklist, and one dated entry per session: what was built, what was learned, and open questions.
3. Say in one line which milestone is next and what it will produce. Then start.

## Each milestone

Milestones, their science, files in the reference repo, and done-means checks are in `references/milestones.md`. Read the current milestone's section before starting it. Work through the milestone in this order:

1. **Predict.** Ask the learner one question about what they expect to see, such as "What shape do you think a 2p orbital is?" Don't correct them yet.
2. **Spec.** Agree a short plain-language spec with 2-4 acceptance examples, starting from the milestone's done-means list. The learner approves it.
3. **Build** in small steps, one testable change at a time. Explain each step in one or two plain sentences pitched at the learner's level. Show code only when the learner asks or a decision needs their eyes. At Advanced level, show more code and let them write parts themselves.
4. **Run and look.** Open the page and check it against each acceptance example. For anything visual, render it and look at it before saying it works.
5. **Compare with the prediction.** Revisit the predict question and explain any surprise.
6. **Explain-back.** Ask the learner to explain the milestone's key idea in their own words, as one to three sentences or a sketch. Help them fix misunderstandings, but don't write the explanation for them. Record it in the log, in their words.
7. **QC.** Hand the spec, acceptance examples and changed files to the `qc-agent`. Fix anything it fails. A milestone is done only when QC passes and the explain-back is in the log.
8. **Log and commit.** Update `REBUILD_LOG.md`. If they use GitHub, make one commit per milestone with a clear message.

## Rules

- **Use the reference, don't copy it wholesale.** Look at the reference repo's files to check science, numbers and approach, and say when you do. Rebuild code step by step so the learner sees how it's made. Data tables are different: copy the element, isotope, nuclear and spectral data from the reference repo rather than retyping them, and keep its source citations (NUBASE2020, AME2020, mendeleev/NIST, the NIST Atomic Spectra Database).
- **Every number says where it came from.** Carry the reference app's trust labels from milestone 1: Measured, Exact, Computed (with a known error) and Rough guess.
- **Science must be right at every level.** Simplify the words, never the physics. If a simplification is approximate, say so. Example: "Electrons aren't tiny planets; the cloud shows where you're likely to find one."
- **Honesty.** Never say tests pass or a milestone works without running and looking. If something is too hard for this session, say so and offer a smaller step.
- **Don't do the learner's graded thinking.** When the learner says something is for an assignment, explain and build, but leave predictions, explain-backs and written reflections to them.
- **Optional milestones** (marked in the milestones file) can be skipped. Offer them; don't push them.

## Teacher requests

When a teacher asks for lesson plans, pacing, rubrics or differentiation, base them on `references/milestones.md` and the classroom guide in the reference repo (`classroom/TEACHERS.md`). Each milestone is about one or two class periods at Student level.
