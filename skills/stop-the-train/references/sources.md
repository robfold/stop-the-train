# Sources

## Practice

The rules were set while one person ran agent work through review steps: purchase requests, generated documents, skill releases, and installs. Most of those review steps first worked as stations that the work rolled through.

Some rules came from something that happened:

| Rule | What happened |
|---|---|
| Hold names its wait ([decisions.md](decisions.md)) | An agent tried to end its turn on a promise of next steps. A stop hook refused the exit until the turn ended in work done, a scheduled wake-up, or a multiple-choice question. A promise is not a decision. |
| Hold names its wait | An install stopped on a policy-change check because a setting had been changed outside the managed path. It stayed on hold, with the owner's choice as the named wait, until the owner chose to keep the setting and record it. |
| The bar comes before the work (step 2) | A browser hook refused to open a new workspace without a named profile. The check ran before the stage opened, so no work had to be thrown away. |
| Break each gate once ([gatekeepers.md](gatekeepers.md)) | A generated agreement carried another person's name. A machine comparison against the source record stopped it at the fourth step, before it went out. That is the kind of defect worth planting on purpose. |
| A gate that can only say Go is a station | Before a batch of skills went public, the leak check found private names that a helper agent had written into the tests. The check stopped the push, and the names were removed first. |
| Never route around a closed gate | A content guard refused an agent's attempt to link a skill into another account's folder. The agent did not look for another way in; the owner read the change and made the link by hand. |
| People decide outward steps, as themselves | The first design of a purchase board put a person at every gate. The owner moved the routine gates to machine checks, so people see only the rows that do not match and decide the steps that spend money. |
| The ledger comes first, and a patrol reads it ([team.md](team.md)) | Several agent teams worked without a written line or gates. Each agent started a stage, ended its turn, and lost the work; the owner's complaint was that they "start and forget, start and forget". Nothing outside the conversation said what was open. |
| The patrol runs a cheap check and wakes the owner only when there is something to do ([team.md](team.md)) | The first patrols woke every team's owner on a fixed interval, all on the same clock: about 3,200 agent wakes a day, most with nothing to act on. On the day the rule changed, a shared password vault logged the agents out at 14:05. The owner's question was why something kept patrolling; the answer chosen was to wake only when there is work. |
| Past nine workers, split off a sub-team ([team.md](team.md)) | Leaders with more direct workers than they could read in one pass lost track of some of them. Moving workers to another team broke their context; a middle lead inside the same team kept it. |

The others were set in advance, for a stated reason:

| Rule | Reason |
|---|---|
| The doer does not judge | People who did the work are attached to it, and whoever approved the start is the least likely to stop it (see Reading). |
| Things, not status | A status line can always be written; a file, an output, or a record either exists or does not. |
| Promote what passed | Anything rebuilt after the gate is a different thing from what the gate checked. |
| Sunk cost is not a reason | What was spent is gone either way; only the next stage's spend is being decided. |
| Gates add checks, not authority | A gate decides whether the work is ready, not whether the agent may act outside its permissions. |
| Compare values, not presence ([gate-card.md](gate-card.md)) | "The field exists" and "the counts match" pass work whose values are wrong. |
| Check as the receiver ([gatekeepers.md](gatekeepers.md)) | An owner or admin account sees what the receiver cannot, so it passes gates the receiver would fail. |
| Measure after the last gate ([decisions.md](decisions.md)) | A line that is never measured keeps its first, untested gates. |
| A worker gets context only through the gate's deliverables ([team.md](team.md)) | What the gate checked is the only context anyone vouched for. A worker that reads the leader's conversation picks up decisions no gate looked at. |
| The leader above reads, it does not judge ([team.md](team.md)) | A judge above the team is the first Go-giver again, and the furthest from the deliverables. |
| Forecasts are kept and compared with actual ([team.md](team.md)) | A forecast that is overwritten cannot show that it creeps (see Reading, Schmidt). |

