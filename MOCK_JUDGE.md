# Mock Judge Record

## Candidates

| # | Chars | Line |
|---|-------|------|
| A | 121 | Fixed: gravity now applies equally to socks lost in the dryer. Regression: they now fall upward into the neighbor's yard. |
| B | 131 | v2.0.3: Mondays promoted from opt-in to default for all users. Rollback requested 52 times a year; ticket auto-closed as duplicate. |
| C | 142 | **v2.0 known issue (won't fix): mosquitoes. 4.2 billion duplicate reports filed since v1.0, all closed as 'working as intended, see food chain.'** |
| D | 97 | v2.0.1: Wi-Fi now reaches the bathroom. Regression: the bathroom is now the only room it reaches. |
| E | 121 | Deprecated: sleep. Still required 8 hours a day; the opt-out toggle was removed in v1.0 and nobody remembers which build. |
| F | 128 | Moon: unmaintained dependency, last commit 4.5 billion years ago. Tides are a known side effect; marked won't fix, load-bearing. |
| G | 114 | Fixed: oceans leaking 3.7 mm/year. Known issue: the leak is now in the garbage collector, which is also the ocean. |
| H | 129 | Breaking change: aging is now mandatory for all users. The migration guide ships at the end of the process. Rollback unsupported. |
| I | 93 | Known issue: printers. Reported since v1.0 as 'works on my machine'; devs confirm it did not. |

(C's count includes the added "v2.0 " prefix.)

## Scores (1-5 per criterion, in priority order)

| # | 1 Patch note | 2 Laugh | 3 Idea | 4 Straight face | 5 Tight |
|---|---|---|---|---|---|
| A | 4 | 3 | 3 | 4 | 5 |
| B | 4 | 3 | 3 | 4 | 4 |
| C | 5 | 5 | 4 | 5 | 4 |
| D | 4 | 3 | 3 | 4 | 5 |
| E | 3 | 3 | 3 | 3 | 4 |
| F | 4 | 4 | 4 | 4 | 4 |
| G | 4 | 4 | 4 | 3 | 4 |
| H | 4 | 3 | 4 | 4 | 4 |
| I | 3 | 3 | 3 | 4 | 5 |

## Round-robin (decided on first differing criterion)

- C vs A: tie on 1-ish; C wins crit 2 (specific "4.2 billion duplicates" and the food-chain closer vs a familiar sock joke).
- C vs B: C wins crit 1 and 2 (explicit version, status label, closing resolution text).
- C vs F: C wins crit 1 (full ticket-tracker fiction) and 2 (the closing reason is a surprise); F is strong but "load-bearing" is a more borrowed beat.
- C vs G: C wins crit 4; G's last clause drifts into a wordplay punchline.
- C vs H: C wins crit 2; H is true but a known gag about aging.
- C vs D, E, I: C wins crit 1 and 2.
- F vs G, G vs A etc.: F/G rank second and third.

## Verdict

C wins every pairing. It commits to the changelog fiction (version, "known issue", "won't fix", duplicate-report count, canned closure text), and the turn is a specific surprise: the bug tracker's "working as intended" is literally true because mosquitoes are food for other species. It is delivered with a straight engineer's face and fits in one line at 142 characters.
