# Français

**17 agents, one SDLC**

**How Levi Strauss reimagined development on GitHub**

Jenny Patchen, Sr. Director Shared Platforms & Services · Levi Strauss & Co. · GitHub Universe 2026

[YouTube](https://www.youtube.com/watch?v=-GpxKKgoWWg) · 30:07 · 8 novembre 2026 · [Transcript](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.md>)

---

## La même usine, un moteur neuf · [0:21](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=21s)

Elle ouvre sur une histoire que, dit-elle, on n'a peut-être pas entendue. L'économiste Paul David a observé que, lorsque l'électricité est arrivée dans les usines, rien n'a changé. Le sol de l'usine est resté le même. Les façons de travailler sont restées les mêmes. La productivité aussi. On a retiré les moteurs à vapeur, on les a remplacés par des moteurs électriques, et on s'est arrêté là.

Il a fallu des décennies pour que la productivité s'envole. Elle a décollé quand on a enfin réimaginé comment une usine devait fonctionner avec l'électricité. C'est là, dit-elle, que nous en sommes avec les agents.

> « It's the same old factory and a new motor. »

Back Pocket, l'app des stylistes en magasin, a été reconstruit en deux mois et demi. Les agents exécutent, les humains décident, et le flux a été redessiné avant le premier agent.

## En bref

- Levi's n'a pas posé des agents sur l'ancien process. L'équipe a d'abord redessiné le flux, puis a confié l'exécution à des agents et les décisions aux humains.
- Back Pocket est passé de neuf mois à deux mois et demi, soit 72 % plus rapide, avec un objectif de produit : un meilleur outil pour le styliste et une meilleure expérience pour le client, en mois plutôt qu'en années.
- Dix-sept agents spécialisés, un orchestrateur, des MCP vers les outils déjà en place (Jira, Confluence, New Relic, Playwright, Figma). Les gates qualité tournent toujours, dans un ordre fixe, et la sécurité passe en dernier.
- Le coût réel a été le changement : atelier, coach, règles courtes. La vitesse et la qualité ont monté ensemble (+51 % de throughput, +54 % de pass rate, PRs assistées de 26 % à 69 %).
- La leçon qu'elle laisse : ne pas mettre le moteur neuf dans l'ancienne usine.

## Points clés

### 1. Le point de départ est une carte couverte de pain points · [1:48](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=108s)

Back Pocket sert les stylistes en magasin (Endless Aisle, et le lancement en Asie du Sud-Est). À gauche, la carte de l'état actuel, mai 2026, couverte de post-it. À droite, la nouvelle app. Le talk raconte le trajet entre les deux images.

![Carte post-it de l'état actuel à côté de la nouvelle app](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-01-48.jpg>)

> « This talk is about the journey from the first picture to the second, which took us about two and a half months. »

### 2. 72 % plus rapide, pour le styliste et pour le client · [2:25](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=145s)

L'ancienne app a pris neuf mois. La nouvelle, deux mois et demi. Le slide le dit en une ligne : reconstruit en 2,5 mois sur un SDLC agentique sur GitHub. Elle insiste sur le pourquoi : un meilleur outil pour le styliste, une meilleure expérience pour le fan, en mois et non en années.

![72 % plus rapide, avec une styliste en magasin](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-02-25.jpg>)

### 3. Le workflow a été dessiné avant le premier agent · [4:43](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=283s)

Trois jours dans une salle, laptops baissés, produit, engineering, developer velocity et quality engineering. Jour 1 : l'état actuel. Jour 2 : la vision et les outcomes. Jour 3 : les enablers. Le principe affiché : concevoir le flux avant de construire les agents.

![Atelier papier : le workflow avant les agents](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-04-43.jpg>)

> « Since this is the part that most AI talks skip. »

### 4. Douze handoffs, six rôles, des mois · [5:50](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=350s)

Le process redessiné tient en quatre bandes : Plan, Build, Verify, Release. Douze étapes, six rôles, souvent des mois de bout en bout. Les deux pôles longs : écrire la user story (2 à 4 semaines, parfois des mois de coordination) et la QA / régression (environ trois semaines, toujours à la fin). Le slide rend visible que le temps part surtout dans l'attente. La question change : plus « comment faire travailler les humains plus vite », mais « comment arrêter d'attendre ».

![Douze handoffs sur Plan, Build, Verify et Release](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-05-50.jpg>)

> « How do we stop the waiting? »

### 5. Les agents exécutent. Les humains décident. · [7:05](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=425s)

Chaque étape de l'ancien flux est remappée sur un outcome, puis sur quatre colonnes : Outcomes, AI Does, Human Does, Human Decides. L'IA synthétise, rédige, implémente, surveille. L'humain apporte le contexte, juge, gère les parties prenantes. La décision (approuver, rejeter, escalader) reste une colonne à part, pour que la responsabilité ne quitte pas la personne. Séparer « human does » et « human decides » est, dit-elle, l'une des décisions les plus importantes.

![Grille en quatre colonnes : outcomes, AI, humain, décision](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-07-05.jpg>)

> « The human always remains in the driver's seat. »

### 6. Un agent tient sur une carte : trigger, input, action, output, handoff · [9:20](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=560s)

L'exemple fil rouge est l'agent requirements. Outcome : des exigences claires, alignées, transverses. L'IA écrit des exigences testables et capture les dépendances. L'humain apporte les idées et audite. L'humain décide : il priorise et approuve. Avant de coder l'agent, cinq réponses : le déclencheur (une feature request arrive), l'entrée (le ticket et le template de spec), l'action (écrire, et demander quand c'est ambigu), la sortie (des exigences testables), le handoff (un humain merge la PR d'approbation de la spec). Ils utilisent EARS pour que les exigences se prêtent aux tests.

![Carte de l'agent requirements : cinq cases sous la colonne AI Does](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-09-20.jpg>)

### 7. L'architecture : orchestrateur, spécialistes, MCP, moteur Copilot · [11:40](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=700s)

Le diagramme part des outils déjà utilisés (GitHub, Copilot CLI, VS Code). Un orchestrateur route le travail. Dix-sept spécialistes : requirements (spec depuis le ticket), observability (instrumente et investigue), testing (écrit et lance les tests), plus quatorze autres dont sécurité et accessibilité. Les MCP branchent les systèmes existants : Jira pour le travail, New Relic pour la télémétrie, Playwright pour le navigateur, et aussi GitHub, Context7 et Figma. Quand un système change, on change la connexion, pas l'agent. Copilot cloud agent est le moteur : les agents sont des prompts spécialisés qui tournent dessus. Les skills portent les standards, écrits une fois et chargés au runtime.

![Diagramme : outils, orchestrateur, 17 spécialistes, MCP, Copilot cloud agent, skills](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-11-40.jpg>)

> « When these systems change out, we change the connection. We don't change the agent. »

### 8. Un agent est un fichier Markdown, versionné comme du code · [13:05](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=785s)

L'exemple à l'écran est le fichier du requirements agent : un en-tête court, des instructions en texte clair, et les serveurs MCP déclarés dans le profil (Jira, Confluence, GitHub). Le texte clair est voulu : n'importe qui dans l'équipe peut le lire, le comprendre et proposer une amélioration. Le fichier dit ce que l'agent est, ce qu'il peut faire, et ce qu'il ne peut pas faire. Les agents vivent dans un dossier au niveau de l'organisation, donc dans chaque repo, sans setup. Chaque changement passe par une PR, est revu, versionné, auditable. Le même profil sert sur github.com, Copilot CLI et VS Code.

![Fichier Markdown du requirements agent, avec les serveurs MCP](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-13-05.jpg>)

> « An agent of course is really just a markdown file. »

### 9. Deux passages humains, et la sécurité en dernier · [13:30](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=810s)

Sur le slide, les agents sont en bleu, les humains en blanc, les signaux en orange. L'agent requirements ouvre la spec et les tests. Un humain approuve la PR de spec. Copilot cloud agent lance le build et ouvre la PR. Les spécialistes sont souvent optionnels : les 17 ne tournent pas à chaque fois. Les quality gates, eux, tournent toujours, dans cet ordre : tests, accessibilité, performance, code review, sécurité. La sécurité passe en dernier pour voir les changements de tous les autres. Puis l'agent observability, puis un agent de déploiement optionnel, puis de nouveau un humain pour reviewer et merger avant la prod. La télémétrie New Relic referme la boucle. Elle le souligne : le humain n'intervient vraiment qu'à deux endroits.

![Chaîne de la spec jusqu'à la prod, avec le retour de télémétrie](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-13-30.jpg>)

### 10. Ce que le reviewer voit : un commit étiqueté par agent · [16:20](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=980s)

L'exemple est l'historique de la migration Next.js du portail développeur. Le plan initial, puis des commits étiquetés : tests, accessibilité, performance, code review, sécurité. Chaque agent pousse un correctif. Un résumé consolidé, pas visible sur cette page, dit à l'ingénieur ce qui a changé. C'est lui qui approuve et merge.

![Historique de commits de la PR, un correctif étiqueté par agent](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-16-20.jpg>)

### 11. Les standards vivent une fois, le catalogue grandit aux bords · [17:35](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1055s)

Quatre cartes. Sécurité : OWASP et CVE, scans de secrets, correctifs par sévérité. Accessibilité : WCAG 2.2 AA, vérifiée dans un vrai navigateur avec Playwright, corrigée dans la PR. Performance : Core Web Vitals mesurés, jamais estimés, puis corrigés. Observabilité : l'instrumentation manquante est ajoutée, New Relic par défaut. L'idée : un nouveau repo démarre déjà aligné, plutôt que de compter sur l'ingénieur pour « se souvenir » d'appliquer le standard.

![Quatre cartes : sécurité, accessibilité, performance, observabilité](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-17-35.jpg>)

### 12. Dix starter kits, et des freins dans la CI · [17:45](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1065s)

La stratégie d'agents avance avec la stratégie de repos. Dix starter kits, dont neuf pour les langages courants chez Levi's, de TypeScript à Swift. Ils posent dès le premier jour la CI, la doc et les runbooks, plus `agents.md` et les instructions Copilot. « You can only go as fast as you have good brakes » : dependency review, tests, couverture, préflight New Relic sur chaque PR. Copilot agentic auto-fix enquête sur un échec de CI et pousse une proposition dans la PR. Pour les repos existants, un agent compare au template, voit les écarts, et ouvre des PR pour approbation.

![Un nouveau repo démarre agent-ready, avec 10 starter kits](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-17-45.jpg>)

### 13. Un marketplace interne, noté par ceux qui s'en servent · [20:08](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1208s)

Quatre étagères : custom agents, skills, prompts, serveurs MCP. Au moment du talk : 24 agents, 19 skills, 15 serveurs MCP, disponibles pour chaque ingénieur, partagés dans VS Code et GitHub, installables en un clic. Les utilisateurs notent et commentent, pour pousser la réutilisation plutôt que la réécriture.

![Portail interne : liste d'agents notés, 24 agents, 19 skills, 15 MCP](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-20-08.jpg>)

### 14. Quatre règles, assez courtes pour clore une dispute · [23:45](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1425s)

L'outillage a été la partie facile. Le changement de rôle a été le gros du travail. Avant l'atelier, une pré-lecture (y compris Gartner et McKinsey) pour autoriser un vrai redessin, pas un incrément. Un principal engineer en IA est assis dans les stand-ups, sur le chat, en coaching. La formation se fait sur leur code, pas dans un sandbox. Des office hours developer velocity, un hackathon où chaque équipe devait utiliser l'IA (une partie est déjà en prod), une conférence interne prévue.

Les règles affichées : les humains portent le jugement, les agents l'exécution, et on réserve les gens au travail ambigu. Le contexte vit là où les agents peuvent le voir : le repo et le ticket durent, le chat non (pas encore, au moment de Back Pocket). Même barre pour les agents et les humains. Tout est auditable : chaque action d'agent et chaque override humain est loggé.

![Quatre principes : jugement, contexte, même barre, audit](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-23-45.jpg>)

> « Context lives where agents can see it. The repo and the ticket are durable. Chat is not. »

### 15. Vitesse et qualité montent ensemble · [26:05](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1565s)

Elle cite un livre blanc Korn Ferry : ce sont souvent les plus performants qui peinent à adopter l'IA, parce qu'il faut désapprendre ce qui a fait leur carrière. Le stand-up ne sert plus au statut : on y parle des décisions et des exceptions. Les chiffres, qu'ils n'attendaient pas si tôt : +51 % de throughput (ils craignaient une baisse le temps de l'adaptation), +54 % de pass rate, et la part de PRs assistées par IA de 26 % à 69 % sur cette courte fenêtre, avec 100 % comme cible. Elle pose elle-même le doute : plus de throughput n'est pas plus de valeur si les agents produisent pour produire. Le contre-argument qu'elle retient est le produit : le MVP est sorti beaucoup plus vite, et le pass rate a monté en même temps. Les deux courbes qui montent ensemble sont, dit-elle, l'exception.

![+51 % de throughput, +54 % de pass rate, PRs assistées de 26 % à 69 %](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-26-05.jpg>)

Le parallèle des agents a été abandonné : chacun écrivait sur la branche et ça créait des conflits de merge. Ils sont passés à des commentaires, puis un helper agent en bout de chaîne lit les commentaires et applique les correctifs. L'ambiguïté est remontée tôt, par design, parce qu'un agent avance avec confiance et livre autre chose que l'intention. L'atelier de trois jours (plus autant de préparation) a marché, et elle l'a depuis refait en trois heures avec de nouvelles squads.

### 16. Retour à Back Pocket · [29:15](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1755s)

Le slide de fin reprend les deux images : la carte de pain points, puis l'app en magasin. 72 %. La demande qu'elle laisse avant de construire des agents : réimaginer le process d'abord. En 1873, Levi's a réimaginé le vêtement de travail. Cette année, le logiciel.

![Closing : de la carte post-it à l'app en magasin](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-29-15.jpg>)

> « Don't put the new motor in the old factory. »

## Questions ouvertes

- Le helper agent qui lit les commentaires de plusieurs spécialistes : comment tranche-t-il quand deux agents se contredisent, et est-ce que l'ingénieur voit encore le désaccord ou seulement le correctif fusionné ?
- Le passage de 26 % à 69 % de PRs assistées mesure l'usage. Elle pose elle-même la question de la valeur. Qu'est-ce qui, dans leurs chiffres, sépare « plus de diffs » et « un meilleur produit en magasin » au-delà du délai du MVP et du pass rate ?
- L'atelier tient maintenant en trois heures. Les squads onboardées ainsi tiennent-elles les mêmes gates (sécurité en dernier, deux approbations humaines, audit de chaque override) que l'équipe Back Pocket après trois jours ?

# English

**17 agents, one SDLC**

**How Levi Strauss reimagined development on GitHub**

Jenny Patchen, Sr. Director Shared Platforms & Services · Levi Strauss & Co. · GitHub Universe 2026

[YouTube](https://www.youtube.com/watch?v=-GpxKKgoWWg) · 30:07 · 8 November 2026 · [Transcript](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.md>)

---

## The same factory, a new motor · [0:21](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=21s)

She opens with a story she says you may not have heard. Economist Paul David noticed that when electricity first reached the factories, nothing changed. The floor stayed the same. The ways of working stayed the same. So did productivity. They took out the steam motors, replaced them with electric motors, and stopped there.

It took decades for productivity to surge. It took off once people finally reimagined how a factory should work with electricity. That, she says, is where we are with agents.

> « It's the same old factory and a new motor. »

Back Pocket, the in-store stylist app, was rebuilt in two and a half months. Agents execute, humans decide, and the workflow was redrawn before the first agent.

## In brief

- Levi's did not drop agents onto the old process. The team redesigned the flow first, then gave execution to agents and decisions to humans.
- Back Pocket went from nine months to two and a half, 72% faster, with a product goal: a better tool for the stylist and a better experience for the customer, in months rather than years.
- Seventeen specialist agents, one orchestrator, and MCPs to the tools already in place (Jira, Confluence, New Relic, Playwright, Figma). The quality gates still run, in a fixed order, and security goes last.
- The real cost was the change: the workshop, a coach, short rules. Speed and quality rose together (+51% throughput, +54% pass rate, AI-assisted PRs from 26% to 69%).
- The lesson she leaves: don't put the new motor in the old factory.

## Key points

### 1. The starting point is a wall covered in pain points · [1:48](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=108s)

Back Pocket serves the stylists on the store floor (Endless Aisle, and the Southeast Asia launch). On the left, the current-state map from May 2026, covered in sticky notes. On the right, the new app. The talk is the journey between the two pictures.

![Sticky-note map of the current state beside the new app](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-01-48.jpg>)

> « This talk is about the journey from the first picture to the second, which took us about two and a half months. »

### 2. 72% faster, for the stylist and for the customer · [2:25](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=145s)

The old app took nine months. The new one, two and a half. The slide says it in one line: rebuilt in 2.5 months on an agentic SDLC on GitHub. She insists on the why: a better tool for the stylist, a better experience for the fan, in months rather than years.

![72% faster, with a stylist on the store floor](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-02-25.jpg>)

### 3. The workflow was drawn before the first agent · [4:43](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=283s)

Three days in a room, laptops down, with product, engineering, developer velocity, and quality engineering. Day 1: the current state. Day 2: the vision and the outcomes. Day 3: the enablers. The principle on the wall: design the flow before building any agents.

![Paper workshop: the workflow before the agents](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-04-43.jpg>)

> « Since this is the part that most AI talks skip. »

### 4. Twelve handoffs, six roles, months · [5:50](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=350s)

The redesigned process fits in four bands: Plan, Build, Verify, Release. Twelve steps, six roles, often months end to end. The two long poles: writing the user story (2 to 4 weeks, sometimes months of coordination) and QA / regression (about three weeks, always at the end). The slide makes it visible that time is mostly spent waiting. The question changes, from how to make humans work faster to how to stop the waiting.

![Twelve handoffs across Plan, Build, Verify, and Release](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-05-50.jpg>)

> « How do we stop the waiting? »

### 5. Agents execute. Humans decide. · [7:05](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=425s)

Each step of the old flow is remapped onto an outcome, then onto four columns: Outcomes, AI Does, Human Does, Human Decides. AI synthesizes, drafts, implements, and monitors. The human brings context, judges, and manages stakeholders. The decision (approve, reject, escalate) stays in its own column, so accountability never leaves the person. Separating "human does" from "human decides" is, she says, one of the most important decisions.

![Four-column grid: outcomes, AI, human, decision](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-07-05.jpg>)

> « The human always remains in the driver's seat. »

### 6. An agent fits on one card: trigger, input, action, output, handoff · [9:20](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=560s)

The through-line example is the requirements agent. Outcome: clear, aligned, cross-team requirements. AI writes testable requirements and captures dependencies. The human brings the ideas and audits. The human decides: they prioritize and approve. Before coding the agent, five answers: the trigger (a feature request arrives), the input (the ticket and the spec template), the action (write, and ask when it is ambiguous), the output (testable requirements), the handoff (a human merges the spec-approval PR). They use EARS so the requirements lend themselves to tests.

![Requirements-agent card: five boxes under the AI Does column](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-09-20.jpg>)

### 7. The architecture: orchestrator, specialists, MCP, Copilot engine · [11:40](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=700s)

The diagram starts from the tools already in use (GitHub, Copilot CLI, VS Code). An orchestrator routes the work. Seventeen specialists: requirements (spec from the ticket), observability (instruments and investigates), testing (writes and runs the tests), plus fourteen others, including security and accessibility. MCPs connect the existing systems: Jira for the work, New Relic for telemetry, Playwright for the browser, and also GitHub, Context7, and Figma. When a system changes, you change the connection, not the agent. Copilot cloud agent is the engine: the agents are specialized prompts that run on it. Skills carry the standards, written once and loaded at runtime.

![Diagram: tools, orchestrator, 17 specialists, MCP, Copilot cloud agent, skills](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-11-40.jpg>)

> « When these systems change out, we change the connection. We don't change the agent. »

### 8. An agent is a Markdown file, versioned like code · [13:05](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=785s)

The file on screen is the requirements agent: a short header, plain-language instructions, and the MCP servers declared in the profile (Jira, Confluence, GitHub). The plain language is deliberate: anyone on the team can read it, understand it, and propose an improvement. The file says what the agent is, what it can do, and what it cannot do. Agents live in a folder at the organization level, so they are in every repo, with no setup. Every change goes through a PR, is reviewed, versioned, and auditable. The same profile works on github.com, Copilot CLI, and VS Code.

![Markdown file of the requirements agent, with the MCP servers](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-13-05.jpg>)

> « An agent of course is really just a markdown file. »

### 9. Two human gates, and security last · [13:30](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=810s)

On the slide, agents are blue, humans are white, signals are orange. The requirements agent opens the spec and the tests. A human approves the spec PR. Copilot cloud agent starts the build and opens the PR. Specialists are often optional: the 17 do not run every time. The quality gates always run, in this order: tests, accessibility, performance, code review, security. Security goes last so it can see everyone else's changes. Then the observability agent, then an optional deploy agent, then a human again to review and merge before production. New Relic telemetry closes the loop. She underlines it: a human really steps in at only two places.

![Chain from spec to production, with the telemetry loop](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-13-30.jpg>)

### 10. What the reviewer sees: a commit labeled by agent · [16:20](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=980s)

The example is the commit history of the developer portal's Next.js migration. The initial plan, then labeled commits: tests, accessibility, performance, code review, security. Each agent pushes a fix. A consolidated summary, not visible on this page, tells the engineer what changed. The engineer approves and merges.

![PR commit history, one fix labeled per agent](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-16-20.jpg>)

### 11. Standards live once, and the catalog grows at the edges · [17:35](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1055s)

Four cards. Security: OWASP and CVEs, secret scans, fixes by severity. Accessibility: WCAG 2.2 AA, checked in a real browser with Playwright, fixed in the PR. Performance: Core Web Vitals measured, never estimated, then fixed. Observability: missing instrumentation is added, New Relic by default. The idea: a new repo starts already aligned, rather than counting on the engineer to "remember" to apply the standard.

![Four cards: security, accessibility, performance, observability](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-17-35.jpg>)

### 12. Ten starter kits, and brakes in CI · [17:45](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1065s)

The agent strategy moves with the repo strategy. Ten starter kits, nine of them for the languages common at Levi's, from TypeScript to Swift. From day one they set up CI, docs, and runbooks, plus `agents.md` and the Copilot instructions. "You can only go as fast as you have good brakes": dependency review, tests, coverage, a New Relic preflight on every PR. Copilot agentic auto-fix investigates a CI failure and pushes a proposal into the PR. For existing repos, an agent compares against the template, sees the gaps, and opens PRs for approval.

![A new repo starts agent-ready, with 10 starter kits](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-17-45.jpg>)

### 13. An internal marketplace, rated by the people who use it · [20:08](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1208s)

Four shelves: custom agents, skills, prompts, MCP servers. At the time of the talk: 24 agents, 19 skills, 15 MCP servers, available to every engineer, shared in VS Code and GitHub, installable in one click. Users rate and comment, to push reuse rather than rewriting.

![Internal portal: a rated agent list, 24 agents, 19 skills, 15 MCP](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-20-08.jpg>)

### 14. Four rules, short enough to settle an argument · [23:45](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1425s)

The tooling was the easy part. The role change was most of the work. Before the workshop, a pre-read (including Gartner and McKinsey) so the team could redesign for real, not just increment. A principal AI engineer sits in the stand-ups, on chat, coaching. Training happens on their own code, not in a sandbox. Developer-velocity office hours, a hackathon where every team had to use AI (some of it is already in production), and an internal conference planned.

The rules on the slide: humans carry judgment, agents carry execution, and people are reserved for ambiguous work. Context lives where agents can see it: the repo and the ticket last, chat does not (not yet, at the time of Back Pocket). The same bar for agents and humans. Everything is auditable: every agent action and every human override is logged.

![Four principles: judgment, context, the same bar, audit](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-23-45.jpg>)

> « Context lives where agents can see it. The repo and the ticket are durable. Chat is not. »

### 15. Speed and quality rise together · [26:05](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1565s)

She cites a Korn Ferry white paper: it is often the highest performers who struggle to adopt AI, because they have to unlearn what made their career. The stand-up is no longer for status: it is for decisions and exceptions. The numbers, earlier than they expected: +51% throughput (they feared a drop while people adapted), +54% pass rate, and the share of AI-assisted PRs from 26% to 69% in that short window, with 100% as the target. She raises the doubt herself: more throughput is not more value if agents produce for the sake of producing. The counter she keeps is the product: the MVP shipped much faster, and the pass rate rose at the same time. Two curves rising together are, she says, the exception.

![+51% throughput, +54% pass rate, AI-assisted PRs from 26% to 69%](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-26-05.jpg>)

Running the agents in parallel was abandoned: each one wrote on the branch and it created merge conflicts. They switched to comments, then a helper agent at the end of the chain reads the comments and applies the fixes. Ambiguity is raised early, by design, because an agent moves forward with confidence and ships something other than the intent. The three-day workshop (plus as much preparation) worked, and she has since rerun it in three hours with new squads.

### 16. Back to Back Pocket · [29:15](https://www.youtube.com/watch?v=-GpxKKgoWWg&t=1755s)

The closing slide returns to the two pictures: the pain-point map, then the app on the store floor. 72%. The ask she leaves before anyone builds agents: reimagine the process first. In 1873, Levi's reimagined workwear. This year, the software.

![Closing: from the sticky-note map to the app on the store floor](<17 agents, one SDLC How Levi Strauss reimagined development on GitHub.frames/frame-29-15.jpg>)

> « Don't put the new motor in the old factory. »

## Open questions

- The helper agent that reads comments from several specialists: how does it decide when two agents contradict each other, and does the engineer still see the disagreement, or only the merged fix?
- The move from 26% to 69% AI-assisted PRs measures usage. She raises the question of value herself. In their numbers, what separates "more diffs" from "a better product on the store floor", beyond the MVP timeline and the pass rate?
- The workshop now fits in three hours. Do the squads onboarded that way hold the same gates (security last, two human approvals, an audit of every override) as the Back Pocket team after three days?
