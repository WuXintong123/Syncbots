# Upgrade Skill

`upgrade-llvm-dependencies/` contains the Skill used by SyncBots, including
`SKILL.md`, repository conventions, repair playbooks, and preflight helpers.
The shared harness loads it from this checkout and temporarily exposes it to
the repair repository. No personal absolute installation path is required.
Category2's paper configuration disables this Skill; category1 and SyncBots use it.
The harness, rather than the Skill, owns experiment validation budgets.