## Reading

These sections were read on O'Reilly Learning for this skill. The books are about developing physical products and releasing software. Applying them to coding agents is this skill's own reading; the authors do not make that claim.

| Source | Sections read | Where it shows up here |
|---|---|---|
| Jeffrey B. Schmidt, "Gate Decisions: The Key to Managing Risk During New Product Development", Ch. 21 in Kenneth B. Kahn (ed.), *The PDMA Handbook of New Product Development*, 2nd ed. (Wiley, 2004) | 21.1 Introduction, 21.2 Gates Types and Their Components, 21.3 Why Are Good Gate Decisions Vital?, 21.4 Improving Gate Decisions, 21.5 Summary | The express-train picture of review points, quoted from Robert G. Cooper (the skill's name and its first failure). Deliverables, criteria, and decisions as the parts of a gate; rigid and flexible gates; must-meet and should-meet criteria ([gate-card.md](gate-card.md)). Criteria set by the judges, in advance and in writing (step 2). Judges separate from doers, and the first Go-giver as the least likely to stop the work ([gatekeepers.md](gatekeepers.md)). Several judges over one; written review with the deliverables sent ahead. More gates for novel work and closer to launch (sizing). Go, stop, and hold; slow and weak decisions; two kinds of error; creeping forecasts; sunk cost ([decisions.md](decisions.md)). |
| Robert G. Cooper, "New Products: What Separates the Winners from the Losers and What Drives Success", Ch. 1 in Charles H. Noble and Ludwig Bstieler (eds.), *The PDMA Handbook of Innovation and New Product Development*, 4th ed. (Wiley, 2023) | 1.5.1 A Multistage, Disciplined Idea-to-Launch Gated Process; 1.5.2 Portfolio Management to Make the Right R&D Investment Decisions; 1.5.4 Integrating Agile Development into the NP Process | A gate before each stage, as the quality-control and Go/Kill point, with the two questions it asks ([decisions.md](decisions.md)). Gates that commit resources, and weak work killed so its resources move to better work ([gate-card.md](gate-card.md)). Lite and XPress versions for smaller, lower-risk work (step 1). No consistent criteria and no will to kill as the usual failures of project evaluation (rules). |
| Jez Humble and David Farley, *Continuous Delivery* (Addison-Wesley, 2010) | Ch. 5 Anatomy of the Deployment Pipeline: Deployment Pipeline Practices (Only Build Your Binaries Once; If Any Part of the Pipeline Fails, Stop the Line), The Commit Stage, The Automated Acceptance Test Gate, Manual Testing, Nonfunctional Testing | Promote the exact artifact that passed (step 5). Stop the line when any stage fails ([decisions.md](decisions.md)). Automated gates first; a person decides only where the result is a judgement call ([gatekeepers.md](gatekeepers.md)). A pipeline that makes the right thing easier than routing around it (rules). |
| Johanna Rothman, *Manage Your Project Portfolio*, 2nd ed. (Pragmatic Bookshelf, 2016) | Ch. 4 Evaluate Your Projects: Decide to Commit, Kill, or Transform the Project; Kill a Project (with Don't Recommit Because of Sunk Cost); How to Kill a Project and Keep It Dead; Kill Doomed Projects | A Kill stops all activity; cleanup is short and bounded; parked work is reviewed on a schedule; sunk cost is no reason to recommit; "90 percent done" ([decisions.md](decisions.md)). Rothman counts phase-gate among serial life cycles that give no data on value until late. This skill reads that as the reason gates judge pieces that work end to end, not finished layers. |

Not used: Robert G. Cooper's own books, which are not in the O'Reilly catalog, and any decision outcome beyond those in the sections above. Stage-Gate® is a registered trademark of R.G. Cooper & Associates and Stage-Gate International; this skill is not affiliated with them.

## Related skills

- [show-the-proof](https://github.com/robfold/show-the-proof): the pull-request body that carries a gate's evidence.
