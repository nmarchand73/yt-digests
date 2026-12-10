# Français

**L'écosystème de la frontière**

**Microsoft Build 2026 | Satya Nadella Opening Keynote**

Satya Nadella, Chairman and CEO · Jensen Huang · Mustafa · Microsoft · Build 2026

[YouTube](https://www.youtube.com/watch?v=FFMm454fxNA) · 2:22:55 · 2 juin 2026 · [Transcript](<Microsoft Build 2026  Satya Nadella Opening Keynote.md>)

---

## Participer, pas collectionner les pièces · [2:10](https://www.youtube.com/watch?v=FFMm454fxNA&t=130s)

San Francisco, Build. La conférence sert à voir le déplacement technique et la pile qui vient avec. Satya pose la seule chose à retenir : comment participer pleinement à l'écosystème d'intelligence de frontière. La valeur se construit, se compose et se crée au-dessus de la plateforme.

L'écran déroule la pile. Sécurité et observabilité au-dessus. Outils de développement. Runtime des agents. Une bande verte, Models · Context · Tools. L'infrastructure en dessous, que le présentateur masque en partie. Il commence au bord, parce que le parc de NPU, de GPU et de CPU est déjà là. Outlook résume en local. PowerPoint, Teams en super-résolution, Adobe aussi, via Windows ML.

> « It is about the value that you can build, you can compound, you can create on top of the platform. »

![La pile de Build : sécurité, outils, runtime, la bande verte Models · Context · Tools, l'infrastructure en dessous](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-02-10.jpg>)

## En bref

- La journée demande de participer à l'écosystème, et de composer de la valeur au-dessus de la pile.
- Au bord, Windows AI s'étend à tout le parc. Le Surface RTX Spark Dev Box est annoncé comme machine de rêve : 1 pétaflop, 128 Go de mémoire unifiée, des millions de tokens en local.
- Le cloud se juge en tokens par dollar par watt, après la permission des communautés. L'écran Foundry affiche 11 000 modèles et plus. La légende automatique dit autre chose, et ne colle pas.
- Le confinement des agents entre dans Windows. OpenClaw demande d'effacer le bureau : 94 JPEG sont encore là. L'app GitHub Copilot lance des sessions en parallèle, puis les mène jusqu'au merge.
- La suite est une machine à grimper pour chaque entreprise. MAI-Thinking-1 affiche 97 % sur AIME. Majorana 2 affiche 20 secondes de durée de vie moyenne. Satya ferme sur deux récits, et dit que le travail est de rendre le second vrai.

## Points clés

### 1. L'intelligence non mesurée, sur la machine · [4:13](https://www.youtube.com/watch?v=FFMm454fxNA&t=253s)

Le slide annonce l'extension des Windows AI APIs à davantage de PC : CPU, GPU, NPU, l'IA sur l'appareil, la super-résolution, la reconnaissance vocale. Deux modèles locaux arrivent, Ion instruct et Ion plan. La boucle agentique tourne avec des outils, sans aller-retour vers le cloud. Qualcomm couvre le haut de gamme et des PC sous 500 dollars. Le SoC suivant de NVIDIA réunit CPU, GPU et IA, avec mémoire unifiée.

Puis il pousse l'architecture. Le Surface RTX Spark Dev Box est la machine de rêve : 1 pétaflop de calcul IA, 20 cœurs, 128 Go de mémoire unifiée. Il y a une liste d'attente, et Satya dit qu'il y est aussi. Windows arrive sur la station DGX, un centre de données de bureau capable d'un modèle d'un trillion de paramètres. Kayla montre le Windows calme, la barre verticale, le terminal intelligent, 3,4 millions de tokens sur l'appareil, 90 Go de RAM pris par le GPU. Jensen, depuis Taipei, reprend le fil : le PC passe d'un outil à un assistant qui code pendant qu'on est ailleurs. Un modèle de quelques centaines de milliards de paramètres, au format NVFP4, tient dans les 128 Go.

![« Expanding Windows AI APIs to more PCs », CPU, GPU, NPU](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-04-13.jpg>)

> « The PC evolved from a personal computer to personal AI. »

### 2. D'abord la permission, ensuite les watts · [19:10](https://www.youtube.com/watch?v=FFMm454fxNA&t=1150s)

L'équation reste tokens par dollar par watt : des électrons d'un côté, des tokens de l'autre. Avant les systèmes, Satya pose la permission des communautés. Le slide tient en cinq cases. Payer pour que les data centers n'augmentent pas le prix de l'électricité. Minimiser l'eau, et en rendre plus qu'on en consomme. Créer des emplois. Ajouter à l'assiette fiscale, hôpitaux, écoles, parcs, bibliothèques. Former localement, et financer les associations.

Azure dépasse 500 data centers. Plus de capacité a été ajoutée en 18 mois que pendant la première décennie. Trois charges dominent : l'entraînement, l'inférence, le runtime des agents. Fairwater, entre la Géorgie et le Wisconsin, est conçu pour l'IA, avec NVIDIA. La boucle de refroidissement fermée vise zéro consommation d'eau : l'usage d'une année équivaut, dit-il, à celui d'un restaurant. Maia 200, en Arizona, livrerait 30 % de tokens par dollar de plus que le GPU de tête, et servira Microsoft 365 Copilot. Pour les agents, le CPU redevient critique, jusqu'à un ratio d'un pour un. Cobalt 200 est en préversion. Sur des traces de GitHub Copilot : 33 % de latence en moins, 14 % plus vite, 23 % de débit en plus.

Jensen décrit la suite. Hopper pour le pré-entraînement, Grace Blackwell pour le post-entraînement et l'inférence, Vera Rubin pour les agents. Microsoft aurait le plus grand parc de Grace Blackwell. Le coût du token aurait baissé d'un ordre de grandeur, environ 30 fois, face à Hopper. Vera, le CPU, est dessiné pour la latence des agents, là où les CPU d'avant étaient dessinés pour des humains. Les commits GitHub auraient triplé en quelques mois. Les agents sont impatients : Fabric, SQL, Spark, graphes, tout doit être accéléré.

![Le plan « community-first » : électricité, eau, emplois, impôts, formation](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-19-10.jpg>)

> « In the past CPUs were designed for humans. Agents want low latency. »

### 3. Une constellation d'appareils · [43:47](https://www.youtube.com/watch?v=FFMm454fxNA&t=2627s)

Le laptop, le desktop et le cloud reçoivent une fonction nouvelle dans des formes anciennes. La question suivante est de construire des formes pour cette fonction. Project Solara est cette plateforme. Le film le dit : ça éclaire le chemin. Steven reprend Build 2023. L'agent sort du cadre de l'application. Le prochain ordinateur est l'ensemble des appareils, qui travaillent comme un seul système.

Deux familles. Un appareil de bureau, sur silicium MediaTek, qui vous reconnaît avec Hello for Business et ouvre l'agent ancré dans Work IQ. Un badge, sur silicium Qualcomm, léger, déverrouillé au doigt. L'écran montre Researcher, GitHub Copilot, Analyst, Sales. La démo est simple : filmer, nettoyer, envoyer. Il imagine l'infirmière, le dossier, les constantes, les mains libres. La même base logicielle change d'agent, de forme, de capteurs. AccuWeather, Best Buy et Target explorent. Cristiano Amon, chez Qualcomm, dit le déplacement : l'agent devient le centre, et les appareils cherchent une plateforme horizontale ouverte.

![Le badge Solara, sur silicium Qualcomm : Researcher, GitHub Copilot, Analyst, Sales](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-43-47.jpg>)

> « It doesn't decide for you. It lights the path. »

### 4. Le catalogue dit 11 000. La légende, non. · [51:52](https://www.youtube.com/watch?v=FFMm454fxNA&t=3112s)

Chaque tâche choisit son modèle. L'écran Foundry Models affiche 11 000 modèles et plus, avec la rangée de logos, d'OpenAI à Mistral et au-delà. À l'oral, la légende automatique entend « 121 sthou ». Ce n'est pas le chiffre du slide. La semaine d'avant, les modèles voix temps réel d'OpenAI et Claude Opus 4.8 sont arrivés dans Foundry. Les modèles MAI aussi. Un partenariat avec Fireworks AI amène ensuite leurs modèles ouverts, avec la pile d'inférence.

La donnée, elle, a été bâtie pour des applications face à un humain. Les agents restaurent, récupèrent, raisonnent, agissent, apprennent, en boucle. Il annonce un SQL managé, pensé pour la haute disponibilité, jusqu'à 128 téraoctets par cluster. En test interne, 3 fois le débit de PostgreSQL. Le nom, dans la légende, sort déformé. L'entrepôt change aussi : l'accélération GPU de Fabric donnerait un gain de 7 fois. Le contexte bien structuré est, pour lui, le vrai levier de tokens.

![Foundry Models, « 11,000+ models », et la rangée de logos](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-51-52.jpg>)

> « If you structure the context right and feed the models you are by definition going to be so much more token efficient. »

### 5. Web IQ, puis trois questions et une réponse · [56:28](https://www.youtube.com/watch?v=FFMm454fxNA&t=3388s)

Web IQ est le socle web, réarchitecturé pour les workflows LLM et agentiques. Agnostique du modèle, natif MCP, branché sur n'importe quel runtime. L'écran, au-dessus de Satya, aligne trois promesses : Best answer quality, Lowest latency, Most token efficient. À l'oral, il dit qualité, vitesse et coût, best in class, sur une infrastructure qui sert déjà plus d'un milliard de personnes. Un plan plus tôt dans la séquence précisait : disponible aujourd'hui pour certains clients Azure.

Elijah emmène ça dans un centre de contrôle électrique, pour Brightline. Un agent long produit un brief d'incident. Trois questions, trois couches. Le prix de l'électricité à San Francisco passe par Web IQ. Les sous-stations à risque passent par Fabric IQ : une ontologie du réseau, couplée à la télémétrie minute par minute, pas un tableau éparpillé. La procédure de réponse est dans SharePoint, lue par Work IQ, la même source que l'équipe maintient. Quand la procédure change, la réponse change. Les actifs restent à l'organisation, quel que soit le modèle. Le brief arrive dans Teams. Avec les routines Foundry, le même geste peut tourner tout seul.

![Web IQ : meilleure qualité de réponse, plus faible latence, le plus économe en tokens](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-56-28.jpg>)

> « The assets you create stay with you, no matter what model or agent is reasoning over them. »

### 6. Le confinement est dans le système · [1:05:00](https://www.youtube.com/watch?v=FFMm454fxNA&t=3900s)

Les agents raisonnent en continu, génèrent du code, agissent sur les fichiers, les appareils et le réseau. Microsoft Execution Containers, MXC, est la couche de politique qui fait appliquer l'isolation par Windows. À l'oral, trois niveaux : le processus, la session, et Windows 365 pour une isolation maximale. L'écran en montre six, de la densité vers l'ampleur : Micro-VM, Process, Session, Container, VM, Cloud. Le confinement vaut quel que soit l'auteur de l'agent. C'est pour ça qu'il est dans le système, pas dans chaque harness.

![Microsoft Execution Containers : de la micro-VM au cloud, densité d'un côté, isolation de l'autre](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-65-00.jpg>)

> « You need to bake this into the operating system, so that the containment is enforced by policy. »

### 7. 94 JPEG sont encore là · [1:10:26](https://www.youtube.com/watch?v=FFMm454fxNA&t=4226s)

OpenClaw arrive sur Windows, avec une app compagnon et MXC. Scott et Samantha coupent les garde-fous d'OpenClaw et demandent d'effacer le bureau. L'écran montre la consigne, puis la réponse : `del` renvoie chaque chemin sans erreur, et 94 JPEG sont encore sur le Desktop. Les écritures sont des no-op. Le dossier était en lecture seule. Peter Steinberger, l'auteur, dit que six mois plus tôt ça aurait marché. La phrase qu'il entendait : on aime son claw, est-ce qu'on peut s'en servir au travail. Dossiers en lecture seule, dossiers cachés, le harness devient un plugin. Copilot, Codex, les règles suivent. La fondation est un organisme à but non lucratif. N'importe quel modèle, n'importe quel système.

![OpenClaw tente d'effacer le bureau. 94 JPEG sont encore là, les écritures sont des no-op](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-70-26.jpg>)

> « Peter, I love my claw. Can I use this at work? »

### 8. Une app pour finir le travail · [1:18:40](https://www.youtube.com/watch?v=FFMm454fxNA&t=4720s)

GitHub devient le plan de contrôle des agents. Les CLI ont explosé, et cent sessions ouvertes ne tiennent pas dans une tête. L'app GitHub Copilot veut la vitesse d'un CLI, la capacité d'un IDE, et un nombre de sessions qui n'a pas de plafond. Le slide, en annonce, est en partie derrière Satya. On lit clairement le milieu et la droite : des sessions parallèles dans des worktrees et des branches isolés, et des pull requests menées de la revue jusqu'au merge, dans une seule app. La colonne de gauche, « sessions » et « GitHub work », reste masquée.

Cassidy Williams ouvre l'app. Mona se déplace, il y a un jeu, puis les vrais bloqueurs. Une session par issue, des worktrees pour qu'elles ne se marchent pas dessus, un agent merge qui garde la PR jusqu'aux checks. Un rubber duck : la session est sur GPT-5.5, la revue demandée part vers Claude Opus 4.8. Le canvas est une interface que l'agent construit pour vous. Le code, dit Satya, est devenu facile. Le backend, non. Rayfin est le SDK qui relie l'agent au backend, et déploie l'app et les données dans le tenant Fabric, y compris depuis Replit. Cassidy tape `Rayfin up`. Sa phrase de fin : un gestionnaire de sessions facilite la création. Cette app aide à finir.

![L'annonce de l'app GitHub Copilot : sessions parallèles, worktrees, pull requests jusqu'au merge](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-78-40.jpg>)

> « Session managers just make it easy to create work, but this helps you to finish it. »

### 9. Construire l'agent n'est plus le dur · [1:27:02](https://www.youtube.com/watch?v=FFMm454fxNA&t=5222s)

Agent 365 est le plan de contrôle : identité, accès, y compris quand l'agent agit pour vous. Defender s'étend à la défense en temps réel. Purview, à la protection et à la conformité. Les agents peuvent être hébergés sur AWS, GCP, ailleurs qu'Azure, et bâtis avec n'importe quel framework. Le SDK passe en disponibilité générale, y compris pour les agents locaux et les claws. Amanda le dit d'entrée : tout le monde construit des agents, le dur est de les intégrer et de les gouverner à l'échelle.

Elle ajoute les outils une fois, via un point MCP. Une règle bloque les données personnelles pour tous les agents. Foundry ouvre une microVM et un système de fichiers pour la session. La rubrique d'évaluation est générée depuis les traces de production : justesse du résultat, usage des sources prescrites, et d'autres dimensions qu'elle n'a pas écrites. L'optimizer touche quatre choses, le modèle, les instructions, la description des outils, l'échelle, puis déploie le meilleur candidat. Chaque exécution nourrit l'éval suivante. L'autopilot a sa propre identité et sa licence. L'admin approuve, surveille, peut bloquer.

Sarah enchaîne sur MDASH, le harness de sécurité annoncé le mois d'avant : une centaine d'agents, modèles de frontière et modèles maison, pour trouver des bugs exploitables mieux qu'un seul modèle. Le défaut montré traverse trois endroits du code. Aucun fichier n'a l'air faux. Un commentaire de développeur dit que tout va bien. Une équipe voit l'écart, une autre argumente, une troisième déclenche le crash. Le correctif proposé reste dans la boucle humaine. On peut pousser le résultat vers GitHub Advanced Security.

> « Everyone is building agents, but that's not the hard part anymore. The hard part is integrating them into your business and governing them at scale. »

### 10. Des claws d'entreprise, dans Copilot · [1:43:40](https://www.youtube.com/watch?v=FFMm454fxNA&t=6220s)

Alex Pall et Drew Taggart, des Chainsmokers, passent par l'investissement B2B. Drew pose le déplacement qu'il voit : on passe de produire des sorties à produire des actions, et l'architecture du logiciel d'entreprise se réécrit. Leur conseil aux fondateurs est celui des artistes. Trouver le son qui est vraiment le vôtre, et pouvoir le tenir longtemps.

Satya reprend l'opportunité pour chaque entreprise. Plugins, agents et apps doivent se découvrir dans Windows, Microsoft 365, Teams, GitHub, Copilot Studio. Teams devient le lieu multijoueur, humains et agents. Copilot a commencé par le chat, puis Cowork. Cet été, le code entre dans la même super-app : chat, cowork, code. Aujourd'hui, les Autopilots. L'écran dit Introducing Autopilots, long-running autonomous agents. Ce sont, dit-il, des claws de niveau entreprise : autonomes, durables, conformes, dans votre tenant, avec un nom, une personnalité, des connecteurs, un contexte, une mémoire. Scout est le premier. Il rejoint les chats d'équipe et traite des fils dans Outlook. Dès aujourd'hui pour Copilot Frontier. Les suivants doivent former une équipe numérique dans Copilot.

![« Introducing Autopilots. Long-running autonomous agents. »](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-103-40.jpg>)

> « We're moving from producing outputs to producing actions. »

### 11. L'avenir de la firme, et un modèle qui sert · [1:52:20](https://www.youtube.com/watch?v=FFMm454fxNA&t=6740s)

Ce qui distingue une entreprise, c'est le savoir tacite qui se compose dans ses opérations. La question devient : quel est l'avenir de la firme, le jour où les modèles apprennent de tout ce qu'ils voient. Satya veut une machine à grimper pour chaque organisation, contre ses objectifs et ses evals privées. L'avantage se compose. Celui d'un autre, non.

Mustafa Suleyman parle de 12 ordres de grandeur de calcul en 15 ans, et de trois de plus dans les prochaines années. Microsoft AI vise ce qu'il appelle une superintelligence humaniste : des capacités de pointe faites pour servir les gens et les organisations, pas pour les remplacer. Sept modèles, image, voix, transcription, code. MAI Image 2.5, déjà dans PowerPoint. MAI Transcribe 1.5, 43 langues, cinq fois plus rapide que les rivaux, dit-il. MAI Voice 2. Puis MAI-Thinking-1. L'écran le place à 97 % sur AIME, entouré de contrats, de dossiers médicaux, de relevés. À l'oral, Mustafa ajoute 53 % sur le benchmark de code le plus dur, au niveau d'Opus 4.6, et dit que le modèle a grimpé sans distillation, avec une lignée de données sous licence. MAI Code 1 Flash, cinq milliards de paramètres, 51 %, proche de Haiku en taille. Les poids seront réglables via OpenRouter, Fireworks et Baseten. Sur Maia 200, il annonce 1,4 fois plus de performance par watt. Chez McKinsey, le modèle réglé battrait GPT-5.5 avec 10 fois moins de coût. Le bénéfice des workflows reste au client.

Mayo Clinic entre pour la santé. Gianrico Farrugia rappelle la valeur : les besoins du patient d'abord. La plateforme, sur quatre continents, toucherait environ 100 millions de personnes. Les modèles savent déjà les manuels. Ce qui manque, c'est la pratique clinique. Chacun fait ce qu'il sait faire.

![MAI-Thinking-1, 97 % sur AIME, au milieu des documents de travail](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-112-20.jpg>)

> « State of the art AI capabilities that are explicitly designed to serve people and organizations and not replace them. »

### 12. 80 % ne suffit pas pour le beurre · [2:06:53](https://www.youtube.com/watch?v=FFMm454fxNA&t=7613s)

Tanaya montre Frontier Tuning : le modèle et le harness réglés sur vos données et vos workflows. MAI-Thinking-1 est en préversion privée dans le catalogue Foundry. On déploie tel quel, ou on lance un fine-tune. L'API basse laisse voir la stratégie, les hyperparamètres, et un environnement de renforcement que l'on définit.

Land O'Lakes sert d'exemple, pour le beurre du matin. L'écran est leur espace R+D : un rapport de dégustation, les tâches, le statut. En coulisse, un environnement de skills, de savoir et d'outils. Pour ces tâches, 80 % de justesse ne suffit pas. Les rubriques disent ce que « bon » veut dire. Les signaux de Teams, Outlook, Word, Excel et PowerPoint suggèrent des skills. Les outils simulent l'exécution, pour apprendre sans toucher l'état réel. Elle annonce une montée au-delà de 90 %, et un modèle environ 10 fois plus économe que la base. Le résumé montré ne sonne pas générique. Il sonne Land O'Lakes. Satya en tire le point d'opération : un modèle de raisonnement efficace, plus le travail privé des evals, des traces et des environnements, et l'on est à la frontière sur ce qu'on contrôle.

![Land O'Lakes R+D : le rapport de dégustation du beurre, les tâches, le statut](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-126-53.jpg>)

> « What you see here is a summary that doesn't feel generic, it feels undoubtedly Land-O-Lakes. »

### 13. Le recyclage, en boucle, avec un humain qui supervise · [2:12:16](https://www.youtube.com/watch?v=FFMm454fxNA&t=7936s)

Microsoft Discovery passe en disponibilité générale. Satya veut une méthode scientifique plus continue et plus programmable : modèles, calcul, graphes de connaissances, labo automatisé, simulation. David, de l'équipe Discovery et quantique, apporte une bouteille. Fondre le PET pour en faire un objet moindre, c'est du downcycling. L'hypothèse est une protéine qui dégraderait le plastique pour qu'on puisse le refaire.

L'app est dans VS Code. L'écran bleu pose trois tâches : un brief d'hypothèse sur la décomposition du PET, la recherche de variants de protéines, un plan de validation sur une plaque 96 puits avec le matériel déjà au labo. Des agents spécialisés tournent des heures ou des jours. Il n'y a pas d'agent tout fait pour générer les candidats : on en crée un. Le calcul passe par le HPC. À l'oral, le résultat est 80 protéines envoyées au labo. Ce chiffre n'est pas sur ce cadre. L'écran, lui, montre le brief et, plus tard, une structure avec les mutations proposées et acceptées. Discovery soumet le travail au labo automatisé. La plupart des étapes sont automatiques, avec une supervision humaine.

![Le brief Discovery : hypothèse sur le PET, variants de protéines, plan de labo 96 puits](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-132-16.jpg>)

> « Most of them completely automated with human supervision. »

### 14. Vingt secondes sur le slide. Deux récits à la fin. · [2:18:39](https://www.youtube.com/watch?v=FFMm454fxNA&t=8319s)

Le quantique continue. L'an dernier, Majorana 1 avait montré une physique qui n'était que théorique. Majorana 2 commence l'ingénierie. L'écran annonce la fiabilité, la vitesse et la taille : 20 secondes de durée de vie moyenne, des opérations à la microseconde, un centième de millimètre. À l'oral, Satya dit 20 secondes, ou jusqu'à une minute, soit environ mille fois Majorana 1, et la possibilité de loger un million de ces qubits dans une puce plus petite qu'une carte de crédit. Le million et la carte ne sont pas sur le slide. Avec Majorana 1, la physique. Avec Majorana 2, la montée en ingénierie.

Il refuse de finir sur la technique. Deux récits circulent. L'un concentre le pouvoir, réduit l'agence humaine, et laisse la société absorber les conséquences. L'autre utilise la vague pour ouvrir des possibilités aux développeurs, aux scientifiques, aux entreprises, dans chaque communauté. Le travail, dit-il, est de rendre le second vrai. C'est l'étoile du nord de l'écosystème de frontière.

![Majorana 2 : 20 secondes de durée de vie moyenne, opérations à la microseconde, un centième de millimètre](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-138-39.jpg>)

> « Our job is to make the second story true. »

## Questions ouvertes

- Le slide Foundry dit 11 000 modèles et plus. La légende entend un autre ordre de grandeur. Quel chiffre l'équipe considère-t-elle comme le catalogue, le jour où un agent choisit dedans ?
- MXC empêche l'effacement quand la politique est posée par l'IT. Que se passe-t-il le jour où l'agent participe à écrire la politique qui le contient ?
- Majorana 2 affiche 20 secondes. Satya dit jusqu'à une minute, et un million de qubits sur une puce plus petite qu'une carte. Qu'est-ce qui est mesuré, et qu'est-ce qui est la cible d'ingénierie ?

# English

**The frontier ecosystem**

**Microsoft Build 2026 | Satya Nadella Opening Keynote**

Satya Nadella, Chairman and CEO · Jensen Huang · Mustafa · Microsoft · Build 2026

[YouTube](https://www.youtube.com/watch?v=FFMm454fxNA) · 2:22:55 · 2 June 2026 · [Transcript](<Microsoft Build 2026  Satya Nadella Opening Keynote.md>)

---

## Take part. Do not collect the pieces. · [2:10](https://www.youtube.com/watch?v=FFMm454fxNA&t=130s)

San Francisco, Build. The conference is for seeing the technical shift and the stack that comes with it. Satya sets the one thing to keep: how to participate fully in the frontier intelligence ecosystem. The value is what you build, compound, and create on top of the platform.

The screen unrolls the stack. Security and observability on top. Developer tools. The agent runtime. A green band, Models · Context · Tools. Infrastructure underneath, partly hidden by the speaker. He starts at the edge, because the installed base of NPUs, GPUs, and CPUs is already there. Outlook summarizes locally. PowerPoint, Teams super resolution, Adobe too, through Windows ML.

> « It is about the value that you can build, you can compound, you can create on top of the platform. »

![The Build stack: security, tools, runtime, the green Models · Context · Tools band, infrastructure underneath](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-02-10.jpg>)

## In brief

- The day asks you to take part in the ecosystem, and to compound value on top of the stack.
- At the edge, Windows AI reaches the whole installed base. The Surface RTX Spark Dev Box is announced as the dream machine: 1 petaflop, 128 GB of unified memory, millions of tokens locally.
- The cloud is judged in tokens per dollar per watt, after the communities give permission. The Foundry screen reads 11,000 models and more. The auto-caption says something else, and it does not match.
- Agent containment moves into Windows. OpenClaw is told to wipe the desktop: 94 JPEGs are still there. The GitHub Copilot app starts sessions in parallel, then carries them through to merge.
- What follows is a hill-climbing machine for each company. MAI-Thinking-1 shows 97% on AIME. Majorana 2 shows a 20-second mean lifetime. Satya closes on two stories, and says the job is to make the second one true.

## Key points

### 1. Unmetered intelligence, on the machine · [4:13](https://www.youtube.com/watch?v=FFMm454fxNA&t=253s)

The slide announces Windows AI APIs expanding to more PCs: CPU, GPU, NPU, on-device AI, super resolution, speech recognition. Two local models arrive, Ion instruct and Ion plan. The agentic loop runs with tools, without a round trip to the cloud. Qualcomm covers the high end and PCs under 500 dollars. NVIDIA's next SoC brings CPU, GPU, and AI together, with unified memory.

Then he pushes the architecture. The Surface RTX Spark Dev Box is the dream machine: 1 petaflop of AI compute, 20 cores, 128 GB of unified memory. There is a waitlist, and Satya says he is on it. Windows comes to the DGX station, a desktop data center that can run a trillion-parameter model. Kayla shows the calm Windows, the vertical taskbar, the intelligent terminal, 3.4 million tokens on the device, 90 GB of RAM taken by the GPU. Jensen, from Taipei, picks up the thread: the PC moves from a tool to an assistant that codes while you are away. A model of a couple of hundred billion parameters, in the NVFP4 format, fits in the 128 GB.

!["Expanding Windows AI APIs to more PCs", CPU, GPU, NPU](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-04-13.jpg>)

> « The PC evolved from a personal computer to personal AI. »

### 2. Permission first, then the watts · [19:10](https://www.youtube.com/watch?v=FFMm454fxNA&t=1150s)

The equation stays tokens per dollar per watt: electrons on one side, tokens on the other. Before the systems, Satya sets the permission of the communities. The slide is five boxes. Pay so the data centers do not raise the price of electricity. Minimize water, and replenish more than is used. Create jobs. Add to the tax base: hospitals, schools, parks, libraries. Train locally, and fund the nonprofits.

Azure spans more than 500 data centers. More capacity was added in 18 months than in the first decade. Three workloads dominate: training, inference, and the agent runtime. Fairwater, across Georgia and Wisconsin, is designed for AI, with NVIDIA. The closed cooling loop aims at zero water consumption: a year's use, he says, equals one restaurant. Maia 200, in Arizona, would deliver 30% more tokens per dollar than the leading GPU, and will power Microsoft 365 Copilot. For agents, the CPU becomes critical again, toward a one-to-one ratio. Cobalt 200 is in preview. On GitHub Copilot traces: 33% lower latency, 14% faster, 23% more throughput.

Jensen describes what comes next. Hopper for pretraining, Grace Blackwell for post-training and inference, Vera Rubin for agents. Microsoft would have the largest Grace Blackwell fleet. Token cost would have fallen by an order of magnitude, about 30 times, against Hopper. Vera, the CPU, is designed for the latency agents want, where earlier CPUs were designed for humans. GitHub commits would have tripled in a few months. Agents are impatient: Fabric, SQL, Spark, graphs, all of it has to be accelerated.

![The community-first plan: electricity, water, jobs, taxes, training](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-19-10.jpg>)

> « In the past CPUs were designed for humans. Agents want low latency. »

### 3. A constellation of devices · [43:47](https://www.youtube.com/watch?v=FFMm454fxNA&t=2627s)

The laptop, the desktop, and the cloud receive a new function inside old forms. The next question is to build forms for that function. Project Solara is that platform. The film says it: it lights the path. Steven picks up Build 2023. The agent leaves the frame of the application. The next computer is the set of devices, working together as one system.

Two families. A desk device, on MediaTek silicon, that recognizes you with Hello for Business and opens the agent grounded in Work IQ. A badge, on Qualcomm silicon, light, unlocked with a finger. The screen shows Researcher, GitHub Copilot, Analyst, Sales. The demo is simple: film, clean up, send. He pictures the nurse, the chart, the vitals, hands free. The same software base changes agent, shape, and sensors. AccuWeather, Best Buy, and Target are exploring. Cristiano Amon, at Qualcomm, names the shift: the agent becomes the center, and the devices look for an open horizontal platform.

![The Solara badge, on Qualcomm silicon: Researcher, GitHub Copilot, Analyst, Sales](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-43-47.jpg>)

> « It doesn't decide for you. It lights the path. »

### 4. The catalog says 11,000. The caption does not. · [51:52](https://www.youtube.com/watch?v=FFMm454fxNA&t=3112s)

Each task picks its model. The Foundry Models screen reads 11,000 models and more, with the row of logos, from OpenAI to Mistral and beyond. Out loud, the auto-caption hears "121 sthou." That is not the number on the slide. The week before, OpenAI's realtime voice models and Claude Opus 4.8 arrived in Foundry. The MAI models too. A partnership with Fireworks AI later brings their open models, with the inference stack.

The data, for its part, was built for applications facing a person. Agents restore, retrieve, reason, act, and learn, in a loop. He announces a managed SQL, built for high availability, up to 128 terabytes per cluster. In internal testing, 3 times the throughput of PostgreSQL. The name comes out distorted in the caption. The warehouse changes too: Fabric's GPU acceleration would be a 7 times gain. Context, structured well, is for him the real token lever.

![Foundry Models, "11,000+ models," and the row of logos](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-51-52.jpg>)

> « If you structure the context right and feed the models you are by definition going to be so much more token efficient. »

### 5. Web IQ, then three questions and one answer · [56:28](https://www.youtube.com/watch?v=FFMm454fxNA&t=3388s)

Web IQ is the web grounding layer, rearchitected for LLM and agentic workflows. Model agnostic, MCP native, plugged into any runtime. The screen, above Satya, lines up three promises: Best answer quality, Lowest latency, Most token efficient. Out loud, he says quality, speed, and cost, best in class, on infrastructure that already serves more than a billion people. A frame earlier in the sequence added: available today for select Azure customers.

Elijah takes it into an electrical control center, for Brightline. A long-running agent produces an incident brief. Three questions, three layers. The price of electricity in San Francisco goes through Web IQ. The substations at risk go through Fabric IQ: an ontology of the grid, coupled to minute-by-minute telemetry, not a scattered table. The response procedure lives in SharePoint, read by Work IQ, the same source the team maintains. When the procedure changes, the answer changes. The assets stay with the organization, whichever model is reasoning. The brief arrives in Teams. With Foundry routines, the same gesture can run on its own.

![Web IQ: best answer quality, lowest latency, most token efficient](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-56-28.jpg>)

> « The assets you create stay with you, no matter what model or agent is reasoning over them. »

### 6. Containment lives in the system · [1:05:00](https://www.youtube.com/watch?v=FFMm454fxNA&t=3900s)

Agents reason continuously, generate code, and act across files, devices, and the network. Microsoft Execution Containers, MXC, is the policy layer that has Windows enforce the isolation. Out loud, three levels: the process, the session, and Windows 365 for maximum isolation. The screen shows six, from density toward breadth: Micro-VM, Process, Session, Container, VM, Cloud. Containment holds whoever built the agent. That is why it lives in the system, not in each harness.

![Microsoft Execution Containers: from micro-VM to cloud, density on one side, isolation on the other](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-65-00.jpg>)

> « You need to bake this into the operating system, so that the containment is enforced by policy. »

### 7. 94 JPEGs are still there · [1:10:26](https://www.youtube.com/watch?v=FFMm454fxNA&t=4226s)

OpenClaw comes to Windows, with a companion app and MXC. Scott and Samantha turn off OpenClaw's own guardrails and ask it to delete the desktop. The screen shows the instruction, then the reply: `del` echoes each path with no error, and 94 JPEGs are still sitting on the Desktop. The writes are no-ops. The folder was read-only. Peter Steinberger, the creator, says that six months earlier it would have worked. The line he kept hearing: I love my claw, can I use it at work. Read-only folders, hidden folders, the harness becomes a plugin. Copilot, Codex, the rules come along. The foundation is a nonprofit. Any model, any operating system.

![OpenClaw tries to wipe the desktop. 94 JPEGs are still there, and the writes are no-ops](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-70-26.jpg>)

> « Peter, I love my claw. Can I use this at work? »

### 8. An app for finishing the work · [1:18:40](https://www.youtube.com/watch?v=FFMm454fxNA&t=4720s)

GitHub becomes the control plane for agents. CLIs have exploded, and a hundred open sessions do not fit in one head. The GitHub Copilot app wants the speed of a CLI, the capability of an IDE, and a session count with no ceiling. The announcement slide is partly behind Satya. The middle and the right are clear: parallel sessions in isolated worktrees and branches, and pull requests driven from review through to merge, in one app. The left column, "sessions" and "GitHub work," stays hidden.

Cassidy Williams opens the app. Mona can be dragged around, there is a game, then the real blockers. One session per issue, worktrees so they do not step on each other, an agent merge that babysits the PR through the checks. A rubber duck: the session is on GPT-5.5, and the requested review goes to Claude Opus 4.8. The canvas is an interface the agent builds for you. Code, Satya says, has become easy. The backend has not. Rayfin is the SDK that connects the agent to the backend, and deploys the app and the data into the Fabric tenant, including from Replit. Cassidy types `Rayfin up`. Her closing line: a session manager makes it easy to create work. This app helps you finish it.

![The GitHub Copilot app announcement: parallel sessions, worktrees, pull requests through to merge](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-78-40.jpg>)

> « Session managers just make it easy to create work, but this helps you to finish it. »

### 9. Building the agent is no longer the hard part · [1:27:02](https://www.youtube.com/watch?v=FFMm454fxNA&t=5222s)

Agent 365 is the control plane: identity, access, including when the agent acts for you. Defender extends to real-time defense. Purview, to protection and compliance. Agents can be hosted on AWS, GCP, anywhere other than Azure, and built with any framework. The SDK goes generally available, including for local agents and the claws. Amanda says it up front: everyone is building agents, and the hard part is integrating them and governing them at scale.

She adds the tools once, through one MCP endpoint. One rule blocks personal data for every agent. Foundry spins up a microVM and a file system for the session. The evaluation rubric is generated from production traces: outcome correctness, prescribed source usage, and other dimensions she did not write. The optimizer touches four things, the model, the instructions, the tool descriptions, and scale, then deploys the best candidate. Every run feeds the next eval. The autopilot has its own identity and its own license. An admin approves, monitors, and can block it.

Sarah follows with MDASH, the security harness announced the month before: about a hundred agents, frontier models and in-house models, to find exploitable bugs better than any single model. The flaw on screen spans three places in the code. No single file looks wrong. A developer comment says everything is fine. One team spots the gap, another argues it, a third triggers the crash. The suggested fix stays in the human loop. The output can be pushed to GitHub Advanced Security.

> « Everyone is building agents, but that's not the hard part anymore. The hard part is integrating them into your business and governing them at scale. »

### 10. Enterprise-grade claws, inside Copilot · [1:43:40](https://www.youtube.com/watch?v=FFMm454fxNA&t=6220s)

Alex Pall and Drew Taggart, of the Chainsmokers, come through B2B investing. Drew names the shift he sees: the move is from producing outputs to producing actions, and the architecture of enterprise software gets rewritten. Their advice to founders is the artists' advice. Find the sound that is actually yours, and be able to keep it going for a long time.

Satya picks up the opportunity for every company. Plugins, agents, and apps have to be discoverable in Windows, Microsoft 365, Teams, GitHub, and Copilot Studio. Teams becomes the multiplayer place, humans and agents. Copilot started with chat, then Cowork. This summer, code joins the same super app: chat, cowork, code. Today, Autopilots. The screen says Introducing Autopilots, long-running autonomous agents. These, he says, are enterprise-grade claws: autonomous, long-running, compliant, in your tenant, with a name, a personality, connectors, context, and memory. Scout is the first. It joins team chats and handles threads in Outlook. Starting today for Copilot Frontier. The ones that follow are meant to become a digital team inside Copilot.

!["Introducing Autopilots. Long-running autonomous agents."](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-103-40.jpg>)

> « We're moving from producing outputs to producing actions. »

### 11. The future of the firm, and a model that serves · [1:52:20](https://www.youtube.com/watch?v=FFMm454fxNA&t=6740s)

What sets a company apart is the tacit knowledge that compounds through its operations. The question becomes: what is the future of the firm, on the day models can learn from anything they see. Satya wants a hill-climbing machine for every organization, against its own objectives and its private evals. The advantage compounds. Someone else's does not.

Mustafa Suleyman talks about 12 orders of magnitude of compute in 15 years, and three more in the next few years. Microsoft AI is building toward what he calls humanist superintelligence: frontier capabilities designed to serve people and organizations, not to replace them. Seven models, across image, voice, transcription, and code. MAI Image 2.5, already in PowerPoint. MAI Transcribe 1.5, 43 languages, five times faster than rivals, he says. MAI Voice 2. Then MAI-Thinking-1. The screen puts it at 97% on AIME, surrounded by contracts, medical reports, and statements. Out loud, Mustafa adds 53% on the hardest coding benchmark, alongside Opus 4.6, and says the model climbed with zero distillation, on a commercially licensed data lineage. MAI Code 1 Flash, five billion parameters, 51%, close to Haiku in size. The weights will be tunable through OpenRouter, Fireworks, and Baseten. On Maia 200, he announces 1.4 times the performance per watt. At McKinsey, the tuned model would beat GPT-5.5 at 10 times lower cost. The benefit of the workflows stays with the customer.

Mayo Clinic comes in for health. Gianrico Farrugia restates the value: the needs of the patient come first. The platform, on four continents, would reach about 100 million people. The models already know the textbooks. What they lack is clinical practice. Each side does what it does best.

![MAI-Thinking-1, 97% on AIME, among working documents](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-112-20.jpg>)

> « State of the art AI capabilities that are explicitly designed to serve people and organizations and not replace them. »

### 12. 80% is not enough for the butter · [2:06:53](https://www.youtube.com/watch?v=FFMm454fxNA&t=7613s)

Tanaya shows Frontier Tuning: the model and the harness tuned on your data and your workflows. MAI-Thinking-1 is in private preview in the Foundry catalog. You deploy it as is, or you start a fine-tune. The low-level API shows the strategy, the hyperparameters, and a reinforcement environment you define.

Land O'Lakes is the example, for the morning butter. The screen is their R+D space: a tasting report, the tasks, the status. Behind it, an environment of skills, knowledge, and tools. For these tasks, 80% accuracy is not good enough. Rubrics say what good looks like. Signals from Teams, Outlook, Word, Excel, and PowerPoint suggest skills. The tools simulate execution, so the model can learn without touching the live state of the business. She announces a climb past 90%, and a model about 10 times more efficient than the baseline. The summary on screen does not sound generic. It sounds like Land O'Lakes. Satya draws the operating point from it: an efficient reasoning model, plus the private work of evals, traces, and environments, and you are at the frontier on what you control.

![Land O'Lakes R+D: the butter tasting report, the tasks, the status](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-126-53.jpg>)

> « What you see here is a summary that doesn't feel generic, it feels undoubtedly Land-O-Lakes. »

### 13. Recycling, in a loop, with a human supervising · [2:12:16](https://www.youtube.com/watch?v=FFMm454fxNA&t=7936s)

Microsoft Discovery becomes generally available. Satya wants a scientific method that is more continuous and more programmable: models, compute, knowledge graphs, an automated lab, simulation. David, from the Discovery and quantum team, brings a bottle. Melting PET into a lesser object is downcycling. The hypothesis is a protein that would break the plastic down so it can be made again.

The app is inside VS Code. The blue screen sets three tasks: a hypothesis brief on PET decomposition, a search for protein variants, a validation plan on a 96-well plate using the equipment already in the lab. Specialized agents run for hours or days. There is no ready-made agent for generating the candidates: you create one. The compute goes through HPC. Out loud, the result is 80 proteins sent to the lab. That number is not on this frame. The screen shows the brief and, later, a structure with the proposed and accepted mutations. Discovery submits the job to the automated lab. Most of the steps are automatic, with a human supervising.

![The Discovery brief: a PET hypothesis, protein variants, a 96-well lab plan](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-132-16.jpg>)

> « Most of them completely automated with human supervision. »

### 14. Twenty seconds on the slide. Two stories at the end. · [2:18:39](https://www.youtube.com/watch?v=FFMm454fxNA&t=8319s)

Quantum continues. Last year, Majorana 1 had shown physics that had only been theoretical. Majorana 2 starts the engineering. The screen announces reliability, speed, and size: a 20-second mean lifetime, microsecond operations, a hundredth of a millimeter. Out loud, Satya says 20 seconds, or up to a minute, about a thousand times Majorana 1, and the possibility of fitting a million of these qubits on a chip smaller than a credit card. The million and the card are not on the slide. With Majorana 1, the physics. With Majorana 2, the engineering scale.

He refuses to end on the technology. Two stories are in circulation. One concentrates power, reduces human agency, and leaves society to absorb the consequences. The other uses the wave to open opportunity for developers, scientists, and enterprises, in every community. The job, he says, is to make the second story true. That is the north star of the frontier ecosystem.

![Majorana 2: a 20-second mean lifetime, microsecond operations, a hundredth of a millimeter](<Microsoft Build 2026  Satya Nadella Opening Keynote.frames/frame-138-39.jpg>)

> « Our job is to make the second story true. »

## Open questions

- The Foundry slide says 11,000 models and more. The caption hears another order of magnitude. Which number does the team treat as the catalog, on the day an agent chooses inside it?
- MXC stops the deletion when IT has set the policy. What happens on the day the agent helps write the policy that contains it?
- Majorana 2 shows 20 seconds. Satya says up to a minute, and a million qubits on a chip smaller than a card. What has been measured, and what is the engineering target?
