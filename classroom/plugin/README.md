# Atomic Modeling Classroom plugin

Lets students rebuild the [Atomic Modeling](https://tbirdpower3000.github.io/Atomic-Modeling/) atom explorer step by step with Claude.

| Component | What it does |
|---|---|
| rebuild-atomic-modeling (skill) | The course: 13 milestones from the compass frame to the solvers, each with the science, a build, "done means" checks and an explain-back question |
| builder-dev-bot (skill) | Writes tested, documented code from plain-language descriptions and explains it at the learner's level |
| fractal-symmetry-design-bot (skill) | Reviews and plans designs using symmetry (draw one piece, generate the rest) and recursion |
| qc-agent (agent) | Independently checks each finished milestone, science included, before it counts as done |

In Claude Code: `/plugin install atomic-modeling-classroom --marketplace tbirdpower3000/Atomic-Modeling`

To start, install the plugin and say **"start the Atomic Modeling rebuild"**. No connectors or accounts are needed beyond Claude. GitHub is optional.

See `classroom/TEACHERS.md` and `classroom/REBUILD.md` in the repository.
