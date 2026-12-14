# Français

**Coder dans la zone intelligente**

**Full Walkthrough: Workflow for AI Coding**

Matt Pocock · AI Code Summit

[YouTube](https://www.youtube.com/watch?v=-QFHIoCo-Ko) · 1:36:29 · 24 avril 2026 · [Transcript](<Full Walkthrough Workflow for AI Coding — Matt Pocock.md>)

---

## Les fondamentaux, dans la zone intelligente. · [3:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=192s)

Il s'appelle Matt, il est prof, et maintenant il enseigne l'IA. La salle est pleine, le lien des exercices est déjà là, et il compte deux heures. La thèse qu'il traîne depuis six mois : l'IA change beaucoup de choses, et les fondamentaux du génie logiciel, ceux qui marchent avec des humains, marchent aussi très bien avec elle.

Mains levées : qui a déjà codé avec l'IA, qui le fait tous les jours, qui a déjà été frustré. Presque tout le monde garde la main. Il salue aussi la salle Gilgud, en livestream, et le Slido pour les questions.

Première contrainte, celle de Dex Hardy, Human Layer. Au début d'une conversation, le modèle est au mieux, parce que les relations d'attention sont les moins tendues. Ajouter un token, dit-il, c'est ajouter une équipe à une ligue de foot. Il place le marqueur autour de 40 %, et il dit autour de 100 000 tokens, que la fenêtre fasse 200 000 ou un million. Après, ça devient plus bête. Le dessin fini s'appelle Smart Zone / Dumb Zone. Le sous-titre dit que les LLM ont une zone intelligente au début de la fenêtre et une zone bête ensuite. Une barre est coupée à « 40%? », en vert puis en rouge, et quatre barres #1 à #4 s'allongent. Le 100 000 est dans la phrase. Le carton imprime 40%?.

> « software engineering fundamentals, the stuff that's really crucial to working with humans, also works super well with AI. »

![Smart Zone / Dumb Zone, la barre coupée à 40%?.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-37-48.jpg>)

## En bref

- Les fondamentaux tiennent. Les deux contraintes : une zone intelligente, environ 100 000 tokens dans la phrase, 40%? sur le dessin, et une mémoire qui repart du prompt à chaque clear.
- Il refuse le specs-to-code. On grille jusqu'à un concept de design partagé, puis un PRD comme destination. Il ne le relit pas. À la fin du grill, le compteur dit 25k.
- Le PRD se découpe en balles traceuses verticales, sur un Kanban avec des bloqueurs. L'implémentation peut être AFK, et parallèle. Le résumé à l'écran : 18 user stories.
- Le TDD et les boucles de feedback sont le plafond. La revue automatique se fait dans un contexte neuf. La QA reste humaine, sinon c'est du slop. Le run finit à 284 tests.
- Les modules profonds, ceux d'Ousterhout, gardent le dépôt lisible. On pousse les standards au relecteur, on les tire pour l'implémenteur. Sandcastle est la boucle parallèle. quizScoringService, sur le retour de la skill, a zéro test.

## Points clés

### 1. Quatre phases, encore humaines. · [6:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=360s)

Compacter et continuer, il n'y croit pas : le sédiment s'accumule. Pendant un moment il découpait la grosse tâche, la barre #4, en phases numérotées, chacune tenue dans la zone intelligente. Le carton dit HITL Multi-Phase Plans. Quatre phases Smart, et la longue barre #4. Le titre AFK dépasse à peine. Ce n'est pas encore le dessin de la boucle.

![Quatre phases, encore sous la main.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-06-00.jpg>)

### 2. C'est une boucle. · [6:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=390s)

N'importe quel développeur, dit-il, regarde phase 1, 2, 3, 4 et dit que c'est une boucle. On garde un plan en arrière-plan et on demande la phase N. Le carton le dessine : un exécuteur dans une boucle, @prd.md, @plan.md, la consigne « Do Phase N », une boîte Phase N marquée Smart, et en dessous la barre #4, la grosse tâche qu'on ne donne pas d'un coup.

Ralph Wiggum, c'est cette idée : spécifier la destination et faire un petit pas vers elle. La salle est partagée, beaucoup ne connaissent pas le nom. Ralph marche à peu près, dit-il. Il veut plus de structure.

![La phase N, une fois le carton fini.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-06-30.jpg>)

> « This is a loop. »

### 3. Comme le type de Memento. · [10:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=618s)

Deuxième contrainte : le modèle oublie. Chaque session repart du prompt système, qu'il veut minuscule. Il a déjà vu 250 000 tokens fourrés dedans. Ensuite une phase d'exploration, en bleu, puis l'implémentation, puis les tests. Clear revient au prompt. Compact écrit un historique. Il déteste compact, parce que clear est déterministe.

Le schéma Clearing / Compacting ne tient pas dans le cadre : le titre est coupé à « Com », puis c'est lui au pupitre. Le terminal, lui, est lisible. Claude Code, le cours s'appelle AI Engineer Workshop 2026, il lance /compact, et la ligne de statut dit 24.4k (2.0%). Il pointe un article d'AI Hero pour cette ligne. Il la juge indispensable.

![24,4k tokens, après /compact.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-10-18.jpg>)

> « I much prefer my AI to behave like uh the guy from Memento. »

### 4. Le code est le terrain. · [12:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=757s)

L'exercice est Cadence, un CMS de cours. Le brief est dans client-brief.md, un message Slack de Sarah Chen. Il dit que Claude choisit toujours ce nom. La rétention est mauvaise, on demande de la gamification. Le lien des exercices, sur le carton d'attente, est aihero.dev/s/ai-2026.

Il refuse l'étiquette de mouvement, et il refuse la méthode : on édite la spec, on ignore le code, on recommence. Il a essayé. Ça ne marche pas. Le code reste le terrain, parce qu'il faut savoir ce qu'il contient et le former.

> « the code is your battleground. »

### 5. Une skill minuscule. · [16:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=984s)

Il invoque grill-me. Le fichier .claude/skills/grill-me/SKILL.md tient en quelques lignes. À l'écran : interviewer sans relâche jusqu'à une compréhension partagée, descendre chaque branche de l'arbre de décision, résoudre les dépendances une par une, donner une réponse recommandée, une question à la fois, et explorer le dépôt quand la question peut s'y répondre. Dans la phrase, il s'arrête à « blah blah blah ».

En plan mode, dit-il, le modèle se dépêche de pondre un plan. La skill le retient. Le concept de design vient de Frederick P. Brooks, The Design of Design. Une session peut faire 40, 80, parfois 100 questions.

![Le fichier, en entier.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-16-24.jpg>)

> « Interview me relentlessly about every aspect of this plan until we reach a shared understanding. »

### 6. Le sous-agent explore. · [18:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1122s)

Un sous-agent explore brûle 93,7k tokens sur Opus. Le contexte du parent bouge à peine. Il définit le sous-agent comme un contexte isolé qui rapporte un résumé.

Première question, à l'écran : l'économie de points. La recommandation : 10 points pour une leçon terminée, 25 pour un quiz réussi, +10 au-dessus de 90 %, et pas d'événements de visionnage. Il dit que ça lui va. D'habitude il dicte. La dictée lâche sur le portable Windows neuf.

Le rattrapage rétroactif passe au vote. Il prend la recommandation du modèle. Il reste dans la boucle : niveaux, courbe de progression, alignement. Le grill peut servir avec un expert du domaine, pas seulement seul devant l'écran.

![La première question, et la recommandation.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-18-42.jpg>)

### 7. Deux sortes de tâches. · [26:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1610s)

La porte, le micro, le Slido #3178 382. On lui demande Spec Kit, Open Spec, Taskmaster. Il dit que ses étudiants s'accrochent à une pile, se coincent, et changent. Il veut l'inversion de contrôle. Le pair programming avec l'IA lui plaît. Les décisions cruciales, dit-il, demandent des humains, plusieurs.

Deux types. Le planning et l'alignement restent human-in-the-loop. L'implémentation peut être AFK, away from keyboard. Comme c'est un atelier, il demande au modèle une longue liste de recommandations. Le modèle répond à 22 de ses propres questions. Il déteste l'interface ask-user-question de Claude. Il s'en sert quand même.

### 8. Le document de destination. · [32:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1950s)

À ce stade il a utilisé 25k tokens, et il veut les garder. Le PRD est le document de destination. Le voyage, ce sera le découpage en issues. La skill write-a-prd demande d'abord une description longue, puis un nouvel entretien, puis le document.

À l'écran, le SKILL.md sépare Implementation Decisions, Testing Decisions, Out of Scope, Further Notes. Les décisions d'implémentation couvrent le schéma, les contrats d'API, les interactions. La consigne dit de ne pas mettre de chemins de fichiers ni de bouts de code : ils seront périmés très vite. Les tests visent le comportement externe, pas les détails d'implémentation. Il nomme le gamification service comme le seul module profond qui a de la logique.

![Ce que le PRD a le droit de figer.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-32-30.jpg>)

### 9. Les issues, pour de vrai. · [34:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2082s)

Pour l'atelier, les issues sont des fichiers locaux. Chez lui, ce sont des issues GitHub sur course-video-manager. Il dit avoir enregistré environ un millier de vidéos, et il dit 744 issues fermées.

L'écran n'affiche pas un badge 744. C'est la liste des issues fermées, les numéros visibles descendent de #740 à #734, plusieurs avec l'étiquette Sandcastle. Le dépôt, sur l'onglet Code une prise plus tôt, affiche 271 étoiles, 48 forks, 3 watching. Le chiffre 744 est dans la phrase.

![La liste. Pas le badge.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-34-42.jpg>)

### 10. Il ne relit pas le PRD. · [35:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2116s)

Faut-il relire le document ? Mains levées, et lui ne le lit pas. Il sait que les modèles résument bien. Le grill a déjà produit un concept de design partagé. Lire le PRD, dit-il, ne teste plus que la capacité du modèle à résumer.

### 11. Un million, surtout de zone bête. · [37:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2250s)

Claude Code, c'est la démocratie : le pire système, à part tous les autres. Sur TypeScript, un mauvais dépôt donne un mauvais agent. Si le code est pourri, l'agent qui y travaille sort du pourri.

Une fenêtre d'un million de tokens : il revient au même dessin. Ils ont surtout livré davantage de zone bête. C'est bon pour retrouver un passage dans Guerre et Paix. C'est moins bon pour coder. Il tient toujours 100 000 comme marqueur. La zone intelligente, dit-il, va grandir. Le carton propre de Smart Zone / Dumb Zone est celui du héros. Il ne le redessine pas.

> « If you have a garbage code base, you're going to get garbage out of the agent. »

### 12. Dix-huit histoires, 30,0k. · [40:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2412s)

Pause de cinq minutes, puis la question : comment arriver à la destination. Le PRD est volontairement vague. Il lance /prd-to-issues. Avant la liste, l'écran résume le document : 18 user stories, les décisions d'implémentation au complet, 12 cas de test, et un hors-périmètre (classements, notifications, admin, fuseaux, badges, toasts). La ligne de statut dit 30.0k (3.0%).

![Le document, juste avant le découpage.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-40-12.jpg>)

### 13. Un Kanban, avec des bloqueurs. · [40:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2448s)

Le Kanban, pour lui, c'est des tickets et des relations de blocage. Le fichier 001-gamification-system.md s'ouvre sur Proposed vertical slices. Les trois premières sont AFK. 1. Schema + Gamification Service, bloqué par rien, histoires 1, 2, 3, 14, 16, table point_events, awardPointsForLesson, awardPointsForQuiz, getUserStats. 2. Streak tracking, bloqué par #1. 3. Wire points + streaks, bloqué par #1 et #2, en modifiant progressService.markLessonComplete.

Il continue de vive voix : le rattrapage rétroactif, bloqué par la première, et une dernière tâche bloquée par toutes les autres. La fenêtre montre le haut de la liste. Le compte de cinq est dans la phrase.

![Les trois premières tranches, dans le fichier.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-40-48.jpg>)

### 14. Les modèles codent à l'horizontale. · [43:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2586s)

Le dessin fini s'appelle LLM's Code Horizontally. Les LLM préfèrent construire une couche entière avant la suivante. Trois barres : Phase 1 jaune, Phase 2 orange, Phase 3 verte. Le titre Use Tracer Bullets dépasse seulement en bas. Quelqu'un dans la salle dit le problème : pas de boucle de feedback avant la phase 3.

Il veut des tranches verticales, minces, de bout en bout. La métaphore des balles traceuses est parlée : un obus sur six, un peu de phosphore pour voir la trajectoire. La skill prd-to-issues, sur la scène, est illisible, le cadre coupe l'écran. Le texte qu'il lit dit : découper le PRD en issues saisissables indépendamment, une tranche verticale fine, pas une couche horizontale, HITL ou AFK, de préférence AFK, chaque tranche livre schéma, API, UI et tests. Il corrige la première tranche, trop horizontale. La bonne : award points for lesson completion visible on dashboard. Il ne dépensera pas de tokens à insulter le modèle.

![La manière qu'il ne veut pas.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-43-06.jpg>)

### 15. Un graphe, pas une file. · [50:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3048s)

Les issues saisissables indépendamment forment un graphe : une boîte se divise en deux, l'une des deux continue plus bas. Pas d'étiquettes sur le dessin. Deux agents peuvent avancer en parallèle une fois le bloqueur passé. Des phases numérotées, elles, ne se parallélisent pas. Il le dit devant l'autre plan, celui à une seule boucle.

Il lance la création des issues sur GitHub par accident. Il reprend : des fichiers markdown locaux, pas GitHub. « You fool », deux fois. Puis il s'excuse.

![Le graphe, sans légende.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-50-48.jpg>)

### 16. Sept cases, un seul départ. · [53:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3180s)

La carte tient en sept cases. Idea. Research, optionnel, research.md. Prototype, optionnel. PRD. Kanban. Implementation : in a loop, run a coding agent. QA / Code Review : un plan de QA pour un humain. Recherche et prototype peuvent sauter. Jusqu'au Kanban, un humain relit. L'implémentation est l'endroit où il s'en va. Jour et nuit : on prépare le backlog, l'agent tourne après.

![Le flux, une fois toutes les cases posées.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-53-00.jpg>)

### 17. Le prompt de Ralph. · [54:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3258s)

ralph/prompt.md lit les issues locales au début du contexte. Seulement les tâches AFK, pas les HITL. Les derniers commits. Si tout est fini, la sortie est <promise>NO MORE TASKS</promise>. Ensuite : bugs critiques, puis l'infrastructure de développement. Il dit aussi, sans que tout soit sur cet écran : balles traceuses, puis polish, quick wins, refactors, puis explore, TDD, boucles de feedback.

once.sh est le tour unique, avec un humain. Un bash qui envoie le prompt à Claude Code en mode accept edits. C'est le moyen de se mouiller les pieds, un agent à la fois.

![Ce que l'agent lit en arrivant.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-54-18.jpg>)

### 18. La boucle, dans Docker. · [55:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3318s)

afk.sh est la version qui tourne sans personne. Une boucle for, docker sandbox run claude, le contenu des issues et du prompt, et une sortie quand la promesse tombe. Il dit à la salle de ne pas installer Docker : le Wi-Fi de la conférence ne suivra pas. Ils lancent une fois, pour voir.

![La boucle qu'il ne leur fait pas installer.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-55-18.jpg>)

### 19. Quatre issues, et ensuite. · [59:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3576s)

Pendant que Claude explore, les questions arrivent. Dans le PRD, le bas du document sert à ce que l'agent s'arrête de griller. Il n'a pas de parade au volume. Si l'implémentation est le seul morceau AFK, une boucle peut poser quatre issues d'un coup. Une pile de PR lui semble aussi mauvaise. Il pense que la revue de code va augmenter, et que ce n'est pas drôle. Il dit qu'il ne sait pas.

### 20. Trois prototypes, puis on jette. · [1:02:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3755s)

D'une idée au PRD, c'est du travail d'équipe : grill avec des experts, prototype, recherche d'une librairie tierce. Une fois la destination connue, le Kanban. Un prototype n'a pas besoin d'un PRD complet.

Le front, l'IA le rate sur une interface mûre. Agent browser et Playwright ne lui suffisent pas. Il demande trois prototypes jetables, cliquables, et il renvoie celui qu'il choisit dans le grill.

### 21. Relire dans la zone intelligente. · [1:06:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3975s)

Pourquoi ne pas laisser l'IA faire la QA ? Il veut une revue automatique, dans un contexte neuf. Sinon le relecteur est déjà dans la zone bête, plus bête que celui qui a implémenté. Clear, puis la revue. Il commence un schéma, une barre large et un petit carré, sans légende, encore en train d'être dessinés. Le carton ne sera pas gardé. Le point, lui, reste.

### 22. Rouge, puis vert. · [1:07:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4040s)

Le TDD est indispensable. Rouge, vert, refactor. À l'écran : « Now let's start the TDD cycles. RED: Test 1 — Completing a lesson awards 10 points. » Il écrit app/services/gamificationService.test.ts, vitest, un mock de ~/db. Il autorise npx vitest. Si l'agent écrit l'implémentation d'abord et les tests ensuite, il triche. Le test qui échoue parce que le module n'existe pas encore, c'est le garde-fou.

![Le premier test, avant le code.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-67-20.jpg>)

### 23. Le goût revient à la main. · [1:11:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4314s)

Les boucles de feedback sont le plafond. Sans elles, l'agent code à l'aveugle. Le run fait npm run test et npm run typecheck, une erreur de type, puis 284 tests. Il relit les tests d'abord, le code ensuite. Le front, ici, est peu testé : ils testent le service.

Il se connecte comme Emma Wilson, cours Introduction to TypeScript, leçon Error Handling in TypeScript. Une erreur SQLite : la table point_events manque. Il lance la migration. Il ne montre pas toute la réparation.

Il refuse d'automatiser l'idée, la QA, la recherche et le prototype. Le résultat n'a plus de goût, et ça devient du slop. La QA est l'endroit où le goût revient, et elle crée de nouvelles issues sur le Kanban.

![La leçon, au moment où ça casse.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-71-54.jpg>)

> « without that, you just end up with slop. »

### 24. La grille que l'agent produit seul. · [1:16:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4596s)

John Ousterhout, The Philosophy of Software Design. Un mauvais dépôt, pour l'agent, c'est une grille de petites boîtes, des flèches de dépendance jaunes, trois boîtes entourées en rouge. Où poser la frontière de test : autour de chaque module, ou autour d'un groupe. Les mauvais tests, dit-il, ressemblent à ça. L'agent livré à lui-même produit cette grille.

![Le dépôt plat.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-76-36.jpg>)

### 25. Une frontière, un module. · [1:17:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4668s)

Le bon dépôt a peu de grandes boîtes. Une interface petite, beaucoup de comportement dedans. La frontière de test, en pointillés rouges, entoure le module en haut à gauche, avec une flèche rouge vers le voisin. On ne mocke pas toute la grille. Il dit que la version plate est mauvaise, et que l'agent non surveillé y retourne.

![Le module profond, et son test.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-77-48.jpg>)

### 26. Connaître la forme, pas chaque ligne. · [1:20:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4827s)

Dans le PRD, le gamification service est un module profond neuf. Il liste aussi le progress service, la route des leçons, la route du dashboard. Mains levées : on travaille plus dur que jamais, et on connaît moins bien le dépôt. Les modules deviennent des boîtes grises. On conçoit l'interface, on délègue l'intérieur, on ne relit pas chaque ligne dedans.

### 27. S'il ne fallait en garder qu'une. · [1:21:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4883s)

La skill s'appelle improve-codebase-architecture. Il la lance. Elle scanne le dépôt. Pendant qu'elle tourne, il raconte un éditeur vidéo dans le navigateur, enveloppé en un seul module profond via une union discriminée. Le jour et la nuit, dit-il. Le résultat chiffré arrive plus tard, quand il y revient. S'il ne fallait retenir qu'une chose de l'outillage, ce serait cette skill. L'autre takeaway, les vieux livres, il le dira à la fin.

### 28. Il jette le PRD. · [1:24:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5068s)

Garder les plans ? Un mois plus tard, le code a tellement bougé que le PRD est méconnaissable. Il ne le garde pas dans le dépôt. Les issues GitHub fermées restent récupérables, marquées faites. BEADS, de Steve, il ne l'a pas testé. Écraser les migrations de base, il ne sait pas. Il ne pense pas qu'une heure à polir le PRD vaille le coup. Le travail est dans la QA et le grill.

CLAUDE.md, il s'en sert à peine. L'ancien conseil, sacrifier la grammaire pour la concision, servait quand il lisait encore les plans. Il ne les lit plus.

### 29. Pousser au relecteur, tirer pour l'auteur. · [1:29:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5376s)

Deux façons de faire entrer une consigne. Push : elle est toujours là, CLAUDE.md, « talk like a pirate ». Pull : une skill, avec une description, que le modèle va chercher. Le carton fini oppose Reviewer / Push et Implementer / Pull. Les standards de code : en pull pour celui qui implémente, en push pour celui qui relit, pour qu'il ait les deux contextes.

![Qui reçoit la consigne, et comment.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-89-36.jpg>)

### 30. Un bac par issue. · [1:30:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5412s)

Sandcastle, il l'a écrit parce que les options AFK ne lui allaient pas. Le README, licence MIT, se lance avec npx tsx .sandcastle/main.ts. Le code importe run et claudeCode depuis @ai-hero/sandcastle, agent claude-opus-4-6, promptFile .sandcastle/prompt.md.

À voix : un planner choisit des issues parallèles sur le graphe de blocage du Kanban. Chaque issue a un sandbox, un worktree. Un implémenteur, puis une revue des commits, puis un agent de merge. Il dit utiliser Sonnet pour implémenter et Opus pour relire, parce que la revue a besoin de la zone intelligente.

![Le README, pas le schéma d'architecture.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-90-12.jpg>)

### 31. Le plus gros trou. · [1:33:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5592s)

Il revient sur la skill. L'écran titre Deepening Candidates. 1. Quiz Scoring + Gamification Consolidation : regrouper quizScoringService, gamificationService et la complétion de leçon dans les routes. quizScoringService mélange du SQLite brut et Drizzle. Il a zéro test, « the biggest gap ». gamificationService.test.ts fait 136 lignes. 2. Reordering Logic Extraction, lessonService lignes 112-182, moduleService lignes 82-152. Il dit que les arguments de couplage et une catégorie de dépendance sont là aussi.

![Ce que la skill remonte.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-93-12.jpg>)

### 32. Ce n'est pas un compilateur. · [1:34:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5649s)

Il est épuisé, il reste nominalement dix-sept minutes, il conclut. Tout du long, garder en tête la forme du dépôt. Ce n'est pas un compilateur de spec vers le code. On grille pour s'aligner. On ne surinvestit pas le PRD. On le tourne en issues parallélisables. On implémente. On QA et on relit dur. La QA ajoute des issues. Puis on partage avec l'équipe. La carte des sept cases réapparaît. C'est la même que tout à l'heure. Elle n'est pas remise.

S'il ne fallait acheter qu'une chose : les vieux livres d'avant l'IA. The Pragmatic Programmer, Brooks, Ousterhout. Il dit avoir trouvé quelque chose d'utile sur chaque page. Merci pour la chaleur. Applaudissements.

> « This is not a spec to code compiler. »

## Questions ouvertes

- Une boucle peut poser quatre issues d'un coup. Comment une équipe les relit-elle ? Il dit qu'il ne sait pas, et qu'une pile de pull requests ne le rassure pas.
- Il jette le PRD et garde les issues fermées. Est-ce que ça suffit quand le code a dérivé, un mois plus tard, au point que le document d'origine est méconnaissable ?
- La QA doit rester humaine, et Sandcastle envoie les commits à un agent de merge. Qu'est-ce qui empêche le merge tant qu'un humain n'a pas goûté le résultat ?

# English

**Full Walkthrough: Workflow for AI Coding**

**Coder dans la zone intelligente**

Matt Pocock · AI Code Summit

[YouTube](https://www.youtube.com/watch?v=-QFHIoCo-Ko) · 1:36:29 · 24 April 2026 · [Transcript](<Full Walkthrough Workflow for AI Coding — Matt Pocock.md>)

---

## The fundamentals, inside the smart zone. · [3:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=192s)

His name is Matt, he is a teacher, and now he teaches AI. The room is full, the exercise link is already up, and he is planning on two hours. The thesis he has been working from for six months: AI changes a lot, and the software-engineering fundamentals that work with humans also work very well with it.

Hands up: who has coded with AI, who does it every day, who has been frustrated. Almost every hand stays up. He also waves at the Gilgud room, on the livestream, and at Slido for questions.

First constraint, from Dex Hardy at Human Layer. At the start of a conversation the model is at its best, because the attention relationships are the least strained. Adding a token, he says, is like adding a team to a football league. He puts the marker at about 40%, and he says about 100,000 tokens, whether the window is 200,000 or a million. After that it gets dumber. The finished drawing is titled Smart Zone / Dumb Zone. The subtitle says LLMs have a smart zone at the start of the context window and a dumb zone after that. A bar is split at "40%?", green then red, and four bars #1 to #4 get longer. The 100,000 is in the sentence. The card prints 40%?.

> « software engineering fundamentals, the stuff that's really crucial to working with humans, also works super well with AI. »

![Smart Zone / Dumb Zone, the bar split at 40%?.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-37-48.jpg>)

## In brief

- The fundamentals hold. The two constraints: a smart zone, about 100,000 tokens in the sentence, 40%? on the drawing, and a memory that restarts from the prompt on every clear.
- He refuses specs-to-code. Grill until a shared design concept, then a PRD as the destination. He does not reread it. At the end of the grill, the counter says 25k.
- The PRD splits into vertical tracer bullets, on a Kanban with blockers. Implementation can be AFK, and parallel. The summary on screen: 18 user stories.
- TDD and feedback loops are the ceiling. Automated review happens in a fresh context. QA stays human, or the result is slop. The run ends at 284 tests.
- Deep modules, Ousterhout's, keep the codebase legible. Push standards to the reviewer, pull them for the implementer. Sandcastle is the parallel loop. quizScoringService, on the skill's way back, has zero tests.

## Key points

### 1. Four phases, still human. · [6:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=360s)

Compact-and-continue, he does not trust: the sediment builds up. For a while he split the big task, the #4 bar, into numbered phases, each one kept inside the smart zone. The card says HITL Multi-Phase Plans. Four Smart phases, and the long #4 bar. The AFK title is only just peeking in. This is not the loop drawing yet.

![Four phases, still in hand.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-06-00.jpg>)

### 2. This is a loop. · [6:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=390s)

Any developer, he says, looks at phase 1, 2, 3, 4 and says this is a loop. You keep a plan in the background and you ask for phase N. The card draws it: an executor inside a loop, @prd.md, @plan.md, the instruction "Do Phase N", a Phase N box marked Smart, and below it the #4 bar, the big task you do not hand over in one go.

Ralph Wiggum is that idea: specify the destination and take a small step toward it. The room is split, and many people do not know the name. Ralph works okay, he says. He wants more structure.

![Phase N, once the card is finished.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-06-30.jpg>)

> « This is a loop. »

### 3. Like the guy from Memento. · [10:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=618s)

Second constraint: the model forgets. Every session starts again from the system prompt, which he wants tiny. He has seen 250,000 tokens stuffed in there. Then an explore phase, in blue, then implementation, then tests. Clear goes back to the prompt. Compact writes a history. He hates compact, because clear is deterministic.

The Clearing / Compacting diagram does not fit the frame: the title is clipped to "Com", and then it is him at the lectern. The terminal is readable. Claude Code, the course titled AI Engineer Workshop 2026, he runs /compact, and the status line says 24.4k (2.0%). He points at an AI Hero article for that line. He calls it essential.

![24.4k tokens, after /compact.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-10-18.jpg>)

> « I much prefer my AI to behave like uh the guy from Memento. »

### 4. The code is the battleground. · [12:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=757s)

The exercise is Cadence, a course CMS. The brief is in client-brief.md, a Slack message from Sarah Chen. He says Claude always picks that name. Retention is bad, and the ask is gamification. The exercise link, on the holding card, is aihero.dev/s/ai-2026.

He refuses the label of a movement, and he refuses the method: edit the spec, ignore the code, go again. He tried it. It does not work. The code stays the battleground, because you have to know what is in it and shape it.

> « the code is your battleground. »

### 5. A tiny skill. · [16:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=984s)

He invokes grill-me. The file .claude/skills/grill-me/SKILL.md is a few lines. On screen: interview relentlessly until a shared understanding, walk down each branch of the decision tree, resolve dependencies one by one, provide a recommended answer, one question at a time, and explore the codebase when the question can be answered there. In the sentence he stops at "blah blah blah".

In plan mode, he says, the model rushes to produce a plan. The skill holds it back. The design concept is from Frederick P. Brooks, The Design of Design. A session can run to 40, 80, sometimes 100 questions.

![The file, in full.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-16-24.jpg>)

> « Interview me relentlessly about every aspect of this plan until we reach a shared understanding. »

### 6. The explore sub-agent. · [18:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1122s)

An explore sub-agent burns 93.7k tokens on Opus. The parent context barely moves. He defines a sub-agent as an isolated context that reports a summary.

First question, on screen: the points economy. The recommendation: 10 points for a completed lesson, 25 for a passed quiz, +10 above 90%, and no video-watch events. He says that looks right. He usually dictates. Dictation fails on the new Windows laptop.

Retroactive backfill goes to a vote. He takes the model's recommendation. He stays in the loop: levels, the progression curve, alignment. The grill can run with a domain expert, not only alone at the screen.

![The first question, and the recommendation.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-18-42.jpg>)

### 7. Two kinds of task. · [26:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1610s)

The door, the microphone, Slido #3178 382. Someone asks about Spec Kit, Open Spec, Taskmaster. He says his students cling to one stack, get stuck, and switch. He wants inversion of control. Pair programming with AI appeals to him. The crucial decisions, he says, need humans, several of them.

Two kinds. Planning and alignment stay human-in-the-loop. Implementation can be AFK, away from the keyboard. Because this is a workshop, he asks the model for a long list of recommendations. The model answers 22 of its own questions. He hates Claude's ask-user-question UI. He uses it anyway.

### 8. The destination document. · [32:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1950s)

By this point he has used 25k tokens, and he wants to keep them. The PRD is the destination document. The journey will be the split into issues. The write-a-prd skill asks first for a long description, then another interview, then the document.

On screen, the SKILL.md splits Implementation Decisions, Testing Decisions, Out of Scope, Further Notes. Implementation decisions cover the schema, the API contracts, the interactions. The instruction says not to include file paths or code snippets: they go stale very quickly. Tests aim at external behavior, not implementation details. He names the gamification service as the only deep module with meaningful logic.

![What the PRD is allowed to freeze.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-32-30.jpg>)

### 9. The issues, for real. · [34:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2082s)

For the workshop, the issues are local files. In his real setup they are GitHub issues on course-video-manager. He says he has recorded about a thousand videos, and he says 744 closed issues.

The screen does not show a 744 badge. It is the closed-issues list, the visible numbers running from #740 down through #734, several with a Sandcastle label. The repo, on the Code tab one shot earlier, shows 271 stars, 48 forks, 3 watching. The number 744 is in the sentence.

![The list. Not the badge.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-34-42.jpg>)

### 10. He does not reread the PRD. · [35:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2116s)

Should he review the document? Hands go up, and he does not read it. He knows models summarize well. The grill has already produced a shared design concept. Reading the PRD, he says, only tests the model's ability to summarize.

### 11. A million, mostly dumb zone. · [37:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2250s)

Claude Code is democracy: the worst system, except for all the others. On TypeScript, a bad codebase makes a bad agent. If the code is garbage, the agent working in it produces garbage.

A one-million-token window: he goes back to the same drawing. What they shipped was mostly more dumb zone. It is good for retrieving a passage from War and Peace. It is less good for coding. He still holds 100,000 as the marker. The smart zone, he says, will get bigger. The clean Smart Zone / Dumb Zone card is the hero. He does not draw a second one.

> « If you have a garbage code base, you're going to get garbage out of the agent. »

### 12. Eighteen stories, 30.0k. · [40:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2412s)

A five-minute break, then the question: how to reach the destination. The PRD is deliberately vague. He runs /prd-to-issues. Before the list, the screen summarizes the document: 18 user stories, the implementation decisions in full, 12 test cases, and an out-of-scope block (leaderboards, notifications, admin, time zones, badges, toasts). The status line says 30.0k (3.0%).

![The document, just before the split.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-40-12.jpg>)

### 13. A Kanban, with blockers. · [40:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2448s)

A Kanban, for him, is tickets and blocking relationships. The file 001-gamification-system.md opens on Proposed vertical slices. The first three are AFK. 1. Schema + Gamification Service, blocked by nothing, stories 1, 2, 3, 14, 16, a point_events table, awardPointsForLesson, awardPointsForQuiz, getUserStats. 2. Streak tracking, blocked by #1. 3. Wire points + streaks, blocked by #1 and #2, by changing progressService.markLessonComplete.

He keeps going out loud: retroactive backfill, blocked by the first, and a last task blocked by all the others. The window shows the top of the list. The count of five is in the sentence.

![The first three slices, in the file.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-40-48.jpg>)

### 14. Models code horizontally. · [43:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2586s)

The finished drawing is titled LLM's Code Horizontally. LLMs prefer to build an entire layer before the next one. Three bars: Phase 1 yellow, Phase 2 orange, Phase 3 green. The title Use Tracer Bullets only peeks in at the bottom. Someone in the room names the problem: no feedback loop until phase 3.

He wants vertical slices, thin, end to end. The tracer-bullet metaphor is spoken: one round in six, a little phosphorescence so you can see the path. The prd-to-issues skill, from the stage, is unreadable, the frame cuts the screen. The text he reads says: break a PRD into independently grabbable issues, a thin vertical slice, not a horizontal slice, HITL or AFK, prefer AFK, each slice delivers schema, API, UI, and tests. He corrects the first slice as too horizontal. The good one: award points for lesson completion visible on dashboard. He will not spend tokens insulting the model.

![The way he does not want.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-43-06.jpg>)

### 15. A graph, not a queue. · [50:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3048s)

Independently grabbable issues form a graph: one box fans out to two, and one of those continues down. No labels on the drawing. Two agents can move in parallel once the blocker is done. Numbered phases cannot be parallelized. He says so in front of the other plan, the one that is a single loop.

He accidentally starts creating the issues on GitHub. He takes it back: local markdown files, not GitHub. "You fool", twice. Then he apologizes.

![The graph, with no labels.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-50-48.jpg>)

### 16. Seven boxes, one handoff. · [53:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3180s)

The map is seven boxes. Idea. Research, optional, research.md. Prototype, optional. PRD. Kanban. Implementation: in a loop, run a coding agent. QA / Code Review: a QA plan for a human. Research and prototype can be skipped. Through the Kanban, a human reviews. Implementation is where the human leaves. Day shift and night shift: you prepare the backlog, the agent runs after.

![The flow, once every box is drawn.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-53-00.jpg>)

### 17. The Ralph prompt. · [54:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3258s)

ralph/prompt.md reads the local issues at the start of the context. AFK tasks only, not HITL. The last few commits. If everything is done, the output is <promise>NO MORE TASKS</promise>. Then: critical bugfixes, then development infrastructure. He also says, not all of it on this screen: tracer bullets, then polish, quick wins, refactors, then explore, TDD, feedback loops.

once.sh is the single run, with a human. A bash script that sends the prompt to Claude Code in accept-edits mode. That is how you get your feet wet, one agent at a time.

![What the agent reads when it starts.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-54-18.jpg>)

### 18. The loop, in Docker. · [55:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3318s)

afk.sh is the version that runs with nobody there. A for loop, docker sandbox run claude, the issues and the prompt, and an exit when the promise matches. He tells the room not to install Docker: the conference Wi-Fi will not keep up. They run it once, to watch.

![The loop he does not have them install.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-55-18.jpg>)

### 19. Four issues, and then what. · [59:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3576s)

While Claude explores, the questions come in. In the PRD, the bottom of the document is what gets the agent to stop grilling. He has no answer for the volume. If implementation is the only AFK piece, one loop can land four issues at once. A stack of PRs looks just as bad to him. He thinks code review is going to increase, and that it is not fun. He says he does not know.

### 20. Three prototypes, then throw them away. · [1:02:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3755s)

From an idea to a PRD, that is team work: a grill with domain experts, a prototype, research on a third-party library. Once the destination is known, the Kanban. A prototype does not need a full PRD.

On the front end, AI is bad at a mature UI. Agent browser and Playwright are not enough for him. He asks for three throwaway prototypes he can click between, and he feeds the one he picks back into the grill.

### 21. Review inside the smart zone. · [1:06:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3975s)

Why not let AI do the QA? He wants an automated review, in a fresh context. Otherwise the reviewer is already in the dumb zone, dumber than the one that implemented. Clear, then the review. He starts a diagram, a wide bar and a small square, unlabeled, still being drawn. The card will not be kept. The point stays.

### 22. Red, then green. · [1:07:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4040s)

TDD is essential. Red, green, refactor. On screen: "Now let's start the TDD cycles. RED: Test 1 — Completing a lesson awards 10 points." It writes app/services/gamificationService.test.ts, vitest, a mock of ~/db. He allows npx vitest. If the agent writes the implementation first and the tests second, it cheats. The test that fails because the module does not exist yet is the guard.

![The first test, before the code.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-67-20.jpg>)

### 23. Taste comes back by hand. · [1:11:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4314s)

Feedback loops are the ceiling. Without them the agent codes blind. The run does npm run test and npm run typecheck, one type error, then 284 tests. He reviews the tests first, the code second. The front end, here, is barely tested: they are testing the service.

He logs in as Emma Wilson, course Introduction to TypeScript, lesson Error Handling in TypeScript. A SQLite error: the point_events table is missing. He starts the migration. He does not show the whole repair.

He refuses to automate the idea, the QA, the research, and the prototype. The result has no taste, and it becomes slop. QA is where taste goes back into the codebase, and it creates new issues on the Kanban.

![The lesson, at the moment it breaks.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-71-54.jpg>)

> « without that, you just end up with slop. »

### 24. The grid an unaided agent produces. · [1:16:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4596s)

John Ousterhout, The Philosophy of Software Design. A bad codebase, for the agent, is a grid of small boxes, yellow dependency arrows, three boxes outlined in red. Where to draw the test boundary: around each module, or around a group. Bad tests, he says, look like that. An agent left alone produces this grid.

![The shallow codebase.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-76-36.jpg>)

### 25. One boundary, one module. · [1:17:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4668s)

A good codebase has a few large boxes. A small interface, a lot of behavior inside. The test boundary, a red dashed line, wraps the top-left module, with a red arrow to the box beside it. You do not mock the whole grid. He says the shallow version is bad, and that an unwatched agent goes back to it.

![The deep module, and its test.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-77-48.jpg>)

### 26. Know the shape, not every line. · [1:20:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4827s)

In the PRD, the gamification service is a new deep module. He also lists the progress service, the lesson route, the dashboard route. Hands up: people are working harder than ever, and they know the codebase less well. Modules become gray boxes. You design the interface, you delegate the inside, you do not code-review every line in there.

### 27. If you keep one skill. · [1:21:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4883s)

The skill is called improve-codebase-architecture. He runs it. It scans the codebase. While it runs, he tells a story about a browser video editor wrapped as one deep module through a discriminated union. Night and day, he says. The numbered result comes later, when he goes back to it. If you take one thing from the tooling, it is this skill. The other takeaway, the old books, he saves for the end.

### 28. He throws the PRD away. · [1:24:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5068s)

Keep the plans? A month later the code has moved so much that the PRD is unrecognizable. He does not keep it in the repo. Closed GitHub issues can still be fetched, marked done. BEADS, from Steve, he has not tested. Squashing database migrations, he does not know. He does not think an hour polishing the PRD is worth it. The work is in the QA and the grill.

CLAUDE.md, he barely uses it. The old tip, sacrifice grammar for concision, was for when he still read the plans. He does not read them anymore.

### 29. Push to the reviewer, pull for the author. · [1:29:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5376s)

Two ways to get an instruction in. Push: it is always there, CLAUDE.md, "talk like a pirate". Pull: a skill, with a description, that the model goes and fetches. The finished card sets Reviewer / Push against Implementer / Pull. Coding standards: pull for the one who implements, push for the one who reviews, so the reviewer has both contexts.

![Who receives the instruction, and how.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-89-36.jpg>)

### 30. A sandbox per issue. · [1:30:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5412s)

Sandcastle, he wrote it because the AFK options did not suit him. The README, MIT license, starts with npx tsx .sandcastle/main.ts. The code imports run and claudeCode from @ai-hero/sandcastle, agent claude-opus-4-6, promptFile .sandcastle/prompt.md.

Out loud: a planner picks parallel issues from the Kanban blocking graph. Each issue gets a sandbox, a worktree. An implementer, then a review of the commits, then a merger agent. He says he uses Sonnet to implement and Opus to review, because the review needs the smart zone.

![The README, not an architecture diagram.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-90-12.jpg>)

### 31. The biggest gap. · [1:33:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5592s)

He goes back to the skill. The screen is titled Deepening Candidates. 1. Quiz Scoring + Gamification Consolidation: cluster quizScoringService, gamificationService, and lesson completion in the routes. quizScoringService mixes raw SQLite with Drizzle. It has zero tests, "the biggest gap". gamificationService.test.ts is 136 lines. 2. Reordering Logic Extraction, lessonService lines 112-182, moduleService lines 82-152. He says the coupling arguments and a dependency category are on there too.

![What the skill comes back with.](<Full Walkthrough Workflow for AI Coding — Matt Pocock.frames/frame-93-12.jpg>)

### 32. This is not a compiler. · [1:34:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5649s)

He is worn out, seventeen minutes nominally left, and he sums up. The whole way through, bear the shape of the codebase in mind. This is not a spec-to-code compiler. Grill until you are aligned. Do not over-index the PRD. Turn it into parallelizable issues. Implement. QA and code-review hard. QA adds issues. Then share it with the team. The seven-box map comes back. It is the same one as before. It is not embedded again.

If you buy one thing: the old pre-AI books. The Pragmatic Programmer, Brooks, Ousterhout. He says he found something useful on every page. Thanks for the heat. Applause.

> « This is not a spec to code compiler. »

## Open questions

- One loop can land four issues at once. How should a team review them? He says he does not know, and that a stack of pull requests does not reassure him.
- He throws the PRD away and keeps the closed issues. Is that enough once the code has drifted, a month later, to the point that the original document is unrecognizable?
- QA is supposed to stay human, and Sandcastle passes the commits to a merger agent. What holds the merge until a human has tasted the result?
