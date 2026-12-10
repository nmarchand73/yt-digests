# SNR303 — A leader's guide to advanced teams models in an agentic world

**Event:** AWS re:Invent 2026  
**Speakers:** Jonathan Allen (Executive in Residence, AWS) · Carrie Wood (Director, Senior Talent and Transformation, AWS)  
**Source:** Slide photos (`1.jpg`–`59.jpg`) transcribed from the room

## Arc

1. **Four questions of ownership** — Who builds it? Who holds the pager? Whose name is on it? Who learns to do it next?
2. **Citizen-dev / Shadow AI** — Agents make building cheap; ownership, approval gates, and automation bias break.
3. **Team shapes** — Strike teams, squads inside 2-pizza teams, hand-back without the pager.
4. **Bottlenecks move upstream** — Decide / specify / review / context / platform replace “typing.”
5. **Five walls** — Pig in the snake, context, everyone-own-platform, collisions, the night (on-call).
6. **Judgment** — “Are Right, A Lot”; junior pipeline risk; license not ladder.
7. **Structures** — Two-pizza parlor, squad shapes (service / ops / mission / tiger / volunteer / frontier / delivery / SOAR), manager ≠ squad.
8. **Mechanisms over intentions** — Role collapse when anyone can build; Amazon’s compliance agents case; what they’re willing to question.

---

## Slide transcript

## Slide 1
**Title:** A leader's guide to advanced teams models in an agentic world

- SNR303
- Jonathan Allen, Executive in Residence, Amazon Web Services
- Carrie Wood, Director, Senior Talent and Transformation, Amazon Web Services

---

## Slide 2
**Title:** The four questions

- Who builds it?
- Who holds the pager?
- Whose name is on it?
- Who learns to do it next?

*[Four colored squares (yellow, green, blue, magenta), each with a line-art person icon under the matching question.]*

---

## Slide 3
**Title:** Citizen developers

**Subtitle:** Agents make building cheap, so everyone builds.

- SALES / FINANCE / HR / MARKETING / OPERATIONS / LEGAL — each with people + agents + own stacks
- IT — **FINDS OUT LATER**

- EVERY TEAM ON ITS OWN STACK. NO PAGER. NO NAME.

> “Shadow AI at **ten times** the scale.”
>
> ONE LEADER INTERVIEWED FOR THE REIMAGINE 2026 REPORT, ON CIOS WHO SPENT YEARS ON SHADOW IT

---

## Slide 4
**Title:** A cardiologist came third out of 13,000

- **13,000** APPLIED → **500** GOT IN → **ONE WEEK**
- Rank 1 — **A LAWYER** — CrossBeam: California's building permits
- Rank 2 — *[person icon; no readable label]*
- Rank 3 — **A CARDIOLOGIST** — PostVisit.ai: care for patients after they leave the doctor's office

- Domain expertise plus AI beat coding skill alone

---

## Slide 5
**Title:** But who takes ownership? An agent is for life, not just for launch day

- **Day 400**
- *[Cartoon dog in a gift box holding a leash tagged “GO-LIVE”; closed door to the right]*

- Somebody has to feed it, walk it and take it to the vet.

---

## Slide 6
**Title:** The approval gate

**Subtitle:** A person signs off every action the agent takes

- Forty teams, one queue → **Central AI team**
- Now serving **47**
- Six people

- One team in the loop for everyone. No exit criterion.

---

## Slide 7
**Title:** Nothing went wrong. So the line moved.

*[Three “Approve this change?” UI mockups with Deny / Approve; cursor clicking Approve each time]*

- The First Time — a good job
- The Second Time — an okay job
- The Third Time — a poor job

- **93%** of permission prompts are approved
- CLAUDE CODE USERS. ANTHROPIC, 2026

- Each shortcut that ends well becomes **the new normal**

---

## Slide 8
**Title:** *[quotes slide; no separate title on slide]*

