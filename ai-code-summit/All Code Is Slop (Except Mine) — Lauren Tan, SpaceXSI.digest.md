# Français

**Tout code est du slop, sauf le mien**

**All Code Is Slop (Except Mine)**

Lauren Tan, Principal Engineer · Grok Bot, SpaceXSI · AI Code Summit

[YouTube](https://www.youtube.com/watch?v=O_zcc6Xl12g) · 17:31 · 14 novembre 2026 · [Transcript](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md>)

---

## Du slop en or · [0:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=24s)

Elle demande qui a déjà ouvert le code de quelqu'un d'autre en se disant que tout ça, c'est du slop. Elle aussi. Le carton d'ouverture dit « all code is slop », signé poteto (aka lauren tan), Grok Bot @ SpaceXSI. Le bandeau du bas porte le titre de la talk, All Code Is Slop (Except Mine), et Lauren Tan, Principal Engineer, SpaceX. La parenthèse « (except yours) » n'est pas encore là. Elle arrive sur le carton de fin.

Le dessin d'à côté oppose deux châteaux. OUR BLESSED CRAFT : our glorious agents, our great prompting, our noble iteration, our heroic 4000-line PR. THEIR BARBAROUS SLOP : their wicked agents, their primitive prompts, their backward vibe coding, their brutish 4000-line PR. Le mois dernier, dit-elle, elle a envoyé 3 000 pull requests en production. Le graphe titre la même chose. Les barres lisibles montent de 68 en mars jusqu'à un peu plus de 3 100 en octobre, et le coin marque 10 732 au total. Le titre et la phrase arrondissent à 3 000.

Avant les agents, ce volume était l'affaire des exceptions, les coding machines, comme le week-end où Bret Taylor réécrit Google Maps. Avec les agents, n'importe qui peut l'être. Le carton suivant dit quality & quantity, everyone can be a coding machine, et the new meta is shipping fast without compromising on quality. Elle le dit : le métier, maintenant, c'est de tenir ou d'améliorer la qualité tout en faisant exploser la productivité.

Certains appellent ça une software factory. Elle appelle ça de la confiance, celle qu'on construit en investissant dans l'environnement de l'agent. Six mois pour en arriver à merger des milliers de PR, beaucoup en dormant. La courbe de confiance monte vite puis s'aplatit vers frontier, de 1 agent à des milliers. La boucle où la plupart restent coincés : l'agent écrit du slop, un humain vérifie, on trouve des problèmes.

> « But today I'm going to convince you that you can turn that slop into gold. »

![Le même château, deux légendes.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-00-40.jpg>)

![Le titre dit 3 000. Le coin dit 10 732.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-00-48.jpg>)

![La thèse, sur le carton.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-01-06.jpg>)

![La confiance, de 1 agent à des milliers.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-01-24.jpg>)

![Là où la plupart restent coincés.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-01-36.jpg>)

## En bref

- Le métier, dit-elle, c'est de tenir ou d'améliorer la qualité tout en faisant exploser le volume. La confiance n'est pas aveugle : c'est l'environnement de l'agent.
- Les étages peu chers sont le codebase et l'analyse statique. La prose et la revue humaine sont au sommet, là où ça coûte.
- Dune rend le bon chemin le seul chemin : un dossier par feature, des imports interdits, useEffect banni dans le code produit. Les commentaires passent de 65 824 le 31 juillet à 1 227. Elle dit 99 %.
- Les tokens partent dans la vérification. Le slide de Cindy dit 70 %. À côté : la feature map et la CLI, TLA+ et Lean, Bombadil.
- En octobre, elle dit 11 000 PR d'équipe. La barre lit 10 926. Le revert d'octobre est à 0,47 % de commits, elle dit un demi pour cent de PR. 227 personnes ont contribué au moins une PR. Et on n'automatise pas une mauvaise boucle.

## Points clés

### 1. Le coût est en bas. · [2:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=132s)

La pyramide est inversée, et la flèche du coût pointe vers le bas. En haut, en gras : le codebase (good API design, architecture, refactoring) et l'analyse statique (lints, types, compilers, tests, CI). En dessous, en gris : verification, prose (rules, skills, AGENTS.md), human review.

Elle dit que les deux premiers étages sont déterministes. Une fois en place, ils tournent à chaque changement de code, et c'est là qu'on a le plus de levier pour le moins d'effort.

![Les deux premiers étages, en gras.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-02-12.jpg>)

> « So, this inverse pyramid is how I think about where to spend time on your agent's environment. »

### 2. Le gras passe sur la vérification. · [2:36](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=156s)

Même dessin, autre étage en gras : verification, formelle et runtime. Elle dit que c'est plus cher, et que les fondations viennent d'abord. Juste après, elle parle de la prose, rules, skills, agents.md, et de la revue humaine tout en haut, la plus chère.

À l'écran, le gras reste sur verification. La prose est dans la phrase. Le slide ne la surligne pas.

![Un autre étage, le même dessin.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-02-36.jpg>)

### 3. Le code est une mémoire. · [3:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=198s)

« code is memory », en gros, sur la pyramide en filigrane. Le codebase est, dit-elle, l'un des plus gros inputs de l'agent. Les agents copient ce qu'ils voient. S'ils voient du mauvais code, ils en écrivent.

Elle pose ses propres volumes : en 2024, peut-être trois pull requests. Aujourd'hui, plutôt 300. Les agents n'accélèrent pas seulement l'écriture. Ils accélèrent la copie.

![Le codebase, comme input.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-03-18.jpg>)

### 4. L'architecture organique. · [4:08](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=248s)

Le jardin s'appelle Organic Architecture. Deux tours plantées, pas un schéma. Elle compare le métier à du jardinage : arracher les mauvaises herbes, planter ce qu'on veut voir pousser. Le bâtiment de la photo a été construit pour que chaque ajout suive la forme déjà là.

Le codebase, pareil. Elle veut que la prochaine copie tombe sur du bon code. Les tours sans titre, une minute plus tôt, sont le même dessin avant la légende.

![Le jardin, une fois le titre posé.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-04-08.jpg>)

> « And the analogy that I like to use is that your codebase is kind of like a garden. »

### 5. Chaque copie rend la suivante plus probable. · [4:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=282s)

Le carton dit « each copy makes the next copy more likely ». Trois flèches copy, des herbes, « one workaround » qui devient « the pattern ». Elle parle des workarounds, des anti-patterns, du code déprécié et de la dette : tout ça se copie, comme des mauvaises herbes ou des nuisibles.

![Le slide dit more likely.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-04-42.jpg>)

### 6. Lire le code, parfois. · [4:56](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=296s)

Un autre carton : « yes, you should read the code sometimes », et une bulle, « Walk me through this code. » Dans ces secondes-là, elle dit autre chose. Rendre le codebase impeccable pour que les agents copient le bon, puis passer aux vrais exemples.

La phrase du slide est à l'écran. Elle n'est pas dans le passage.

![La phrase est sur le carton.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-04-56.jpg>)

### 7. Dune, le cadre et les interdits. · [5:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=318s)

Dune, « a framework for agents ». Le cadre : app framework, navigation, rendering, IPC. Trois barres : one folder per feature, strict import bans, no comments in code. Elle présente Dune comme le framework client de Grok Bot, dans le genre de Next.js pour des apps Electron. L'intéressant, dit-elle, ce sont les contraintes et les lint rules.

Le slide écrit déjà « no comments in code » pendant qu'elle en est encore à l'introduction. Le transcript entend « Graph Bot » et « Dunanaps ». Le carton dit Dune. Le produit, sur les autres cartons, est Grok Bot.

![Le framework, et déjà les trois barres.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-05-18.jpg>)

### 8. La nuance mène au slop. · [5:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=354s)

« nuance tends to lead to slop », et en rose, « just design better APIs ». Elle parle de useEffect : il faut un doctorat pour s'en servir, les agents sont mauvais dessus, c'est interdit dans le code produit, autorisé seulement à l'intérieur des API de Dune.

useEffect est dans la phrase. Il n'est pas imprimé sur ce carton.

![Le carton parle d'API. Elle parle de useEffect.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-05-54.jpg>)

> « And one such lesson is that anything that requires nuance to use well often leads to slop. »

### 9. Le dossier est du contexte. · [6:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=414s)

Le schéma fini : « directory structure is a form of context ». electron-renderer (features, client, primitives) et electron-main (startup, notifications, update). Une flèche en pointillés barrée d'une croix, « not even types », entre features et startup. Au milieu, en orange, shared / shared types.

En bas, un encart que la parole ne commente pas : tibo.dog, un side project, src/sim/tick.hot.ts, « runs every tick », « no allocations ». Elle raconte que les agents de Cursor importaient du code du main thread dans le renderer. Grok Bot l'interdit, par un analyseur de graphe de dépendances et des lint rules.

![Le schéma une fois la croix dessinée.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-06-54.jpg>)

### 10. Le markdown non demandé. · [7:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=432s)

« stop agents from writing unsolicited markdown ». Le robot dit « I made it up ». Elle demande « Source? ». Des feuilles .md partout. Elle dit que les agents se servent du markdown, des commentaires, des rules et des skills pour justifier de ne pas faire la bonne chose, et qu'une petite correction les fait sur-corriger.

![Le robot, et la question.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-07-12.jpg>)

### 11. Les quick fixes considérés comme nuisibles. · [7:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=468s)

« quick fixes considered harmful ». Le 9 septembre : un commentaire « release later, in case it comes back », un setTimeout(() => release(id), 0), « fixes a flicker », et l'agent, « it would be a larger change ». Le 3 octobre, copié dans un module partagé. Le 17 octobre, une boîte bleue : 183 timers.

Elle nomme setTimeout, requestAnimationFrame et requestIdleCallback, des rustines entre l'impératif de VS Code et le déclaratif de React. Les timers ont fini par provoquer du GC et du jank. Elle dit « you can see in red here ». Le cadre montre une boîte orange et une légende noire.

![183 timers, en bleu.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-07-48.jpg>)

### 12. Les commentaires sont des passifs. · [8:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=510s)

« comments are liabilities ». Barre rose, 31 juillet : 65 824. Barre verte, today : 1 227. Le renvoi : also see /no-comments in pstack, github.com/cursor/plugins. Elle dit qu'ils ont banni 99 % des commentaires, parce qu'ils pourrissent, que les humains ne les lisent pas, et qu'ils donnent aux agents une porte de sortie.

1 227 sur 65 824, c'est environ 2 % qui restent. Le « 99 % » est son arrondi. Le graphe est le décompte. Le transcript écrit « Grabot ». Le produit sur les cartons est Grok Bot.

![65 824, puis 1 227.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-08-30.jpg>)

### 13. Plus rien à relire. · [9:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=570s)

« whenever you correct your agent ». Un escalier vert, du 1er juillet au 1er novembre. Les marches lisibles : 38, 90, 139, 149, 157, et une dernière coupée au bord, dans les 160. La légende : « lint against it or categorically eliminate the problem ».

Elle dit que chaque correction devient un check déterministe, ou une élimination par l'API et l'architecture, jusqu'à ce qu'il ne reste rien à relire, et que les agents mergent la plupart de leurs propres PR. Les hauteurs de marche sont sur le slide.

![Les marches lisibles, et la dernière coupée.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-09-30.jpg>)

> « And at some point you'll realize there's there's nothing left to review. »

### 14. La vérification est l'étape principale. · [9:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=588s)

« verification is the most important step », sur la pyramide en filigrane. Elle passe à la vérification. La revue, dit-elle, se réduit à des artefacts : vidéos, screenshots, diagrammes, vérification formelle.

Le carton porte le titre. La liste des artefacts est dans la phrase.

![Le titre, sur la pyramide.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-09-48.jpg>)

### 15. La vérification au runtime. · [10:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=648s)

Le panneau fini, « runtime verification ». Une feature map : what features exist, how users reach it, what proves it works. Une CLI : `$ app aria-click --accessible-name "Settings"`, `$ app snapshot`, `$ app screenshot proof.png`, « drive the real app ». Et « agent checks its own work ». Le renvoi : /create-verification-skill, dans pstack, github.com/cursor/plugins.

Elle dit que l'agent lance le vrai code avec les outils de debug humains, le Chrome DevTools protocol. La feature map est un plan du point de vue de l'utilisateur, pour que « the thingy in the left sidebar » ait un vocabulaire commun. Les CLI se réutilisent, se testent, et coûtent moins de tokens. Les cadres d'avant montrent la carte seule, avant la CLI.

![La carte, puis la CLI.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-10-48.jpg>)

### 16. La vérification formelle. · [11:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=672s)

« formal verification ». Deux bulles. TLA+ : « Model a state machine. Check that its rules hold. » Lean : « Write proofs about code. Check every logical step. » Deux cartes : un modèle TLA+ qui vérifie que tous les états sont traités, une preuve Lean qui cherche les bugs dans l'implémentation. Le renvoi : /create-formal-verification-skill.

Elle donne les cas : TLA+ pour les notifications entre appareils, Lean pour une bibliothèque de virtualisation maison, sans flicker ni jitter. Prometteur, des bugs trouvés, et ce n'est pas une silver bullet. Les exemples sont dans la phrase. Le carton reste aux définitions.

![Les définitions. Les exemples sont dits.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-11-12.jpg>)

### 17. Tester l'UI par propriétés. · [11:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=702s)

« ui property based testing », et le lien github.com/antithesishq/bombadil. L'image est un still : un chat « dev smoke » en vrac, un panneau Settings, du texte cassé. Elle dit que la vidéo va très vite, et que Bombadil a déjà attrapé quelques bugs d'UI.

Le cadre ne donne pas de décompte.

![Le still. Pas un décompte.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-11-42.jpg>)

### 18. Les bugs subtils qui passent. · [12:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=720s)

Un tweet de Cindy Sridharan, @copyconstruct, le 15 mai 2026. La phrase surlignée : des PR générées par l'IA, avec des bugs subtils, ont été mergées, et il a fallu plusieurs jours et beaucoup de vérification manuelle pour réparer. Elle lit ça comme le coût caché de la vélocité.

Le tweet est à l'écran. Elle ne pose pas un chiffre à elle sur ce carton.

![Le tweet du 15 mai.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-12-00.jpg>)

### 19. Soixante-dix pour cent des tokens, en vérification. · [12:06](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=726s)

Un second tweet, le 5 novembre 2026, par-dessus le premier qui passe en fond. « 70% of my daily token spend goes into verifying patches, and only ~20-30% into creating them. » Elle dit que ça colle à son propre usage : la plupart de ses tokens partent dans la vérification.

Le 70 % est celui de Cindy, sur le slide. Elle dit « most of my token usage », sans pourcentage à elle.

![Le 70 % est celui de Cindy.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-12-06.jpg>)

> « And now, 6 months later, she says that 70% of her daily tokens go into verification. »

### 20. Un âge d'or des tests. · [12:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=744s)

Le graphe entier, « PRE-PRODUCTION » contre « TESTING IN PRODUCTION » : deploy, release, post release. La légende : chart from this tweet by Cindy Sridharan (@copyconstruct), redrawn, 5 novembre 2026. À gauche, une citation : un rêve de dix ans, devenu nécessaire pour faire confiance au code des agents.

Les colonnes empilent les techniques, des tests unitaires au chaos, en passant par le canary et les feature flags. Elle dit qu'aucune n'est nouvelle. Elles étaient trop chères à écrire et à maintenir. Les agents baissent ce coût. Elle parle d'un âge d'or du test et de la vérification. Le zoom d'après coupe la citation. C'est le cadre entier qui est gardé.

![Le graphe entier, citation comprise.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-12-24.jpg>)

### 21. La machine, vue par l'utilisateur. · [13:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=780s)

Un fond noir, « /statechart », un graphe de machine à états, et l'URL github.com/cursor/plugins/tree/main/pstack. Elle s'excuse du flash. Le skill s'appelle state chart, dans le plugin qu'elle prononce « P stack, potato stack ».

Il dessine la machine du point de vue de l'utilisateur, plus simple à relire à côté des vidéos et des screenshots. Le slide écrit /statechart et pstack.

![Le flash, et l'URL.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-13-00.jpg>)

### 22. Et alors. · [13:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=810s)

« ok so what », et le dessin d'elle sur une fusée-patate. Elle dit : regardons à quoi ressemble la terre promise, et ce qu'on obtient en échange.

![La transition vers les chiffres.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-13-30.jpg>)

### 23. Onze mille, et 10 926. · [13:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=820s)

« grok bot team merged 11k PRs in oct ». Les barres lues sur le graphe : juin 809, juillet 1 784, août 4 203, septembre 5 648, octobre 10 926. Le coin : 23 390 total. Elle dit « a ridiculous 11,000 ».

Le titre dit 11k. La barre d'octobre dit 10 926. Le total affiché est 23 390. Le transcript écrit « Growth Bot ». Le titre du slide dit grok bot.

![11k dans le titre. 10 926 sur la barre.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-13-40.jpg>)

### 24. Une stable, à peu près une fois par jour. · [13:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=828s)

« desktop app releases a month ». Total : 41. Août, depuis le lancement : 7, médiane 44 heures. Septembre : 19, médiane 25 heures. Octobre : 15, médiane 28 heures. 7 + 19 + 15 font les 41 du coin.

Elle dit qu'ils coupent une stable à peu près une fois par jour. Le décompte d'octobre est 15. C'est l'écart médian, 25 à 28 heures, qui correspond à « about once a day ».

![15 en octobre. 28 heures d'écart.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-13-48.jpg>)

### 25. Tout le monde est plus productif. · [14:06](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=846s)

« everyone is more productive ». Des silhouettes empilées, un repère « launch, aug 11 ». Le total d'octobre est 227, le chiffre qu'elle dit : environ 227 personnes qui ont contribué au moins une pull request en octobre.

La légende : 1 000+ PRs, core ; 100–999, core ; 10–99, casual ; 2–9, drive by ; 1 PR, drive by. Les totaux mensuels lus sur le graphe : juin 15, juillet 48, août 95, septembre 163, octobre 227. Les segments du milieu ne sont pas tous lisibles.

![227, le total d'octobre.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-14-06.jpg>)

### 26. Un demi pour cent, et 0,47 %. · [14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864s)

« revert rate », « % of commits reverted ». Juin 0,98 %, juillet 0,61 %, août 0,47 %, septembre 0,48 %, octobre 0,47 %. Elle dit que c'est stable autour d'un demi pour cent, et que le taux relatif a baissé.

Octobre est à 0,47 %. Juin était à 0,98 %. Le slide compte des commits. Elle parle du nombre de pull requests reverted.

![Des commits, sur le graphe.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-14-24.jpg>)

> « But actually, the number of PRs that get reverted has actually gotten lower on a relative basis and is steady at about half a percent. »

### 27. La vélocité, avec le plafond. · [14:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=882s)

« velocity without compromise », la grille une fois dessinée. Elle dit que le démarrage, la frappe, l'ouverture d'un nouveau chat et le changement de chat sont plus rapides, qu'il y a un plafond, et que c'est déjà plus rapide que beaucoup d'interfaces d'agents.

Le slide donne les pourcentages. Démarrage à froid, −34 %, 2 304 ms à 1 395 ms. Frappe dans un chat court, médiane −26 %, 3,8 ms à 2,8 ms, « one frame ». Chat long, médiane −65 %, 8,4 ms à 2,9 ms. Et des lignes dans l'autre sens : redimensionner la fenêtre, +130 %, 3,0 ms à 6,9 ms ; mémoire au repos, +12 %, 488 à 545 MiB ; CPU au repos, +100 %, 0,40 % à 0,80 % ; JS et CSS au démarrage, +285 %, 2,0 Mo à 7,7 Mo.

La note, sur le slide : « there is a ceiling, but electron apps can be decently fast (i am however toying with the idea of a rust rewrite) ». Elle parle du plafond. La ligne sur Rust est dans la note.

![La grille, une fois les chiffres dessinés.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-14-42.jpg>)

### 28. Les cinq étages, à l'encre. · [15:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=918s)

La pyramide, cette fois avec les cinq étages à l'encre. Elle reprend l'ordre : d'abord le codebase, ensuite les lints, ensuite la vérification, avant une factory. Le dessin du début grisait encore verification, prose et revue. Celui-ci ne grise plus rien.

![Plus rien en gris.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-15-18.jpg>)

### 29. Faut-il construire une software factory ? · [15:36](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=936s)

« should i build a software factory* ? », et la note : « aka should i automate writing, shipping, deploying code? ». Elle dit que la vérification doit être solide, et que beaucoup de ce qui précède est un préalable.

Puis la phrase : si la boucle interne produit du slop, automatiser cette boucle produit plus de slop, et il faut jeter de plus en plus de tokens sur le problème. Le carton pose la question. La phrase est dite pendant qu'il est encore à l'écran.

![La question, et la note.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-15-36.jpg>)

> « And if your inner coding loop produces slop, then automating that loop just produces more slop »

### 30. Améliorer la boucle avant de l'automatiser. · [15:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=954s)

Le schéma : « don't automate a bad loop ». À gauche, « low trust / most people get stuck here » : agent writes slop code, human verifies it, issues found. À droite, « high trust / after the poteto pyramid » : agent writes good code, agent verifies it, issues found. La légende : « improve your loop before automating! ».

La phrase en cours dit autre chose : une fois ces investissements faits dans le codebase, l'analyse statique, et la vérification runtime et formelle, beaucoup de choses deviennent possibles, et on peut construire sa factory par-dessus. Le transcript entend « runtime informal verification ». Elle vient de nommer les deux, runtime et formelle, sur les cartons d'avant.

![Les deux boucles.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-15-54.jpg>)

### 31. Grok Bot, comme boucle externe. · [16:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=972s)

« grok bot as your outer loop ». Les déclencheurs : feedback on X, linear ticket created, new slack msg, cron/schedule, datadog/sentry alert. Au centre, « shared Team Bot that everyone on your team can use », branché sur la boucle interne : agent writes good code, agent verifies it, issues found. Le lien : x.ai/bot.

Elle dit que Grok Bot sert à construire cette boucle externe : des connecteurs, des routines qui lancent des Cursor cloud agents, et de quoi orchestrer des centaines ou des milliers d'agents. Le transcript écrit « Graph Bot ». Le titre du slide dit grok bot.

![Le schéma, avant la capture.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-16-12.jpg>)

### 32. Cinquante bugs, sur le fil. · [16:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=990s)

Même titre, autre panneau : un fil « Linux fuzz results », signé sandcastle. « 50 distinct bugs ». NEW : 3 bugs, 0 high, 2 medium, 1 low. PRE-EXISTING : 47 bugs, 1 high, 9 medium, 37 low. Des chemins sont masqués. Le lien, encore, x.ai/bot.

Elle dit qu'à chaque release, Grok Bot ouvre un projet Cursor qui fuzz le build comme un vrai utilisateur, ouvre des PR de correctif, et auto-merge, parce que le codebase est assez bon pour que la plupart du code produit n'ait plus besoin d'une revue humaine profonde. Les 50, les 3 et les 47 sont sur la capture.

![La capture, sous le même titre.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-16-30.jpg>)

### 33. Sauf le vôtre. · [17:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1020s)

Le carton de fin reprend « all code is slop » et ajoute, en rose, « (except yours) ». Même signature : poteto (aka lauren tan), Grok Bot @ SpaceXSI. Le carton d'ouverture n'avait pas la parenthèse. Le titre de la talk, lui, dit Except Mine.

Elle dit qu'avec des fondations solides et une architecture organique, on peut transformer le slop en or, et livrer à haute qualité et haute vélocité. Elle se présente : « My name is Potato, also known as Lauren. »

![Le carton de fin ajoute (except yours).](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-17-00.jpg>)

> « So when you have solid foundations and good organic architecture, you can turn slop into gold and you can ship with high quality uh high velocity without compromising on quality. »

## Questions ouvertes

- Le titre dit 11k, elle dit 11 000, la barre d'octobre lit 10 926, et son graphe personnel titre 3 000 au-dessus d'une barre d'octobre dans les 3 100, pour un total de 10 732. Qu'est-ce qui compte comme une pull request, et pour qui ?
- Le slide des reverts mesure le pourcentage de commits annulés, 0,47 % en octobre. Elle parle du nombre de PR reverted, autour d'un demi pour cent. Qu'est-ce qui passe encore par une revue humaine avant l'auto-merge, quand le fil de fuzz montre encore 47 bugs préexistants ?
- TLA+ et Lean ont déjà trouvé des bugs, et elle dit que ce n'est pas une silver bullet. Quels flux sont bloqués par une preuve avant le merge, et la réécriture Rust notée sur la grille de perfs est-elle un projet ou une parenthèse ?

# English

**All Code Is Slop (Except Mine)**

**Tout code est du slop, sauf le mien**

Lauren Tan, Principal Engineer · Grok Bot, SpaceXSI · AI Code Summit

[YouTube](https://www.youtube.com/watch?v=O_zcc6Xl12g) · 17:31 · 14 November 2026 · [Transcript](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md>)

---

## Slop into gold · [0:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=24s)

She asks who has opened someone else's code and thought, all of this is slop. She has too. The opening card says "all code is slop", signed poteto (aka lauren tan), Grok Bot @ SpaceXSI. The lower third carries the talk title, All Code Is Slop (Except Mine), and Lauren Tan, Principal Engineer, SpaceX. The parenthesis "(except yours)" is not there yet. It arrives on the closing card.

The drawing beside it sets two castles against each other. OUR BLESSED CRAFT: our glorious agents, our great prompting, our noble iteration, our heroic 4000-line PR. THEIR BARBAROUS SLOP: their wicked agents, their primitive prompts, their backward vibe coding, their brutish 4000-line PR. Last month, she says, she shipped 3,000 pull requests to production. The chart titles the same thing. The readable bars run from 68 in March to a little over 3,100 in October, and the corner marks 10,732 in total. The title and the sentence both round that to 3,000.

Before agents, that volume belonged to the exceptions, the coding machines, like the weekend Bret Taylor rewrote Google Maps. With agents, anyone can be one. The next card says quality & quantity, everyone can be a coding machine, and the new meta is shipping fast without compromising on quality. She says it: the job now is to hold or improve quality while productivity takes off.

Some people call that a software factory. She calls it trust, the kind you build by investing in the agent's environment. Six months to get to merging thousands of PRs, many of them while asleep. The trust curve rises fast and then flattens toward frontier, from 1 agent to thousands. The loop where most people get stuck: the agent writes slop, a human verifies it, issues are found.

> « But today I'm going to convince you that you can turn that slop into gold. »

![The same castle, two captions.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-00-40.jpg>)

![The title says 3,000. The corner says 10,732.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-00-48.jpg>)

![The thesis, on the card.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-01-06.jpg>)

![Trust, from 1 agent to thousands.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-01-24.jpg>)

![Where most people get stuck.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-01-36.jpg>)

## In brief

- The job, she says, is to hold or improve quality while the volume takes off. Trust is not blind: it is the agent's environment.
- The cheap layers are the codebase and static analysis. Prose and human review sit at the tip, where it costs.
- Dune makes the right path the only path: one folder per feature, import bans, useEffect banned in product code. Comments go from 65,824 on July 31 to 1,227. She says 99%.
- The tokens go to verification. Cindy's slide says 70%. Beside that: the feature map and the CLI, TLA+ and Lean, Bombadil.
- In October she says 11,000 team PRs. The bar reads 10,926. October's revert rate is 0.47% of commits, and she says half a percent of PRs. 227 people contributed at least one PR. And you do not automate a bad loop.

## Key points

### 1. The cost sits at the bottom. · [2:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=132s)

The pyramid is upside down, and the cost arrow points down. At the top, in bold: the codebase (good API design, architecture, refactoring) and static analysis (lints, types, compilers, tests, CI). Below, in grey: verification, prose (rules, skills, AGENTS.md), human review.

She says the first two layers are deterministic. Once they are in place they run on every code change, and that is the most leverage for the least effort.

![The first two layers, in bold.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-02-12.jpg>)

> « So, this inverse pyramid is how I think about where to spend time on your agent's environment. »

### 2. The bold moves to verification. · [2:36](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=156s)

Same drawing, a different layer in bold: verification, formal and runtime. She says it costs more, and the foundations come first. Right after, she talks about prose, rules, skills, agents.md, and human review at the tip, the most expensive layer.

On screen, the bold stays on verification. Prose is in the sentence. The slide does not highlight it.

![Another layer, the same drawing.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-02-36.jpg>)

### 3. Code is memory. · [3:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=198s)

"code is memory", in large type, over a faded pyramid. The codebase, she says, is one of the largest inputs to the agent. Agents copy what they see. If they see bad code, they write bad code.

She puts her own volumes on it: in 2024, maybe three pull requests. Today, more like 300. Agents do not only speed up writing. They speed up copying.

![The codebase, as an input.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-03-18.jpg>)

### 4. Organic architecture. · [4:08](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=248s)

The garden is titled Organic Architecture. Two planted towers, not a diagram. She compares the job to gardening: pull the weeds, plant what you want to see grow. The building in the picture was built so each addition follows the shape already there.

A codebase works the same way. She wants the next copy to land on good code. The untitled towers, a minute earlier, are the same drawing before the caption.

![The garden, once the title has landed.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-04-08.jpg>)

> « And the analogy that I like to use is that your codebase is kind of like a garden. »

### 5. Each copy makes the next more likely. · [4:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=282s)

The card says "each copy makes the next copy more likely". Three copy arrows, weeds, and "one workaround" becoming "the pattern". She is talking about workarounds, anti-patterns, deprecated code, and tech debt: all of it gets copied, like weeds or pests.

![The slide says more likely.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-04-42.jpg>)

### 6. Read the code, sometimes. · [4:56](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=296s)

Another card: "yes, you should read the code sometimes", and a speech bubble, "Walk me through this code." In those seconds she says something else. Make the codebase pristine so agents copy the good stuff, then move on to real examples.

The sentence on the slide is on screen. It is not in the passage.

![The sentence is on the card.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-04-56.jpg>)

### 7. Dune, the frame and the bans. · [5:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=318s)

Dune, "a framework for agents". The box: app framework, navigation, rendering, IPC. Three bars: one folder per feature, strict import bans, no comments in code. She introduces Dune as the client framework for Grok Bot, in the vein of Next.js for Electron apps. The interesting part, she says, is the constraints and the lint rules.

The slide already prints "no comments in code" while she is still introducing the framework. The transcript hears "Graph Bot" and "Dunanaps". The card says Dune. The product, on the other cards, is Grok Bot.

![The framework, and the three bars already.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-05-18.jpg>)

### 8. Nuance leads to slop. · [5:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=354s)

"nuance tends to lead to slop", and in pink, "just design better APIs". She is talking about useEffect: it takes a PhD to use well, agents are bad at it, it is banned in product code, and it is only allowed inside Dune's APIs.

useEffect is in the sentence. It is not printed on this card.

![The card talks about APIs. She talks about useEffect.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-05-54.jpg>)

> « And one such lesson is that anything that requires nuance to use well often leads to slop. »

### 9. The folder is context. · [6:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=414s)

The finished diagram: "directory structure is a form of context". electron-renderer (features, client, primitives) and electron-main (startup, notifications, update). A dashed arrow with an X, "not even types", between features and startup. In the middle, in orange, shared / shared types.

Below, a panel the speech does not comment on: tibo.dog, a side project, src/sim/tick.hot.ts, "runs every tick", "no allocations". She says Cursor's agents were importing main-thread code into the renderer. Grok Bot forbids it, with a dependency-graph analyzer and lint rules.

![The diagram once the X is drawn.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-06-54.jpg>)

### 10. Unsolicited markdown. · [7:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=432s)

"stop agents from writing unsolicited markdown". The robot says "I made it up". She asks "Source?". Pages labeled .md everywhere. She says agents use markdown, comments, rules, and skills to justify not doing the right thing, and that a small correction makes them over-rotate.

![The robot, and the question.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-07-12.jpg>)

### 11. Quick fixes considered harmful. · [7:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=468s)

"quick fixes considered harmful". September 9: a comment, "release later, in case it comes back", setTimeout(() => release(id), 0), "fixes a flicker", and the agent, "it would be a larger change". October 3, copied into a shared module. October 17, a blue box: 183 timers.

She names setTimeout, requestAnimationFrame, and requestIdleCallback, patches between VS Code's imperative style and React's declarative one. The timers ended up causing GC and jank. She says "you can see in red here". The frame shows an orange box and a black caption.

![183 timers, in blue.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-07-48.jpg>)

### 12. Comments are liabilities. · [8:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=510s)

"comments are liabilities". Pink bar, July 31: 65,824. Green bar, today: 1,227. The footnote: also see /no-comments in pstack, github.com/cursor/plugins. She says they banned 99% of comments, because they go stale, humans don't read them, and they give agents an escape hatch.

1,227 out of 65,824 is about 2% left. The "99%" is her rounding. The chart is the count. The transcript writes "Grabot". The product on the cards is Grok Bot.

![65,824, then 1,227.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-08-30.jpg>)

### 13. Nothing left to review. · [9:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=570s)

"whenever you correct your agent". A green staircase, July 1 to November 1. The readable steps: 38, 90, 139, 149, 157, and a last step cut off at the edge, in the 160s. The caption: "lint against it or categorically eliminate the problem".

She says every correction becomes a deterministic check, or a categorical elimination through the API and the architecture, until there is nothing left to review, and agents merge most of their own PRs. The step heights are on the slide.

![The readable steps, and the last one cut off.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-09-30.jpg>)

> « And at some point you'll realize there's there's nothing left to review. »

### 14. Verification is the main step. · [9:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=588s)

"verification is the most important step", over a faded pyramid. She moves into verification. Review, she says, shrinks to artifacts: videos, screenshots, diagrams, formal verification.

The card carries the title. The list of artifacts is in the sentence.

![The title, over the pyramid.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-09-48.jpg>)

### 15. Runtime verification. · [10:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=648s)

The finished panel, "runtime verification". A feature map: what features exist, how users reach it, what proves it works. A CLI: `$ app aria-click --accessible-name "Settings"`, `$ app snapshot`, `$ app screenshot proof.png`, "drive the real app". And "agent checks its own work". The footnote: /create-verification-skill, in pstack, github.com/cursor/plugins.

She says the agent runs the real code with human debugging tools, the Chrome DevTools protocol. The feature map is a sitemap from the user's point of view, so "the thingy in the left sidebar" has a shared vocabulary. The CLIs get reused, tested, and spend fewer tokens. The earlier frames show the map alone, before the CLI.

![The map, then the CLI.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-10-48.jpg>)

### 16. Formal verification. · [11:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=672s)

"formal verification". Two bubbles. TLA+: "Model a state machine. Check that its rules hold." Lean: "Write proofs about code. Check every logical step." Two cards: a TLA+ model that checks every state is handled, a Lean proof that looks for bugs in the implementation. The footnote: /create-formal-verification-skill.

She gives the cases: TLA+ for notifications across devices, Lean for a custom virtualization library, no flicker and no jitter. Promising, bugs found, and it is not a silver bullet. The examples are in the sentence. The card stays with the definitions.

![The definitions. The examples are spoken.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-11-12.jpg>)

### 17. Property-based UI testing. · [11:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=702s)

"ui property based testing", and the link github.com/antithesishq/bombadil. The picture is a still: a messy "dev smoke" chat, a Settings pane, broken text. She says the video is very fast, and that Bombadil has already caught a few UI bugs.

The frame does not give a count.

![The still. Not a count.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-11-42.jpg>)

### 18. The subtle bugs that land. · [12:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=720s)

A tweet from Cindy Sridharan, @copyconstruct, May 15, 2026. The highlighted line: multiple AI-generated PRs with subtle bugs got merged, and it took several extra days and a lot of manual verification to fix them. She reads that as the hidden cost of velocity.

The tweet is on screen. She does not put a number of her own on this card.

![The May 15 tweet.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-12-00.jpg>)

### 19. Seventy percent of the tokens, on verification. · [12:06](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=726s)

A second tweet, November 5, 2026, over the first one fading behind. "70% of my daily token spend goes into verifying patches, and only ~20-30% into creating them." She says it tracks her own use: most of her tokens go to verification.

The 70% is Cindy's, on the slide. She says "most of my token usage", with no percentage of her own.

![The 70% is Cindy's.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-12-06.jpg>)

> « And now, 6 months later, she says that 70% of her daily tokens go into verification. »

### 20. A golden age of testing. · [12:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=744s)

The full chart, "PRE-PRODUCTION" against "TESTING IN PRODUCTION": deploy, release, post release. The caption: chart from this tweet by Cindy Sridharan (@copyconstruct), redrawn, November 5, 2026. On the left, a quote: a decade-long dream, now necessary if you want to trust agent-generated code.

The columns stack the techniques, from unit tests to chaos, through canaries and feature flags. She says none of them are new. They used to be too expensive to write and maintain. Agents cut that cost. She talks about a golden age of testing and verification. The later zoom crops the quote. The full frame is the one kept.

![The full chart, quote included.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-12-24.jpg>)

### 21. The machine, from the user's side. · [13:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=780s)

A black field, "/statechart", a state-machine graph, and the URL github.com/cursor/plugins/tree/main/pstack. She apologizes for the flash. The skill is called state chart, in the plugin she pronounces "P stack, potato stack".

It draws the machine from the user's point of view, easier to review next to videos and screenshots. The slide spells /statechart and pstack.

![The flash, and the URL.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-13-00.jpg>)

### 22. So what. · [13:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=810s)

"ok so what", and a drawing of her on a potato rocket. She says: let's look at what the promised land looks like, and what you get in return.

![The turn into the numbers.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-13-30.jpg>)

### 23. Eleven thousand, and 10,926. · [13:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=820s)

"grok bot team merged 11k PRs in oct". The bars read off the chart: June 809, July 1,784, August 4,203, September 5,648, October 10,926. The corner: 23,390 total. She says "a ridiculous 11,000".

The title says 11k. The October bar says 10,926. The printed total is 23,390. The transcript writes "Growth Bot". The slide title says grok bot.

![11k in the title. 10,926 on the bar.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-13-40.jpg>)

### 24. A stable, about once a day. · [13:48](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=828s)

"desktop app releases a month". Total: 41. August, from the launch: 7, median 44 hours. September: 19, median 25 hours. October: 15, median 28 hours. 7 + 19 + 15 make the 41 in the corner.

She says they cut a new stable about once a day. The October count is 15. It is the median gap, 25 to 28 hours, that matches "about once a day".

![15 in October. A 28-hour gap.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-13-48.jpg>)

### 25. Everyone is more productive. · [14:06](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=846s)

"everyone is more productive". Stacked figures, a mark "launch, aug 11". The October total is 227, the number she says: about 227 people who contributed at least one pull request in October.

The legend: 1,000+ PRs, core; 100–999, core; 10–99, casual; 2–9, drive by; 1 PR, drive by. The monthly totals read off the chart: June 15, July 48, August 95, September 163, October 227. The middle segments are not all readable.

![227, the October total.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-14-06.jpg>)

### 26. Half a percent, and 0.47%. · [14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864s)

"revert rate", "% of commits reverted". June 0.98%, July 0.61%, August 0.47%, September 0.48%, October 0.47%. She says it is steady at about half a percent, and that the relative rate got lower.

October is 0.47%. June was 0.98%. The slide counts commits. She talks about the number of pull requests reverted.

![Commits, on the chart.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-14-24.jpg>)

> « But actually, the number of PRs that get reverted has actually gotten lower on a relative basis and is steady at about half a percent. »

### 27. Velocity, with the ceiling. · [14:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=882s)

"velocity without compromise", the grid once it has finished drawing. She says startup, typing, opening a new chat, and switching chats got faster, that there is a ceiling, and that it is already faster than many agent UIs.

The slide has the percentages. Cold launch, −34%, 2,304 ms to 1,395 ms. Typing in a short chat, median −26%, 3.8 ms to 2.8 ms, "one frame". Long chat, median −65%, 8.4 ms to 2.9 ms. And lines the other way: resize the window, +130%, 3.0 ms to 6.9 ms; idle memory, +12%, 488 to 545 MiB; idle CPU, +100%, 0.40% to 0.80%; JS and CSS at startup, +285%, 2.0 MB to 7.7 MB.

The footnote, on the slide: "there is a ceiling, but electron apps can be decently fast (i am however toying with the idea of a rust rewrite)". She talks about the ceiling. The Rust line is in the footnote.

![The grid, once the numbers have drawn.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-14-42.jpg>)

### 28. All five layers, in ink. · [15:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=918s)

The pyramid again, this time with all five layers in ink. She restates the order: the codebase first, then the lints, then verification, before a factory. The early drawing still greyed verification, prose, and review. This one greys nothing.

![Nothing left grey.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-15-18.jpg>)

### 29. Should you build a software factory? · [15:36](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=936s)

"should i build a software factory*?", and the footnote: "aka should i automate writing, shipping, deploying code?". She says verification has to be strong, and that a lot of what came before is a prerequisite.

Then the line: if the inner loop produces slop, automating that loop produces more slop, and you have to throw more and more tokens at the problem. The card asks the question. The sentence is spoken while it is still on screen.

![The question, and the footnote.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-15-36.jpg>)

> « And if your inner coding loop produces slop, then automating that loop just produces more slop »

### 30. Improve the loop before automating it. · [15:54](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=954s)

The diagram: "don't automate a bad loop". On the left, "low trust / most people get stuck here": agent writes slop code, human verifies it, issues found. On the right, "high trust / after the poteto pyramid": agent writes good code, agent verifies it, issues found. The caption: "improve your loop before automating!".

The sentence underway says something else: once those investments are in the codebase, static analysis, and runtime and formal verification, many things become possible, and you can build a factory on top. The transcript hears "runtime informal verification". She has just named both, runtime and formal, on the cards before.

![The two loops.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-15-54.jpg>)

### 31. Grok Bot, as the outer loop. · [16:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=972s)

"grok bot as your outer loop". The triggers: feedback on X, linear ticket created, new slack msg, cron/schedule, datadog/sentry alert. In the middle, "shared Team Bot that everyone on your team can use", wired to the inner loop: agent writes good code, agent verifies it, issues found. The link: x.ai/bot.

She says Grok Bot is how you build that outer loop: connectors, routines that kick off Cursor cloud agents, and a way to orchestrate hundreds or thousands of agents. The transcript writes "Graph Bot". The slide title says grok bot.

![The diagram, before the screenshot.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-16-12.jpg>)

### 32. Fifty bugs, in the thread. · [16:30](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=990s)

Same title, another panel: a thread, "Linux fuzz results", from sandcastle. "50 distinct bugs". NEW: 3 bugs, 0 high, 2 medium, 1 low. PRE-EXISTING: 47 bugs, 1 high, 9 medium, 37 low. Some paths are redacted. The link, again, x.ai/bot.

She says that on a new release, Grok Bot spins up a Cursor project that fuzzes the build like a real user, opens fix PRs, and auto-merges, because the codebase is good enough that most product code no longer needs deep human review. The 50, the 3, and the 47 are on the screenshot.

![The screenshot, under the same title.](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-16-30.jpg>)

### 33. Except yours. · [17:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1020s)

The closing card returns to "all code is slop" and adds, in pink, "(except yours)". The same sign-off: poteto (aka lauren tan), Grok Bot @ SpaceXSI. The opening card did not have the parenthesis. The talk title says Except Mine.

She says that with solid foundations and organic architecture, you can turn slop into gold, and ship at high quality and high velocity. She signs off: "My name is Potato, also known as Lauren."

![The closing card adds (except yours).](<All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.frames/frame-17-00.jpg>)

> « So when you have solid foundations and good organic architecture, you can turn slop into gold and you can ship with high quality uh high velocity without compromising on quality. »

## Open questions

- The title says 11k, she says 11,000, the October bar reads 10,926, and her own chart titles 3,000 over an October bar in the low 3,100s, with a total of 10,732. What counts as a pull request, and for whom?
- The revert slide measures the percentage of commits reverted, 0.47% in October. She talks about the number of PRs reverted, about half a percent. What still goes through a human before auto-merge, when the fuzz thread still shows 47 pre-existing bugs?
- TLA+ and Lean have already found bugs, and she says it is not a silver bullet. Which flows are blocked by a proof before merge, and is the Rust rewrite footnoted on the performance grid a project or a parenthesis?
