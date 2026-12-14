# Français

**Livrer plus, en équipe d'un seul**

**Ship more as a team of one with Kiro Crew**

Doug Clauson, Principal PMT · Kiro · AI Code Summit

[YouTube](https://www.youtube.com/watch?v=dhlpFrzDyoU) · 18:38 · 11 décembre 2026 · [Transcript](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.md>)

---

## Qui en tire vraiment tout ? · [0:18](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=18s)

La question est déjà sur le slide : « Who here thinks they're getting everything they can from their agent(s)? » Très peu de mains. Il dit que c'est ce qu'il voit d'habitude, et que c'est la même chose chez Amazon.

![« Who here thinks they're getting everything they can from their agent(s)? »](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-00-18.jpg>)

Le slide « Very different results » est déjà complet à 0:32, et il est encore là quand il parle de l'étude. Trois barres. 1.1 to 1.2×, « Where we started », « 10 to 20% faster, AI added to the old way of working ». 4.5×, « Frontier teams », « Median gain after changing how they work ». 10×+, « Some frontier teams », « Past 10x ». La note dit que les 10 à 20 % sont anecdotiques, et que le 4,5× est une normalized deployment velocity dans des pilotes d'Amazon Stores, source « AWS blog, Frontier teams 2026 ». À l'oral, sur la première barre, il dit 10 à 20 %, 1,1× à 1,2×, quand on greffe l'IA sur le process déjà en place et qu'on ne rétrécit que la génération de code. Pour l'étude de juin, il dit qu'à Amazon Stores les équipes qui ont changé de méthode ont souvent ralenti avant d'accélérer, que la médiane voyait un retour de 4,5× en productivité, précisé comme une vélocité de développement normalisée contre la baseline de la même équipe, et que certaines ont dépassé 10×.

![« Very different results » : 1.1 to 1.2×, 4.5×, 10×+.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-00-32.jpg>)

Le slide d'après pose les deux questions qu'on lui répète. 01, « What are you shipping next? » 02, « Are we doing this right? » Aujourd'hui, c'est la seconde.

![01 « What are you shipping next? » 02 « Are we doing this right? »](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-02-30.jpg>)

> "are we doing this right?"

Il se présente comme product manager sur Kiro. Le bandeau du slide le nomme Principal PMT. Il va montrer comment l'équipe Kiro Crew en est venue à des milliers de PRs par semaine, les leçons du chemin, puis un workshop pour construire sa propre software factory.

## En bref

- Greffer l'IA sur le process déjà en place a donné 1,1× à 1,2×, un chiffre que le slide marque comme anecdotique. Les équipes d'Amazon Stores qui ont changé de méthode sont à 4,5× de médiane, et certaines au-delà de 10×.
- Kiro Crew est open source, né d'une extension interne du CLI. Le slide dit ~40k utilisateurs internes en moins de deux mois. Il dit environ 40 000 nouveaux développeurs Amazon.
- Depuis le 4 août, le slide compte 16,500+ PRs mergées, 3,343 la semaine dernière, 330+ contributeurs, et environ une feature sur dix. Il dit environ 16 500 PRs et plus de 3 000 la semaine dernière.
- Le chemin va d'une session à Ultra Mode. Il dit 50 sessions et plus par personne. Le slide dit que l'orchestrateur en fait tourner jusqu'à environ 50, et que le découpage des corvées est illustratif.
- Le slide met 20 % du temps dans les tests et les checks. Il dit environ 20 % pour les tests. Ils répondent du review record, ils apprennent aux agents à soustraire, et le merge est suivi d'un release gate.

## Points clés

### 1. Kiro s'étend, Crew s'ouvre. · [3:18](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=198s)

Kiro est le système pour planifier, construire et livrer avec des agents. Le slide « Kiro, built to be extended » aligne Kiro IDE, Kiro CLI, Kiro Web, Kiro Mobile et Kiro Crew. Il dit qu'ils y mettent les modèles Anthropic, OpenAI et des open weight, et que les baisses de coût sont répercutées, comme le reste d'AWS.

Crew sert à faire tourner beaucoup d'agents Kiro en même temps, et c'est open source. Le slide dit : « One team extended Kiro CLI. That became Kiro Crew, and we kept it open source », et « ~40k internal users in under 2 months ». À l'oral, pendant la mode OpenClaw, un produit interne qu'il appelle mesh claw a pris environ 40 000 nouveaux développeurs Amazon dans les deux premiers mois. L'équipe Kiro l'a repris, parce qu'il était construit sur Kiro, et l'a publié.

![« Kiro, built to be extended » : IDE, CLI, Web, Mobile, Crew, et ~40k.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-03-18.jpg>)

> "Kiro Crew was built to run many Kiro agents at the same time."

### 2. 16 500 PRs, et une sur dix est une feature. · [5:19](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=319s)

Le slide « How we ship today », « since launch on August 4 », affiche la phrase « If we don't use it and love it, we don't ship it », puis 16,500+ PRs merged since launch, 3,343 PRs merged last week, 330+ contributors, et des barres hebdomadaires de 654 à 3,3 k. La légende dit : « PRs merged per week, from GitHub. About 1 in 10 is a new feature. »

Il dit la même phrase, environ 16 500 PRs mergées par une petite équipe, et plus de 3 000 la semaine dernière. Le 330+ est sur le slide. À l'oral, il parle de contributions venues de l'intérieur et de l'extérieur d'Amazon. Il décrit un plateau dans les hautes centaines, 600 à 800, les premiers mois, puis « you'll see in like 928 », le retour au-dessus du millier, une moyenne qu'il situe autour de 1,2 k, puis un nouveau saut. Sur le graphique, 929 est la barre du 24 août, 1,0 k celle du 31 août, 1,2 k celle du 28 septembre, 1,8 k celle du 26 octobre, et 3,3 k la dernière, alignée sur le 3 343.

Ce qu'ils regardent, dit-il, c'est le nombre de sessions qu'un développeur mène en même temps. Il invite chacun à prendre ce qui peut servir chez lui. Environ une PR sur dix est une feature. Quand on lui parle de 3 300 features dans la semaine, il répond que les 90 % restants sont des tests, des paper cuts sur ce qui est déjà livré, et des bug fixes, ce qui laisse encore des centaines de features sur la période.

![« How we ship today » : 16,500+ PRs, 3,343 la semaine dernière, 330+ contributeurs.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-05-19.jpg>)

> "if we don't use it and love it, then we don't ship it."

### 3. Si vous êtes la boucle, vous êtes le goulot. · [7:15](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=435s)

Le slide « Five stages, and the wall each one hit » surligne les deux premières cartes. La session unique affiche « refactor auth » et « waiting for you ». Les sessions parallèles affichent « like I said, this repo uses pnpm... ». La phrase en dessous : « If you're the only feedback loop, you're the bottleneck. »

Il raconte une session, une personne, puis deux ou trois en parallèle, menées de la même façon, et un plafond. Les agents sont devenus plus rapides avant qu'on puisse suivre. Le 2 à 3 sessions est dit à l'oral. Le slide montre les deux terminaux et la phrase sur le goulot.

![Étapes 1 et 2. « If you're the only feedback loop, you're the bottleneck. »](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-07-15.jpg>)

> "if you make yourself the feedback loop, you are now the bottleneck"

### 4. Un schedule ne sert que si la machine est allumée. · [7:45](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=465s)

L'étape 3 est surlignée. À droite, « Local, on a laptop », « lid closes · cron stops », vers « Remote, how we run it », « always on · schedules keep running ». La phrase : « Schedules need something awake, and you still read every update. »

La mémoire fait qu'une nouvelle session connaît les conventions. Les schedules lancent le travail sans qu'on soit là. Il dit que le remote les a menés entre 10 et 20 sessions, puis à un plateau, parce qu'ils restaient la colle entre les sessions. Le 10 à 20 est dit à l'oral. Le slide dit qu'il faut encore lire chaque mise à jour.

![Étape 3. Le laptop local s'éteint. Le remote reste allumé.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-07-45.jpg>)

> "schedules only help if your machine is on"

### 5. La forme est fixe, alors quelqu'un replanifie. · [8:50](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=530s)

L'étape 4, « A pipeline », est surlignée. En haut : Triage, Implement, Review, Merge. En dessous, le cas qui casse la ligne : « triage small fix », « implement cause spans 3 modules », « a person splits it and replans ». La phrase : « The shape is fixed, so a person plans again. »

Il parle d'une chaîne d'assemblage, pas d'une CI/CD. Il vient de l'aérospatiale : la chaîne tient quand le travail est standard. Il dit que ça les a menés vers 20, 30, 40 sessions, jusqu'à ce que quelqu'un débloque, relance, replanifie. Ces nombres sont dits. Le slide montre la forme fixe et la personne qui reprend le plan.

![Étape 4. « The shape is fixed, so a person plans again. »](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-08-50.jpg>)

> "software doesn't follow the exact same path every time"

### 6. Ultra Mode met un agent au-dessus des agents. · [9:37](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=577s)

Ultra Mode est encore en developer preview, derrière un feature flag. Le code est ouvert, et il dit qu'on peut aller le voir. Ils ne livrent pas ce qu'ils n'aiment pas encore : les finitions sont en cours. Il en parle quand même.

Le slide surligne l'étape 5, « Ultra Mode / the orchestrator ». Au milieu, « Chores across 50 sessions. Illustrative. » : Define the goal 6, Start it 4, Watch for problems 18, Judge the result 12, Decide what's next 10. La phrase : « The orchestrator runs the agents, up to about 50. » Le 18 est la barre la plus longue, « Watch for problems ». La légende dit que la répartition est illustrative. Il dit que surveiller les problèmes était l'une des plus grosses corvées quand c'était encore une personne qui tenait la ligne, et qu'Ultra Mode fait ce travail : définir le but, lancer, surveiller, débloquer, juger, décider de la suite.

Il dit que ça les amène aujourd'hui à 50 sessions et plus, là où une personne en faisait une, et que c'est ainsi que le volume du graphique de PRs apparaît. Le slide dit « up to about 50 ». Le mur suivant est déjà visible : des orchestrateurs qui travaillent avec d'autres orchestrateurs, et la gouvernance qui va avec.

![« The orchestrator runs the agents, up to about 50. » Les barres sont illustratives.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-09-37.jpg>)

> "if a single developer is doing 50 plus sessions, that's how you get that sort of the volume"

### 7. Vingt pour cent, sur le slide. · [11:30](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=690s)

La leçon 1 est surlignée, « Test everything ». Le slide dit « We can't read every change. We can test all of them. » Un donut marque 20 %, et la légende : « of our time goes into tests and checks ».

Il dit qu'environ 20 % du temps part aujourd'hui dans les tests. Le slide dit tests et checks. La confiance, chez eux, vient de retester de la même façon à chaque fois. Beaucoup la prennent encore dans le fait d'avoir lu tout le code.

![« We can't read every change. We can test all of them. » Le donut dit 20 %.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-11-30.jpg>)

> "quality really becomes a testing problem"

### 8. Six voix, un verdict, le registre. · [13:20](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=800s)

Le slide « Four lessons from shipping this fast » surligne « Review has to change » et dessine « What our reviews look like today ». Il raconte d'abord le cycle qu'ils ont quitté : un agent de review qui devait corriger chaque commentaire, puis à chaque resoumission de nouvelles remarques, y compris sur ce qui venait d'être corrigé. Ils trient maintenant bloquant et non bloquant. Casser le build bloque. Renommer une variable passe, et sera repris plus tard. Il décrit un fast gate, un contrôle rapide sur l'emplacement des fichiers, avant les reviews. Il dit que le process affiché n'est pas si rapide, et qu'ils veulent quand même un retour court pour l'agent. Le fast gate est dessiné plus tard, sur le slide du release.

Il dit six reviewers. Deux code reviewers, sur des familles de modèles différentes, Anthropic, OpenAI, ou un open weight, pour ne pas laisser passer un trou d'entraînement. Un design review demande si la forme est la bonne : un cache de plus, ou le cache déjà là suffit. Un first principles demande si le changement traite le vrai problème. Un UX, s'il s'agit d'un nouveau message, décide si l'humain saura quoi en faire. La sécurité se resserre en continu. Sur le slide, les deux code reviewers tiennent dans une case, « two models ». Les autres : Design « right shape? », First principles « needed at all? », UX « screenshots first », Security scope « new refusals ». Cinq cases, six voix.

Chaque reviewer a une voix, oui ou non. Tout vert, ça part en merge. Sinon, un skill prepare-pr dans le repo, « fix · reply · push » sur le slide, à côté de « PR Readiness / one verdict ». Ce dont ils répondent, c'est le review record : le process a-t-il été suivi, le résultat est-il celui qu'ils voulaient ? Sinon, ils corrigent le process de review. Le slide dit « Review record / what we answer for ».

![« What our reviews look like today » : un verdict, puis merge ou prepare-pr.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-13-20.jpg>)

> "we stopped reviewing code a long time ago."

### 9. Apprendre à soustraire. · [14:50](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=890s)

Le même slide passe à la leçon 3, « Teach it to subtract ». Titre : « Left alone, everything grows ». Overengineering : « A retrospective asks if it is converging, and usually deletes. » Des barres, sans chiffres. Saying yes : « Tier features before anyone builds them », avec trois pastilles, fix, feature, bug.

Un rôle apprend aux agents à retirer du code, pas seulement à en ajouter. La même règle s'applique à la roadmap. Dire oui est devenu bon marché, et le risque est de perdre la forme du produit, au point que les utilisateurs se perdent dans le bruit. Il ne donne pas de nombre sur ce slide.

![« Left alone, everything grows » : overengineering, et « Saying yes ».](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-14-50.jpg>)

> "saying yes is becoming very cheap"

### 10. Merger n'est pas le dernier contrôle. · [16:03](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=963s)

La leçon 4, « Keep checking », dit « Merging is not the last check ». La chaîne dessinée : Fast gate, PR checks, Merge, Release gate, avec « agent drives the app » sous la dernière case. En dessous : « Then security keeps checking. Every hour, every day, and always on. »

À l'oral, le release gate est un agent qui télécharge le repo, l'installe, le lance, et vérifie les flux centraux avant une release. La sécurité a trois contrôles : chaque heure contre leur security guidance, chaque jour une review AppSec, et un agent de pentest toujours allumé. Le slide donne le rythme. Il nomme les trois contrôles.

![« Merging is not the last check. » Puis la sécurité, chaque heure, chaque jour, en continu.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-16-03.jpg>)

> "merging is not the last check that we do."

### 11. L'agent n'est pas le goulot. · [16:48](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=1008s)

Il revient à la question du début. Le slide dit « Are you getting everything you can from your agents? », puis « The agent isn't the bottleneck. How you work is. » Cinq pastilles : Our attention, A laptop lid, A fixed pipeline, Endless review, A loop that only adds.

Il reprend les mêmes freins à l'oral : l'attention, quand la personne est la boucle ; le couvercle du laptop ; la pipeline à forme fixe ; les reviews sans fin ; la boucle qui ne fait qu'ajouter. Il dit que l'agent était assez rapide depuis longtemps. Ce sera un ajustement continu. Ce qui marche ce mois-ci changera le mois suivant. Pour cette équipe, le rythme rejoint enfin la promesse. Il voit encore l'écart chez les autres.

![« The agent isn't the bottleneck. How you work is. »](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-16-48.jpg>)

> "the agent was fast enough to work on this a long time ago"

### 12. Le QR, et le même essai partout. · [17:47](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=1067s)

Le slide de clôture dit « Build your own software factory » et « Scan to open the workshop », avec un QR. Il invite à le scanner, à prendre l'essai gratuit de Kiro, à installer Kiro Crew. Le même essai couvre l'IDE, le CLI, le client web et le client mobile.

Il remercie, et laisse la salle au reste de la conférence.

![« Build your own software factory », et le QR du workshop.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-17-47.jpg>)

> "I'm excited to see what you all build."

## Questions ouvertes

1. Quand les orchestrateurs travailleront avec d'autres orchestrateurs, qui écrit les garde-fous, et qui peut encore les contredire ?

2. Le review record est vert. Qui, dans l'équipe, peut encore refuser le merge que les six voix ont laissé passer ?

3. À cinquante sessions par personne, qui garde la forme du produit, une fois que dire oui ne coûte plus rien ?

# English

**Ship more as a team of one**

**with Kiro Crew**

Doug Clauson, Principal PMT · Kiro · AI Code Summit

[YouTube](https://www.youtube.com/watch?v=dhlpFrzDyoU) · 18:38 · 11 December 2026 · [Transcript](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.md>)

---

## Who is getting all of it? · [0:18](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=18s)

The question is already on the slide: “Who here thinks they're getting everything they can from their agent(s)?” Very few hands. He says that is what he usually sees, and that Amazon looks the same.

![“Who here thinks they're getting everything they can from their agent(s)?”](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-00-18.jpg>)

The “Very different results” slide is already complete at 0:32, and it is still up when he talks about the study. Three bars. 1.1 to 1.2×, “Where we started”, “10 to 20% faster, AI added to the old way of working”. 4.5×, “Frontier teams”, “Median gain after changing how they work”. 10×+, “Some frontier teams”, “Past 10x”. The footnote says the 10 to 20% is anecdotal, and that the 4.5× is normalized deployment velocity in Amazon Stores pilots, source “AWS blog, Frontier teams 2026”. Out loud, on the first bar, he says 10 to 20%, 1.1× to 1.2×, when teams bolt AI onto the process they already have and only shrink code generation. For the June study, he says that in Amazon Stores the teams who changed how they worked often slowed down before they sped up, that the median team was seeing a 4.5× return in productivity, specified as normalized development velocity against that same team's historical baseline, and that some teams exceeded 10×.

![“Very different results”: 1.1 to 1.2×, 4.5×, 10×+.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-00-32.jpg>)

The next slide puts the two questions he keeps being asked. 01, “What are you shipping next?” 02, “Are we doing this right?” Today is the second.

![01 “What are you shipping next?” 02 “Are we doing this right?”](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-02-30.jpg>)

> "are we doing this right?"

He introduces himself as a product manager on Kiro. The slide's lower third names him Principal PMT. He is going to show how the Kiro Crew team reached thousands of PRs a week, the lessons along the way, then a workshop for building your own software factory.

## In brief

- Bolting AI onto the process already in place produced 1.1× to 1.2×, a figure the slide marks as anecdotal. The Amazon Stores teams who changed how they worked sit at a 4.5× median, and some past 10×.
- Kiro Crew is open source, born from an internal extension of the CLI. The slide says ~40k internal users in under two months. He says about 40,000 new Amazon developers.
- Since August 4, the slide counts 16,500+ PRs merged, 3,343 last week, 330+ contributors, and about one feature in ten. He says about 16,500 PRs and over 3,000 last week.
- The path runs from one session to Ultra Mode. He says 50 plus sessions per person. The slide says the orchestrator runs up to about 50, and that the chore split is illustrative.
- The slide puts 20% of the time into tests and checks. He says about 20% for testing. They answer for the review record, they teach the agents to subtract, and the merge is followed by a release gate.

## Key points

### 1. Kiro extends, Crew opens. · [3:18](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=198s)

Kiro is the system for planning, building, and shipping with agents. The “Kiro, built to be extended” slide lines up Kiro IDE, Kiro CLI, Kiro Web, Kiro Mobile, and Kiro Crew. He says they run Anthropic models, OpenAI models, and open-weight models, and that cost savings are passed on, as with the rest of AWS.

Crew is built to run many Kiro agents at the same time, and it is open source. The slide says: “One team extended Kiro CLI. That became Kiro Crew, and we kept it open source”, and “~40k internal users in under 2 months”. Out loud, during the OpenClaw craze, an internal product he calls mesh claw reached about 40,000 new Amazon developers in the first two months. The Kiro team took it on, because it was built on Kiro, and released it.

![“Kiro, built to be extended”: IDE, CLI, Web, Mobile, Crew, and ~40k.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-03-18.jpg>)

> "Kiro Crew was built to run many Kiro agents at the same time."

### 2. 16,500 PRs, and one in ten is a feature. · [5:19](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=319s)

The “How we ship today” slide, “since launch on August 4”, shows the line “If we don't use it and love it, we don't ship it”, then 16,500+ PRs merged since launch, 3,343 PRs merged last week, 330+ contributors, and weekly bars from 654 to 3.3k. The caption says: “PRs merged per week, from GitHub. About 1 in 10 is a new feature.”

He says the same line, about 16,500 PRs merged by a very small team, and over 3,000 in the last week. The 330+ is on the slide. Out loud, he talks about contributions from inside Amazon and from outside it. He describes a plateau in the high hundreds, 600 to 800, in the first months, then “you'll see in like 928”, breaking a thousand again, an average he puts around 1.2k, then another step. On the chart, 929 is the bar for August 24, 1.0k is August 31, 1.2k is September 28, 1.8k is October 26, and 3.3k is the last bar, lined up with 3,343.

What they actually watch, he says, is how many sessions one developer can run at the same time. He invites each team to take what might work for them. About one PR in ten is a feature. When someone says 3,300 features in a week, he answers that the other 90% are tests, paper-cut fixes on what has already shipped, and bug fixes, which still leaves hundreds of features across the timeline.

![“How we ship today”: 16,500+ PRs, 3,343 last week, 330+ contributors.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-05-19.jpg>)

> "if we don't use it and love it, then we don't ship it."

### 3. If you are the loop, you are the bottleneck. · [7:15](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=435s)

The “Five stages, and the wall each one hit” slide highlights the first two cards. One session shows “refactor auth” and “waiting for you”. Parallel sessions show “like I said, this repo uses pnpm...”. The line underneath: “If you're the only feedback loop, you're the bottleneck.”

He describes one session, one person, then two or three in parallel, run the same way, and a ceiling. The agents got faster long before a person can keep up. The two or three sessions are spoken. The slide shows the two terminals and the line about the bottleneck.

![Stages 1 and 2. “If you're the only feedback loop, you're the bottleneck.”](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-07-15.jpg>)

> "if you make yourself the feedback loop, you are now the bottleneck"

### 4. A schedule only helps if the machine is on. · [7:45](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=465s)

Stage 3 is highlighted. On the right, “Local, on a laptop”, “lid closes · cron stops”, pointing at “Remote, how we run it”, “always on · schedules keep running”. The line: “Schedules need something awake, and you still read every update.”

Memory means a new session knows the conventions. Schedules start the work without the person there. He says remote got them to between 10 and 20 sessions, then to a plateau, because they were still the glue between sessions. The 10 to 20 is spoken. The slide says you still read every update.

![Stage 3. The local laptop sleeps. The remote machine stays on.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-07-45.jpg>)

> "schedules only help if your machine is on"

### 5. The shape is fixed, so a person plans again. · [8:50](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=530s)

Stage 4, “A pipeline”, is highlighted. Across the top: Triage, Implement, Review, Merge. Under that, the case that breaks the line: “triage small fix”, “implement cause spans 3 modules”, “a person splits it and replans”. The line: “The shape is fixed, so a person plans again.”

He is talking about an assembly line, not CI/CD. He comes from aerospace: a line holds when the work is standard. He says this got them to something like 20, 30, 40 sessions, until someone had to unblock, restart, or replan. Those counts are spoken. The slide shows the fixed shape and the person who plans again.

![Stage 4. “The shape is fixed, so a person plans again.”](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-08-50.jpg>)

> "software doesn't follow the exact same path every time"

### 6. Ultra Mode puts an agent on top of the agents. · [9:37](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=577s)

Ultra Mode is still a developer preview, behind a feature flag. The code is open, and he says you can go look at it. They do not ship what they do not love yet: the finishing work is still going on. He talks about it anyway.

The slide highlights stage 5, “Ultra Mode / the orchestrator”. In the middle, “Chores across 50 sessions. Illustrative.”: Define the goal 6, Start it 4, Watch for problems 18, Judge the result 12, Decide what's next 10. The line: “The orchestrator runs the agents, up to about 50.” The 18 is the longest bar, “Watch for problems”. The caption says the split is illustrative. He says watching for problems was one of the biggest chores when a person was still holding the line, and that Ultra Mode does that job: define the goal, start things, watch, unstick, judge, decide what is next.

He says this is getting them today to 50 plus sessions, from one session and one person, and that this is how the volume on the PR chart appears. The slide says “up to about 50”. The next wall is already visible: orchestrators working with other orchestrators, and the governance that comes with that.

![“The orchestrator runs the agents, up to about 50.” The bars are illustrative.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-09-37.jpg>)

> "if a single developer is doing 50 plus sessions, that's how you get that sort of the volume"

### 7. Twenty percent, on the slide. · [11:30](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=690s)

Lesson 1 is highlighted, “Test everything”. The slide says “We can't read every change. We can test all of them.” A donut marks 20%, and the caption: “of our time goes into tests and checks”.

He says about 20% of their time today goes into testing. The slide says tests and checks. For this team, the confidence comes from testing the same way every time. Many people still take it from having read all of the code.

![“We can't read every change. We can test all of them.” The donut says 20%.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-11-30.jpg>)

> "quality really becomes a testing problem"

### 8. Six votes, one verdict, the record. · [13:20](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=800s)

The “Four lessons from shipping this fast” slide highlights “Review has to change” and draws “What our reviews look like today”. He first describes the cycle they left: a review agent that was supposed to fix every comment, then new remarks on every resubmit, including on what had just been fixed. They now sort blocking and non-blocking. Breaking the build blocks. Renaming a variable goes through, and gets picked up later. He describes a fast gate, a quick check that things are in the right folders, before the reviews. He says the process on screen is not that fast, and that they still want a short loop for the agent. The fast gate is drawn later, on the release slide.

He says six reviewers. Two code reviewers, on different model families, Anthropic, OpenAI, or an open-weight model, so a training gap does not slip through. A design review asks whether the shape is right: another cache, or the cache already there is enough. A first-principles review asks whether the change addresses the real problem. A UX review, when the change is a new message, decides whether a person will know what to do with it. Security keeps getting tighter. On the slide, the two code reviewers share one box, “two models”. The others: Design “right shape?”, First principles “needed at all?”, UX “screenshots first”, Security scope “new refusals”. Five boxes, six votes.

Each reviewer gets one vote, yes or no. All green, it goes to merge. Otherwise a prepare-pr skill in the repo, “fix · reply · push” on the slide, beside “PR Readiness / one verdict”. What they answer for is the review record: did it follow the process, and did they get the result they wanted? If not, they fix the review process. The slide says “Review record / what we answer for”.

![“What our reviews look like today”: one verdict, then merge or prepare-pr.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-13-20.jpg>)

> "we stopped reviewing code a long time ago."

### 9. Teach it to subtract. · [14:50](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=890s)

The same slide moves to lesson 3, “Teach it to subtract”. The title: “Left alone, everything grows”. Overengineering: “A retrospective asks if it is converging, and usually deletes.” Bars, with no numbers. Saying yes: “Tier features before anyone builds them”, with three chips, fix, feature, bug.

A role teaches the agents to remove code, not only to add it. The same rule applies to the roadmap. Saying yes has become cheap, and the risk is losing the shape of the product, to the point that users get caught in the noise. He gives no count on this slide.

![“Left alone, everything grows”: overengineering, and “Saying yes”.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-14-50.jpg>)

> "saying yes is becoming very cheap"

### 10. Merging is not the last check. · [16:03](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=963s)

Lesson 4, “Keep checking”, says “Merging is not the last check”. The chain on the slide: Fast gate, PR checks, Merge, Release gate, with “agent drives the app” under the last box. Under that: “Then security keeps checking. Every hour, every day, and always on.”

Out loud, the release gate is an agent that downloads the repo, installs it, runs it, and checks the core flows before a release. Security has three checks: every hour against their security guidance, every day an AppSec review, and an always-on pen-test agent. The slide gives the cadence. He names the three checks.

![“Merging is not the last check.” Then security, every hour, every day, always on.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-16-03.jpg>)

> "merging is not the last check that we do."

### 11. The agent is not the bottleneck. · [16:48](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=1008s)

He comes back to the opening question. The slide says “Are you getting everything you can from your agents?”, then “The agent isn't the bottleneck. How you work is.” Five chips: Our attention, A laptop lid, A fixed pipeline, Endless review, A loop that only adds.

He names the same brakes out loud: attention, when the person is the loop; the laptop lid; the fixed-shape pipeline; the endless reviews; the loop that only adds. He says the agent was fast enough a long time ago. This will be a continual adjustment. What works this month will change next month. For this team, the pace is finally meeting the promise. He still sees the gap on other teams.

![“The agent isn't the bottleneck. How you work is.”](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-16-48.jpg>)

> "the agent was fast enough to work on this a long time ago"

### 12. The QR, and the same trial everywhere. · [17:47](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=1067s)

The closing slide says “Build your own software factory” and “Scan to open the workshop”, with a QR code. He invites the room to scan it, take Kiro's free trial, and install Kiro Crew. The same trial covers the IDE, the CLI, the web client, and the mobile client.

He thanks the room, and leaves them to the rest of the conference.

![“Build your own software factory”, and the workshop QR code.](<Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro.frames/frame-17-47.jpg>)

> "I'm excited to see what you all build."

## Open questions

1. When orchestrators work with other orchestrators, who writes the guardrails, and who can still contradict them?

2. The review record is green. Who on the team can still refuse the merge the six votes let through?

3. At fifty sessions per person, who still holds the shape of the product, once saying yes costs nothing?