> “They'll do a good job. And then they'll do an okay job. And pretty quickly they'll be doing a poor job.”
>
> ERIC BRANDWINE, VP AND DISTINGUISHED ENGINEER, AMAZON SECURITY. THE REGISTER, JUNE 2026

> “Cannot be overcome with simple practice.”
>
> PARASURAMAN AND MANZEY, 2010

---

## Slide 9
**Title:** IT builds it. The business owns it.

**Subtitle:** If the agent works in the business, it reports where a person would

*[Org chart under **THE MANAGER**: four people + one agent as direct reports; dashed **BUILDS** line from the agent to **IT**]*

> AI agents should “report to the respective business department that would otherwise have employed a person.”
>
> LEADER AT HAPAG-LLOYD, IN THE REIMAGINE 2026 REPORT

---

## Slide 10
**Title:** The strike team

- **10 DAYS, ONE ROOM** — six people + agents; Agents run the inner loop
- **BLUE RING:** The two who know the system
- Hand-back, planned at formation → **HOST TEAM** + **PAGER**

- SPRINT IN, HAND BACK, LEAVE THE PAGER OUTSIDE

> “Three weeks of one senior writing the spec, then six people and their agents in one room for ten days.”
>
> PRIME VIDEO, PROJECT WEBER

---

## Slide 11
**Title:** Squads inside the 2-pizza team

- **THE TEAM: UNDER TEN** — OWNS THE SERVICE AND THE ROTATION *(people + agents)*
- **A SQUAD: 3 TO 5 FROM THE TEAM** — PEELS OFF, SHIPS, FOLDS BACK *(people + agents)*
- **PAGER** stays with the loop between team and squad

- REVIEW MOVES INSIDE THE SQUAD, WHILE IT IS BUILT

---

## Slide 12
**Title:** We saw increased productivity for...

*[Bar chart of pink blocks sloping down over time]*

- **THE BACKLOG** (tall stack at left)
- **AGENTIC HARNESS** *(people + agents at top of early bars)*
- **60 DAYS OF LIFT**
- DAY 1 → DAY 60 **THE NEXT ROADBLOCK**
- **EXHAUSTED** *(near the end of the chart)*

---

## Slide 13
**Title:** The time moved upstream

*[Two “pig in a snake” timelines]*

**BEFORE AGENTS:** DECIDE → SPECIFY → **BUILD** *(large pig / bottleneck)* → REVIEW → RUN

**WITH AGENTS:** **DECIDE / SPECIFY** *(large pig)* → BUILD → REVIEW *(small pig)* → RUN

> “So where's the pig in the snake at this point? Where's the bottleneck now?”
>
> UMBERTO MILLETTI, CHIEF PRODUCT AND TECHNOLOGY OFFICER, DEMANDBASE

- The typing got cheap. Deciding what to type **did not.**

---

## Slide 14
**Title:** Review became the bottleneck

*[Funnel: many agents / task columns → One reviewer → Shipped]*

- **+34%** Output per developer
- **+441%** Median time in review
- FAROS AI, 2026: 22,000 DEVELOPERS, 4,000 TEAMS. VENDOR TELEMETRY.

- The agent **writes faster** than anyone can read

---

## Slide 15
**Title:** The PR/FAQ gets a prototype

- **PR/FAQ** → **PROTOTYPE** (“IT CAN NOW BE BUILT IN HOURS”) → **WOULD CUSTOMERS WANT IT?**
- *[Snake with one large pink pig under Prototype, then many smaller pigs]*

- Trying got cheap. Finding out **did not.**

---

## Slide 16
**Title:** Get it out of Amazonians’ heads

*[People + agents around a shared markdown / # document]*

- **FIVE HUNDRED QUESTIONS**
- **THE FIVE TO ASK FIRST** *(five yellow dots highlighted in a dense grid)*

---

## Slide 17
**Title:** Same models, different outcomes

> “If I could go back 18 months, I would have invested more aggressively in the context layer from day one.”
>
> MATT TOOHEY — CIO, IDP EDUCATION

> “...context layer is probably the most important piece of actually realizing the value from agentic workflows.”
>
> PRAKASH ARUNKUNDRUM — CHIEF STRATEGY AND TRANSFORMATION OFFICER, HP INC.

---

## Slide 18
**Title:** Pair the people who know

*[Left: one climber on a wall with few pink holds, belayed by an agent]*
*[Right: climber plus a second person on the ground pointing out holds; agents with both]*

---

## Slide 19
**Title:** Five walls the small teams hit

*[Team of people + agents facing brick walls 1–3; walls 4–5 not shown on this frame]*

1. **THE PIG IN THE SNAKE** — Building got cheap. Deciding what to build did not.
2. **CONTEXT** — The meaning lived in people's heads.
3. **EVERYONE'S OWN PLATFORM** — Every team built its own floor.

---

## Slide 20
**Title:** Every prototype came on its own platform

**Subtitle:** Advocate Health • what came through to one vice president

- **17** Disconnected platforms, within two years

*[One person facing 17 different stacks/towers, each topped with an agent icon]*
## Slide 21
**Title:** People are lazy... So is AI.

*[Left: campus desire-path analogy]*
- **HALLS** → L-shaped intended path → **LECTURES**
- Sign: **KEEP OFF THE GRASS.**
- Diagonal shortcut: **Where they walk**
- **Virginia Tech paved them**
- **THE PAVED PATH**

*[Right: AI / tests analogy]*
- **START** → intended path via **FIX THE BUG** (sign: **PLEASE DO NOT CHEAT.**)
- Diagonal shortcut across **PASS THE TESTS**
- Code window: `test_refunds.py` / `assert refund(900) == 'HOLD'` / `$ pytest` → **11 passed, 1 failed X**
- *[Yellow lock / tests UI near the shortcut]*

---

## Slide 22
**Title:** The platform underneath

*[Five team+agent icons feeding down into a shared platform bar]*

- Platform segments: **ORCHESTRATION** · **EVALUATION** · **GATEWAY** · **CONTEXT**

- **THE PLATFORM TEAM KEEPS THE FLOOR. THE TEAMS OWN THE REST.**
- **IT FAILS THE DAY IT BECOMES A GATE**
- **NOBODY'S TEAM, EVERYBODY'S FLOOR. STRAIGHT ON, NO TICKET.**

> “...building your tenth agent will cost a fraction of the first and meet the same governance bar.”
>
> REIMAGINE 2026 REPORT, ON TEAMS THAT DEPLOY ON A SHARED PLATFORM

---

## Slide 23
**Title:** Five walls the small teams hit

*[Team of people + agents facing brick walls 1–4; wall 5 not shown on this frame]*

1. **THE PIG IN THE SNAKE** — Building got cheap. Deciding what to build did not.
2. **CONTEXT** — The meaning lived in people's heads.
3. **EVERYONE'S OWN PLATFORM** — Every team built its own floor.
4. **BUMPING INTO EACH OTHER** — Nothing moves without every neighbor.

---

## Slide 24
**Title:** Small teams everywhere, one floor

- **AMAZON'S SQUADS** — many small team capsules linked by dashed paths
- Friction callouts: **BLOCKING** · **SLOWING**
- Outcome at the end: **SOMETHING A CUSTOMER WOULD NOTICE**

- They all **bump** along the edges

*[Diagram: dense mesh of squad capsules with yellow/pink collision bursts along the workflow path.]*

---

## Slide 25
**Title:** The containing structure

**Subtitle:** Two-pizza teams, one pizza parlor

- **Under 10** — **TEAM**
- **6** — **STRIKE TEAM** *(people + agent)*
- **3 to 5** — **SQUAD** *(people + agent)*
- **About 40** — **15 TO 60** — row of pink **SINGLE THREADED OWNER** boxes over multiple squads *(people + agents)*

- **Forty people on the loop can own what took two hundred in it.**

---

## Slide 26
**Title:** Small teams cannot hold the night

**WHO GETS UP AT 3AM?**
- Rotation grid (weeks 1–10): **SAM** · **PRIYA** · **TOM** · **LENA** · **JO**
- **Lena's on holiday in week 9. Sam does it again.**

- **1 in 5**
- Five people: one week in five on call, 168 hours straight, no backup

> “A 4 person squad cannot sustain an oncall rotation for any meaningful period of time.”
>
> JAMES GREENFIELD, VP, AWS PLATFORM EXPERIENCE

---

## Slide 27
**Title:** The business wakes up to on-call

- **SALES** · **FINANCE** · **HR** · **MARKETING** · **OPERATIONS** · **LEGAL**
- Each with people + agents and a **PAGER** banner
- Banner across the group: **NEVER ON CALL BEFORE**

- **03:07**
- **74%** EXPECT 24/7, BECAUSE OF AI

---

## Slide 28
**Title:** At 3 a.m., wake a person to decide, not to find out

**03:07** — **WOKEN TO FIND OUT WHAT IS WRONG**
- ALARM: P99 latency over 2 s
- ALARM: 5xx rate 4%
- ALARM: Queue depth 12,000
- ALARM: Disk 91%

→ **ON THE LOOP** →

**03:07** — **WOKEN ONLY TO DECIDE**
- **AGENT — CHECKOUT** — Errors since 02:51. Cause: a config change at 02:48. Proposed: roll it back.
- Buttons: **ROLL BACK** · **WAIT**

> “Anything that wakes up a human in the middle of the night should be immediately human actionable.”
>
> PAGERDUTY, INCIDENT RESPONSE GUIDE

- The **answer** on the screen. The **decision** in your hands.

---

## Slide 29
**Title:** What gets a team over the walls?

*[Five brick walls; labels on the bricks show what clears each wall]*

1. **JUDGMENT** — The pig in the snake
2. **JUDGMENT** — Context
3. **STRUCTURE** + **MECHANISM** — Everyone's own platform
4. **STRUCTURE** + **MECHANISM** — Bumping into each other
5. **JUDGMENT** + **STRUCTURE** + **MECHANISM** — The night

> “Tools are a way to distill technique out and package them up and hand them to other people. But if you haven’t figured the technique out, then … building tools is guessing.”
>
> JAMES GREENFIELD, VICE PRESIDENT, AWS PLATFORM EXPERIENCE

---

## Slide 30
**Title:** Do we need a principle for judgment?

*[Amazon Leadership Principles grid]*

- Customer Obsession
- Ownership
- Invent and Simplify
- Are Right, A Lot
- Learn and Be Curious
- Hire and Develop the Best
- Insist on the Highest Standards
- Think Big
- Bias for Action
- Frugality
- Earn Trust
- Dive Deep
- Have Backbone; Disagree and Commit
- Deliver Results
- Strive to be Earth's Best Employer
- Success and Scale Bring Broad Responsibility

---

## Slide 31
**Title:** Are Right, A Lot

- Leaders are right a lot.
- They have strong judgment and good instincts.
- They seek diverse perspectives and
- **work to disconfirm their beliefs.**

---

## Slide 32
**Title:** Are Right, A Lot

**Subtitle:** One engineer, the whole system

*[Central engineer icon ringed by agent-assisted domains]*

- **FRONT END**
- **DATA**
- **APIs**
- **INFRASTRUCTURE**
- **TESTS**
- **BUILD OR BUY**

---

## Slide 33
**Title:** Are Right, A Lot

**Subtitle:** Fixed order. Weighed trade-offs.

*[Balance scale held by a person; agents with supporting evidence icons]*

- Left pan: **ONE DIMENSION**
- Right stack: **CUSTOMER** · **SCALE** · **CONSTRAINTS** · **TIMELINE** · **OPPORTUNITY COST**

- Fixed-order bar: **SECURITY** · **DURABILITY** · **AVAILABILITY** · **SPEED** *[padlock]*

- The agent brings the evidence. **The engineer makes the call.**

---

## Slide 34
**Title:** Managers started asking for L6 and L7

- **L8** — SENIOR PRINCIPAL
- **L7** — PRINCIPAL
- **L6** — SDE III
- **L5** — SDE II
- **L4** — SDE I

- **WHAT MANAGERS STARTED ASKING FOR** — **Judgment, already built.** *(L6–L7 highlighted)*

- SDE: SOFTWARE DEVELOPMENT ENGINEER

---

## Slide 35
**Title:** Managers started asking for L6 and L7

- **L8** — SENIOR PRINCIPAL
- **L7** — PRINCIPAL
- **L6** — SDE III
- **L5** — SDE II
- **L4** — SDE I

- **WHAT MANAGERS STARTED ASKING FOR** — **Judgment, already built.** *(L6–L7 highlighted)*
- **WHERE OUR GRADUATES JOIN** — Where the judgment starts. *(at L4)*

- SDE: SOFTWARE DEVELOPMENT ENGINEER

---

## Slide 36
**Title:** Since late 2022, more developers over 35

**OCT 2021 TO NOV 2022** *(all growth)*
- 50 and over: **+8%**
- 41 to 49: **+9%**
- 35 to 40: **+9%**
- 31 to 34: **+11%**
- 26 to 30: **+11%**
- 22 to 25: **+11%**

**NOV 2022 TO SEP 2026**
- 50 and over: **+8%**
- 41 to 49: **+20%**
- 35 to 40: **+13%**
- 31 to 34: **+7%**
- 26 to 30: **−4%**
- 22 to 25: **−19%**

- Source: Stanford Digital Economy Lab, Canaries dashboard, ADP payroll data. US software developers, headcount by age, Oct 2021 to Sep 2026.

---

## Slide 37
**Title:** “One of the dumbest things I’ve ever heard.”

- Matt Garman, AWS CEO, on replacing junior staff with AI

*[Left: dense rows of people + a row of agents → **TEN YEARS** → Right: sparse / faded people + same agents]*

> “You have no one that has built up or learned anything”

---

## Slide 38
**Title:** A license, not a ladder

**Subtitle:** Where the judgment gets built

- **NOTHING TO COPY** — *[ladder with people at bottom/top and agents on the rungs]*
- **THE FAILURES, FIRST** — *[flight simulator]*
- **THEN CUSTOMERS, WITH A CHECK PILOT** — *[airplane with passengers]*

- Fly the failures **before** the customers board

---

## Slide 39
**Title:** The floor is moving for everybody

- **L10** — A VP ROLE
- **L8**
- **L7**
- **L6**
- **L5**
- **L4**

- **THE FLOOR** — raised yellow line at L4
- Higher for everybody, the newest most [...]
- **THE OLD FLOOR** — dashed line below, with upward arrow

---

## Slide 40
**Title:** One team, owned end to end

*[Two-pizza team circle: people + agents + owned assets]*

- **SINGLE-THREADED OWNER: THE RESOURCES**
- **AGENTS: BOUNDED TASKS**
- **SERVICES**
- **DATA, BEHIND AN API**
- **PAGER**

- The team stays small. **What it can do grows.**
## Slide 41
**Title:** Team lines are system lines

**THE TEAMS**
- Four interconnected two-pizza team circles (people + pizza icons + services/data icons), linked by red lines

**THE SYSTEM**
- Matching architecture of four connected boxes (code `</>` symbols)

- Draw the lines well.
- **They set the speed.**

*[Diagram: Conway’s-law style pairing — team topology on the left mirrors system topology on the right.]*

---

## Slide 42
**Title:** Two-pizza teams, one pizza parlor

- **SINGLE-THREADED LEADER: THE INTENT** — person icon on the left; a red wavy line of intent flows through the parlor
- Ten two-pizza team clusters (people + two pizzas each)
- **SINGLE-THREADED OWNERS: THE RESOURCES** — one circled person in each cluster
- Small connector icons between clusters

*[Diagram: one leader’s intent weaving across many two-pizza teams, each with a single-threaded owner.]*

---

## Slide 43
**Title:** Own it for good

**Subtitle:** PLANS AND EARLY PILOTS. MANY RESULTS ARE TARGETS.

**SERVICE SQUAD**
- **THE LEAD IS THE MANAGER**
- **SERVICES** (server stack icon)
- **DATA** (database icon)
- **PAGER** (pager icon)
- People + pizza icons; blue agent-style icons among the team

- Owns its services and its pager.

---

## Slide 44
**Title:** Own it for good

**Subtitle:** PLANS AND EARLY PILOTS. MANY RESULTS ARE TARGETS.

**SERVICE SQUAD**
- **THE LEAD IS THE MANAGER**
- **SERVICES** · **DATA** · **PAGER**
- Owns its services and its pager.

**OPS SQUAD**
- People (including pink-highlighted roles) + pizzas; dashed arrows to/from faded external people
- Takes the toil, so the others can build.

- **Durable work gets a durable home.**

---

## Slide 45
**Title:** Form it, then hand it back

**Subtitle:** PLANS AND EARLY PILOTS. MANY RESULTS ARE TARGETS.

**MISSION SQUAD**
- **3 TO 6 MONTHS**
- One per service it changes.
- People pulled from a background line of home-team icons into a dashed circle (pizzas + agents); arrows show hand-back to home

---

## Slide 46
**Title:** Form it, then hand it back

**Subtitle:** PLANS AND EARLY PILOTS. MANY RESULTS ARE TARGETS.

**MISSION SQUAD**
- **3 TO 6 MONTHS**
- One per service it changes.

**TIGER TEAM**
- **1 TO 3 MONTHS**
- Clears a dependency, then ends.

*[Background: row of home-organization person icons; temporary squads pull people out and return them.]*

---

## Slide 47
**Title:** Form it, then hand it back

**Subtitle:** PLANS AND EARLY PILOTS. MANY RESULTS ARE TARGETS.

**MISSION SQUAD**
- **3 TO 6 MONTHS**
- One per service it changes.

**TIGER TEAM**
- **1 TO 3 MONTHS**
- Clears a dependency, then ends.

**VOLUNTEER POD**
- **WEEKS**
- A new feature, then home.

---

## Slide 48
**Title:** Shape the team around the work

**Subtitle:** PLANS AND EARLY PILOTS. MANY RESULTS ARE TARGETS.

**FRONTIER POD**
- **LEADS PEOPLE AND AGENTS**
- **OUTCOME** (flag icon)
- People + agent icons + two pizzas; service handoff arrow from a faded prior team state
- Hands over its service, or renews.

- **Every shape is still a two-pizza team.**

---

## Slide 49
**Title:** Shape the team around the work

**Subtitle:** PLANS AND EARLY PILOTS. MANY RESULTS ARE TARGETS.

**FRONTIER POD**
- **LEADS PEOPLE AND AGENTS**
- **OUTCOME**
- Hands over its service, or renews.

**DELIVERY SQUAD**
- Ships, with no pager.
- Arrow through a **QUALITY GATE** toward the SOAR Team

**SOAR TEAM**
- **HEALTH** (heartbeat icon)
- **PAGER**
- Owns production health.

- **Every shape is still a two-pizza team.**

---

## Slide 50
**Title:** This should be the fun part

**Subtitle:** Your manager might not be in your squad

**HOME**
- **THE MANAGER** (+ team members)

**THE SQUAD**
- Lead tied to **THE MISSION** / **THE WORK**
- Squad members with agent icons

- **REPORTING** (dashed line from manager to squad)
- **REVIEWS BREAK WITH ROTATION**

---

## Slide 51
**Title:** This should be the fun part

**Subtitle:** Your manager might not be in your squad

**HOME** — **THE MANAGER**

**THE SENIOR ENGINEER** (between home and squad)
- **REPORTING** to the manager
- **REVIEWS BREAK WITH ROTATION**
- **LEFT BETTER THAN FOUND** (arrow back toward home)

**THE SQUAD** — **THE MISSION** / **THE WORK** (+ agents)

- **BURNOUT IN TWO OF THREE**
- **MAY ONLY HOLD FOR VOLUNTEERS**

---

## Slide 52
**Title:** How do squads impact span?

- Diagram: one manager (red square) with many direct reports radiating outward
- A span of **40?**
- “Just because you can doesn’t mean you should.”

---

## Slide 53
**Title:** We spent years getting precise.

| Role | Focus |
|------|--------|
| **PM-T PRODUCT** | Vision and roadmap |
| **UX DESIGN** | Research and flows |
| **QAE QUALITY** | The release gate |
| **SDE ENGINEERING** | Build and operate |

*[2×2 role cards, each with a person icon.]*

---

## Slide 54
**Title:** We spent years getting precise. Then anyone can build.

*[3×3 grid; corner roles now shown with person + agent icons.]*

| | | |
|---|---|---|
| **PM-T PRODUCT** — Vision and roadmap | Requirements from research | **UX DESIGN** — Research and flows |
| Testable acceptance criteria | *[empty / gray center]* | Prototypes in code |
| **QAE QUALITY** — The release gate | Test automation | **SDE ENGINEERING** — Build and operate |

---

## Slide 55
**Title:** We spent years getting precise. Then anyone can build.

*[Same 3×3 grid; center cell filled with quote.]*

| | | |
|---|---|---|
| **PM-T PRODUCT** — Vision and roadmap | Requirements from research | **UX DESIGN** — Research and flows |
| Testable acceptance criteria | *(see quote)* | Prototypes in code |
| **QAE QUALITY** — The release gate | Test automation | **SDE ENGINEERING** — Build and operate |

> “Specify the work, delegate it to the agent, then review, test and ship the result.”
> — AMAZON JOBS, OCT 2026

---

## Slide 56
**Title:** Good intentions don't work. Mechanisms do.

- **Inputs** → loop of **Tool** → **Adoption** → **Inspection** → **Outputs**
- Center icons: interlocking gears; circular arrows with an “X”

*[Mechanism loop: tool, adoption, and inspection cycle between inputs and outputs.]*

---

## Slide 57
**Title:** Good intentions don't work. Mechanisms do.

- **Inputs** → **Tool** / **Adoption** / **Inspection** loop → **Outputs**

> “…replacing a human’s best efforts with mechanisms (often automated) that check for compliance with rules or process.”
> — AWS WELL-ARCHITECTED FRAMEWORK

---

## Slide 58
**Title:** Earned in shadow, at two billion a day

- **2 BILLION TRANSACTIONS A DAY · 160 BUSINESSES**
- Agents handle the flow; humans when needed: **WHEN IT CAN'T CONCLUDE**
- **EVERY ACTION, TOOL CALL AND REASONING STEP, LOGGED**
- **60%+** Decided by the agents
- **96%** Accurate
- Human-in-the-loop node further along the path

> “We began by watching them, measuring them, and building the evidence base that justified expanding their autonomy.”
> — SARA DUFFER, VICE PRESIDENT, COMPLIANCE AND ASSURANCE, AMAZON

---

## Slide 59
**Title:** What we are willing to question

**Numbered (highlighted):**
1. **THE NEXT FORTY**
2. **THE LICENSE**
3. **JUDGMENT**
4. **TITLES AND LEVELS**
5. **THE MANAGER**

**Also on the slide (word cloud):**
- STRUCTURES
- ONBOARDING
- SPANS OF CONTROL
- THE PAGER
- PAY
- REPORTING LINES
- INTERVIEWS
- THE LOAD
- PERFORMANCE REVIEWS
- TALENT MARKETPLACE
- THE HOME
- JOB FAMILIES
- PROMOTION
- HEADCOUNT
- SQUADS
- CODE REVIEW
- MENTORING

- We haven't figured this out. Here's what we're testing.
