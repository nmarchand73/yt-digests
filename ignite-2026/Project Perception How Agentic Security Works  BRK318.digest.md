# Français

**Project Perception**

**How agentic security works**

Corina Feuerstein et Naama Ben Dov · Microsoft · Ignite 2026

[YouTube](https://www.youtube.com/watch?v=SAg2w_LxGEQ) · 46:39 · 20 novembre 2026 · [Transcript](<Project Perception How Agentic Security Works  BRK318.md>)

---

## 1 h 23, personne n'est réveillé · [1:00](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=60s)

Corina Feuerstein ouvre sur une nuit. Caldova est une société de services financiers fictive. On est mardi, 1 h 23. Defender a détecté un malware sur FIN-SQL-03, un actif critique. Quelques alertes, un incident au statut New. Le SOC n'est pas au courant : il dort. L'incident rejoint la file. Le système de l'attaquant, lui, tourne.

L'attaque n'a pas commencé à 1 h 23. Elle a commencé bien avant. Perception, dit-elle, naît ce jour-là : le produit passe en disponibilité générale.

> « so we can fight agents on the attacker side with agents on the defense side. »

À côté d'elle, Naama Ben Dov. Ensemble, elles mènent le développement. Le talk dit ce qu'est Perception, comment les agents travaillent, et comment une défense agentique répond à des attaquants qui ont déjà les leurs.

## En bref

- À Caldova, l'alerte est là à 1 h 23, le SOC dort, et les données financières partent vers 2 h. Le défi est de transformer l'information en action assez vite.
- Perception, en disponibilité générale ce jour-là, aligne des agents bleu, rouge et vert sur un contexte partagé : les signaux des produits de sécurité, une couche de contexte, puis les agents.
- Chaque incident neuf peut lancer le triage et l'investigation. Les détections sur mesure attendent une approbation. Les premières sources hors Microsoft, via Sentinel, sont AWS, Okta et Salesforce.
- Le pen test d'application web, en préversion publique, ne teste que les apps dont on prouve la propriété. Quarante-huit findings MDASH deviennent trois failles reproduites. Les PR partent en revue, elles ne sont pas mergées seules.
- Une question, « sommes-nous protégés d'Onyx Sleet ? », enchaîne threat intel, recon, détection et posture. Chez Nationwide, l'analyse de threat intel passe de quatre semaines à quatre heures. Les actions sensibles restent derrière une approbation, une identité d'agent, et le moindre privilège.

## Points clés

### 1. Le compte à rebours que personne n'a vu · [2:05](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=125s)

Le slide rembobine. À T−30 jours, un rapport sur Onyx Sleet est publié. L'intelligence est là, l'équipe de Caldova n'a pas le temps de la lire. À T−3 jours, les scans montrent des vulnérabilités potentielles. L'équipe est saturée : rien n'est validé comme exploitable, rien n'est priorisé. À 1 h 23, le malware est sur FIN-SQL-03. Le SOC ne regarde l'incident qu'à 9 h 04, sept heures plus tard. Vers 2 h, les données financières sont parties.

Defender avait détecté la menace. Les signaux et l'intelligence étaient déjà dans la maison. Corina pose alors les trois jobs de Perception : passer de l'incident à la réponse, trouver et corriger les faiblesses avant l'attaquant, et faire travailler des agents spécialisés sur une mission commune.

![Compte à rebours : threat intel, exposition, SOC, puis l'attaquant à 2 h](<Project Perception How Agentic Security Works  BRK318.frames/frame-02-05.jpg>)

> « The challenge wasn't lack of information. It was turning that information into action fast enough. »

### 2. Trois couches, puis bleu, rouge et vert · [5:50](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=350s)

La pile tient en trois étages. En bas, les signaux, capteurs et actionneurs des produits de sécurité : c'est ce qui donne aux agents la visibilité et le moyen d'agir. Au milieu, une couche de contexte relie les données de sécurité et l'intelligence. En haut, les agents, le harness et les modèles portent le raisonnement, l'investigation et l'action coordonnée. L'humain reste au-dessus, sur un bandeau : stay in control.

Le flux qu'elles montrent part d'une question. Un analyste partage un article de threat intel et demande : sommes-nous protégés ? Perception comprend la demande, construit un plan, et répartit le travail. L'équipe bleue analyse l'intelligence, investigue, écrit des détections. L'équipe rouge cartographie les chemins d'attaque, simule, expose les vulnérabilités. L'équipe verte priorise les risques, prépare les correctifs, et ferme les écarts avec les équipes qui gardent la main. Une question devient une action à travers toute la pile.

![Boucle Perception : bleu, rouge et vert autour de « Are we protected? »](<Project Perception How Agentic Security Works  BRK318.frames/frame-05-50.jpg>)

> « So together, these agents turn a single question into coordinated action across the security stack. »

### 3. Chaque incident neuf part tout seul · [9:12](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=552s)

Le quotidien d'un SOC : une alerte, un incident, et les questions qui prennent du temps quand les preuves sont éparpillées. Est-ce une vraie menace, que s'est-il passé, jusqu'où est-ce allé, que fait-on ? Les agents bleus prennent le triage et l'investigation pour que l'analyste parte de réponses, plus tard.

Naama ouvre le tenant fictif de Caldova. La file est assignée à David Weston. Il est CVP, il porte Perception jusqu'à la disponibilité générale, et dans la démo il est l'analyste qui hériterait de cette liste. Elle estime le travail en heures. Elle active le playbook Investigate attack sur tous les incidents neufs : l'agent de triage confirme la menace, l'agent d'investigation attaque prend le relais, et le flux prévoit d'écrire une détection si un trou de couverture apparaît. Le toggle « All new incidents » est celui qu'elles recommandent.

Perception ne s'arrête pas aux données Defender. Le périmètre s'étend aux sources déjà dans le SOC et dans Sentinel. Les premières : AWS, Okta et Salesforce. D'autres suivront.

![Playbook Investigate attack, activé pour tous les incidents neufs](<Project Perception How Agentic Security Works  BRK318.frames/frame-09-12.jpg>)

> « this is going to take him hours. »

### 4. La détection s'écrit dans le même flux, et elle attend · [14:02](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=842s)

Naama ouvre un incident déjà en cours : une activité Okta compromise, avec des comptes AWS et Okta. L'agent d'investigation ne s'arrête pas au périmètre de l'attaque. Il marque les trous de détection, puis passe la main à l'agent qui écrit les détections. Le contexte de l'un devient l'entrée de l'autre. Sans ça, l'écart part dans la file d'un detection engineer, et peut y rester des jours.

Le rapport propose des règles faites pour cet environnement : activité API AWS destructrice, expansion de permissions IAM, connexion Okta suivie d'une fédération AWS. L'agent ne publie pas. Une détection au mauvais rapport signal sur bruit remplirait la file. Naama relit, puis soumet. Le radar d'après montre la couverture avant et après : trois règles activées dans Defender.

Corina revient à 1 h 23. Le triage et l'investigation peuvent démarrer avant l'arrivée de l'analyste. Le travail qui prenait des heures avance en minutes. L'analyste tranche. Il ne reprend pas le dossier à zéro, et la détection du lendemain est déjà écrite.

![Radar de couverture : trois détections custom activées](<Project Perception How Agentic Security Works  BRK318.frames/frame-14-02.jpg>)

> « Assuming I'm actually satisfied with this report, the detection authoring agent will not automatically push this into my environment. »

### 5. Quarante-huit findings, trois failles reproduites · [20:22](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=1222s)

Réagir ne suffit pas. Corina veut prendre un temps d'avance : prioriser et corriger des faiblesses déjà validées. Les agents rouge et vert cherchent ce qui est exploitable, classent, et accélèrent le correctif. La démo est le pen test d'application web, en préversion publique.

Naama lance le playbook Protect web app sur une application qu'elle possède. Le point qu'elle tient à dire : l'agent ne pen-teste pas n'importe quelle URL. Une validation DNS vérifie que le domaine vous appartient. MDASH a déjà scanné le dépôt du portail. Le pen test lit ces findings, puis vérifie lesquels sont vraiment exploitables. Le code n'est presque jamais propre, et la liste peut être longue. Le plan d'attaque demande une approbation avant de tourner. Le test se fait de l'extérieur, sur le périmètre autorisé, et ramène une preuve.

Le rapport à l'écran : 48 findings MDASH, trois vulnérabilités reproduites. Une injection SQL sur une recherche de facture, un XSS stocké sur un profil, un contrôle d'appartenance manquant. Naama nomme l'injection SQL et le cross-site scripting. Le reste de la liste n'a pas été reproduit.

Elle approuve ensuite l'envoi des correctifs. L'agent de réduction du risque prépare les pull requests avec GitHub. Il ne les soumet pas. Un agent de code rédige les correctifs, et le développeur qui possède l'application les voit avec le contexte : pourquoi c'est critique, ce qui a été reproduit, ce qui ne l'a pas été. L'approbation dans Perception ne remplace pas la revue de code. Sécurité et engineering ferment l'écart ensemble.

![Rapport : 48 findings MDASH réduits à 3 failles, et la demande d'ouvrir la PR](<Project Perception How Agentic Security Works  BRK318.frames/frame-20-22.jpg>)

> « You should only be pen testing your own applications. »

### 6. Le slide dit hundreds, la démo avait compté 48 · [23:40](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=1420s)

Retour à Caldova, trois jours avant l'attaque. Les vulnérabilités potentielles étaient déjà visibles. L'équipe, débordée, n'a pas su lesquelles corriger, et n'en a corrigé aucune. Corina relie ça aux outils qui lisent le code, MDASH compris, et à l'accélération de l'écriture par l'IA : on découvre beaucoup plus de vulnérabilités, donc il y a beaucoup plus à corriger.

Dans la démo, 48 findings sont devenus trois failles prouvées en production. À l'oral, elle dit « dozens ». Le slide de rappel écrit « hundreds → three » : des vulnérabilités potentielles, trois risques validés et priorisés. L'exploitabilité a été vérifiée, les risques classés, le correctif guidé. Tout corriger prend du temps. Perception sert à tenir la liste courte, et à poser des mitigations le temps que les correctifs de code arrivent. Le curseur du compte à rebours est revenu sur T−3 jours, la case Exposure.

![Hundreds barré, three : des vulnérabilités potentielles aux risques validés](<Project Perception How Agentic Security Works  BRK318.frames/frame-23-40.jpg>)

> « So not just vulnerabilities that might exist, but weaknesses that were proven exploitable by the pen test agent in the production environment. »

### 7. Un playbook est un job, et le modèle change avec le job · [25:05](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=1505s)

Les deux démos reposaient sur le même mécanisme. Un playbook est un job multi-agents, une équipe d'experts réunie sur une tâche. Ça part d'un objectif de sécurité, lancé par un analyste ou par un événement. Perception choisit les agents, rouge, bleu, vert, ou un mélange, et suit le flux jusqu'au bout.

Le diagramme le découpe en quatre temps : poser l'objectif, faire travailler les agents, partager le contexte, proposer l'action. L'analyste reste au-dessus : il lance, il oriente, il relit, il approuve. Les entrées sont les données Microsoft (Defender, Sentinel, Entra), les signaux tiers (AWS, Okta, Salesforce), la threat intel, et le contexte de l'utilisateur. La sortie : des findings validés, des actions priorisées, une réponse coordonnée.

Le point qu'elle isole : les agents se passent le contexte. La sortie de l'un est l'entrée de l'autre. L'analyste n'a pas à porter les findings d'une console à l'autre. Tout reste appuyé sur les données de sécurité, et les décisions critiques reviennent à l'humain.

Le deuxième étage, sous le flux, ce sont les modèles. Investiguer une attaque, tester une vulnérabilité et prioriser un correctif ne demandent pas le même raisonnement. Elles évaluent les modèles candidats sur la qualité, le coût et la latence, pour le job de chaque agent, et elles recommencent quand un nouveau modèle sort. Dans un même playbook, la recon, la threat intel et l'écriture de détections peuvent tourner chacune sur un modèle différent.

![Playbook en quatre temps, l'analyste au-dessus, les modèles en dessous](<Project Perception How Agentic Security Works  BRK318.frames/frame-25-05.jpg>)

> « The agents can share context The output or findings of one of the agents can go in as input to the other and inform it. »

### 8. Une question, quatre agents, des jours qui deviennent des heures · [37:35](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2255s)

On revient à T−30 jours. L'article de threat intel est tombé, personne n'a agi. Corina pose l'alternative : et si l'article devenait le point de départ d'un plan de défense, analyse, détection et réduction du risque dans le même flux ?

Naama part de la question du CISO. Elle peut choisir le playbook, ou décrire l'intention et laisser Perception choisir. Ici, c'est Protect against a threat, et l'article Onyx Sleet déjà dans Microsoft Threat Intelligence. Elles annoncent, en préversion publique, le support d'articles de threat intel externes, au-delà de ce que Defender contient déjà. Sans les agents, elle estime le travail en heures ou en jours : extraire ce que l'article dit, le traduire dans le réseau, trouver les trous.

Les agents sont les mêmes que dans les démos précédentes. Le travail change avec le contexte qu'on leur donne. L'agent de threat intel extrait les artefacts et les passe aux autres. L'agent qui écrit les détections peut fermer un trou après un incident, ou à partir de l'article : le réactif et le proactif. La recon demande l'autorisation avant de scanner un actif de production. Naama approuve. L'agent signale une application web et la passe au pen test, qui teste les techniques de cet acteur, pas l'application en général. Les findings MDASH sont dans le même contexte. Les détections proposées sont taillées pour l'environnement et pour cette menace, avant même les correctifs, qui sont le geste le plus lent. Côté posture, la liste de recommandations est souvent de plusieurs centaines. Les agents en tirent une liste courte, soumise à relecture. Un correctif de code peut repartir vers GitHub. Le rapport final dit ce qui a été atteint, les écarts, la couverture de détection, le durcissement. C'est le document qu'elle ramène au CISO.

Le slide de sortie barre « days » et laisse « hours ». Quatre cases : threat intel, recon, détection, posture. Le curseur est de nouveau sur T−30 jours.

![Days barré, hours : threat intel, recon, détection, posture](<Project Perception How Agentic Security Works  BRK318.frames/frame-37-35.jpg>)

> « and we are now providing answers and improving our security within hours. »

### 9. Six agents en disponibilité générale · [38:40](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2320s)

Corina récapitule ce qui est généralement disponible ce jour-là. Six agents, répartis bleu, rouge et vert. Des playbooks préécrits pour les jobs que les équipes font déjà.

Le slide en liste huit. Protéger contre une menace, identifier les chemins d'attaque, évaluer les risques d'identité, trier une alerte, investiguer une attaque, extraire la threat intel, détecter les menaces émergentes, planifier la remédiation de posture. Les agents : recon (rouge), triage, investigation d'attaque, threat intelligence, écriture de détections (bleu), priorisation de posture (vert). Le bandeau dit Generally available. Des équipes peuvent s'en servir tout de suite.

![Huit playbooks et six agents, badge Generally available](<Project Perception How Agentic Security Works  BRK318.frames/frame-38-40.jpg>)

### 10. La préversion web, et les agents qui viendront défendre les agents · [39:35](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2375s)

La suite est sur un autre slide, coupé en deux. En préversion publique : penser comme l'attaquant, avec le pen test web et le playbook Protect web app, et sécuriser le socle, avec la réduction du risque d'exposition. Les agents nommés sont le Web App Pen Test Agent et le Risk Reduction Agent. En « coming soon », une troisième colonne : sécuriser l'agent d'entreprise, plusieurs playbooks, et un AI Risk Remediation Agent.

Corina renvoie aux sessions sur le risque interne de l'IA. La direction qu'elle donne : quitter la seule réponse aux menaces, et tenir une protection continue, y compris pour les environnements dopés à l'IA.

Elle demande ensuite d'imaginer le même flux « sommes-nous protégés ? » tel qu'il existe dans la plupart des organisations. Une fois tous les six mois, ou une fois par an. Des experts, une équipe de pen test, puis les enseignements qui voyagent vers les équipes qui corrigent et qui écrivent les détections. Beaucoup de monde, un processus lourd, coûteux. Le même enchaînement peut tourner avec des agents qui collaborent.

![Préversion : pen test web et réduction du risque. Coming soon : les agents d'entreprise](<Project Perception How Agentic Security Works  BRK318.frames/frame-39-35.jpg>)

### 11. L'autonomie s'arrête à Approve · [42:12](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2532s)

Quand ces agents tournent ensemble, la question devient : qui garde la main ? L'autonomie ne veut pas dire lâcher la supervision. Les agents avancent seuls, et elles veulent les rendre plus autonomes. Aux actions critiques, c'est l'équipe qui décide : revue manuelle, ou laisser passer.

Le slide montre la file. Un pen test web sur contoso-shop.net attend. Approve et Deny sont côte à côte. À côté : une protection contre une menace et une investigation déjà en cours, un triage aussi. Trois lignes à gauche. Les actions critiques demandent une approbation. Chaque action est journalisée et auditable. Les agents tournent sous leur propre identité, pas sous l'identité d'un humain, avec le moindre privilège du job et rien d'autre. La vitesse est celle des agents. La visibilité, les permissions et le contrôle restent ceux de l'équipe.

![Autonomy with control : le pen test web attend Approve ou Deny](<Project Perception How Agentic Security Works  BRK318.frames/frame-42-12.jpg>)

> « With perception, autonomy doesn't mean giving up oversight. »

### 12. Nationwide : quatre semaines d'analyse, quatre heures · [44:02](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2642s)

Ce que l'équipe y gagne tient sur quatre cartes. Plus vite : moins de temps à recoller les preuves, des réponses plus tôt. Plus large : les incidents qui restaient dans la file sont triés et investigués. Plus tôt : les faiblesses exploitables sont trouvées et priorisées avant qu'un attaquant s'en serve. Et le contrôle, déjà dit.

Ce n'est pas qu'une démo. Un programme de préversion tourne depuis quelques mois. Nationwide a travaillé avec elles sur ces scénarios. L'analyse de threat intel qui leur prenait quatre semaines se fait en quatre heures, de leur propre compte. Le temps récupéré va à l'action. Les agents portent l'analyse, les experts relisent et décident. Le slide ajoute que le produit a été façonné par les tests de Nationwide.

![Nationwide : 4 weeks barré, 4 hours d'analyse de threat intel](<Project Perception How Agentic Security Works  BRK318.frames/frame-44-02.jpg>)

> « work that previously took them four weeks of threat intelligence analysis can now be done in just four hours is what they report. »

### 13. Trois façons de s'en servir aujourd'hui · [45:10](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2710s)

Elles laissent trois départs, dans l'ordre. D'abord, allumer le triage et l'investigation automatiques. Les incidents de la nuit et ceux d'entre deux vacations n'attendent plus qu'on les ramasse. Le matin, l'analyste regarde le haut de la liste.

Ensuite, lancer les scanners de code, puis le pen test web, pour valider ce qui est exploitable en production. La phrase qu'elle répète : valider, et corriger.

En troisième, quand l'équipe est prête, le grand flux : à chaque rapport de menace pertinent, la boucle se déclenche, toute seule ou à la demande. Scan, écarts de détection, priorités, durcissement. On n'a pas à tout brancher le premier jour. Un workflow à forte valeur, un résultat, puis on élargit. Le but : que le travail de sécurité continue d'avancer quand l'équipe regarde ailleurs.

![Trois étapes : triage automatique, pen test web avec MDASH, protéger contre une menace](<Project Perception How Agentic Security Works  BRK318.frames/frame-45-10.jpg>)

> « So you don't have to do everything at once. »

## Questions ouvertes

- Le choix du modèle est continu : qualité, coût, latence, un score par job, et on recommence à chaque nouveau modèle. Le talk ne dit pas quel modèle tient quel agent aujourd'hui, ni qui valide un changement de modèle avant qu'il prenne un incident réel.
- Les articles de threat intel externes arrivent en préversion. Rien n'est dit sur la confiance accordée à une source extérieure avant qu'une recon demande à scanner un actif de production.
- L'AI Risk Remediation Agent est annoncé « coming soon », sans périmètre : ce qu'il aurait le droit de modifier dans un agent d'entreprise, et quelle approbation précède ce geste.
- Nationwide mesure quatre heures d'analyse de threat intel, à la place de quatre semaines. Le talk ne dit pas si les correctifs sont dans ces quatre heures, ni si la file d'approbations devient le nouveau délai.

## Ressources

La session publie trois liens, et quatre sessions voisines. Les pages, lues après le talk, mettent des noms et des chiffres sur ce que Corina et Naama montrent.

Project Perception s'appelle Microsoft Perception, en disponibilité générale depuis Ignite. Hari Pulapaka, le 17 novembre, écrit que l'agent de triage couvre environ 80 % des alertes d'une file Defender typique. La note mesure une couverture agrégée sur environ 8 millions d'alertes, toutes charges Defender confondues. Elle ne promet pas ce taux à chaque tenant. L'agent d'investigation reprend ensuite les incidents confirmés : postes, identités, e-mail, Active Directory, cloud, y compris l'activité qui n'a pas levé d'alerte.

Les sources hors Microsoft diffèrent selon l'agent. Investigation : Okta et AWS. Écriture de détections : Okta, Salesforce et AWS. Triage : Okta et Salesforce. D'autres vendeurs sont annoncés pour les mois suivants. L'agent de threat intel peut partir d'un article externe. Le playbook Detect emerging threats en tire des détections KQL adaptées au tenant, essayées sur l'historique avant qu'un analyste les active.

MDASH s'écrit Codename MDASH. Il scanne depuis le portail Defender, la ligne de commande, GitHub Actions et Azure DevOps. Le playbook Protect web app peut, en attendant le correctif de code, proposer des règles de pare-feu applicatif sur Azure Front Door. Reduce exposure risk peut coordonner le patch par Intune. Les playbooks se lancent aussi par API et par MCP, depuis un ITSM, un SIEM ou un SOAR. Un tableau d'usage et un estimateur de coût arrivent avec. Microsoft publie un banc Incalmo sur le pen test web : 31 % de tâches résolues, contre 15,2 % pour OpenAI Codex, et 91 % des tests contraints restés dans le périmètre autorisé.

Aleš Holeček, le même jour, nomme les six agents en disponibilité générale : triage, investigation, écriture de détections, threat intel, recon, priorisation de posture. Le pen test web et la réduction du risque restent en préversion. Parmi les capteurs de la couche du bas, il nomme Defender, Entra, Intune, Purview et Sentinel. Sur la page produit, Tim Russell, directeur cybersécurité de Nationwide, dit que le flux va de la menace jusqu'à la remédiation, là où il fallait plusieurs outils.

- [Microsoft Perception](https://aka.ms/PerceptionWeb). La page produit : les agents, le harness, les modèles, le contrôle, et le mot de Tim Russell.
- [Blog Perception](https://aka.ms/PerceptionBlog). Le hub. Six billets au 10 décembre 2026.
- [From first alert to verified outcome](https://techcommunity.microsoft.com/blog/perception-blog/from-first-alert-to-verified-outcome-how-to-operationalize-microsoft-perception/4580424). Hari Pulapaka, 9 décembre 2026. Le guide d'opérations en cinq temps : être prêt, commencer par le SOC, passer à la protection proactive, valider la première semaine, mesurer. L'exemple ARTEX part d'un rapport de menace.
- [More signals, stronger defense](https://techcommunity.microsoft.com/blog/perception-blog/more-signals-stronger-defense-microsoft-perception-expands-to-third-party-data/4573037). Alex Kolmann, 19 novembre 2026. AWS, Okta et Salesforce, connecteur par connecteur. Une attaque réelle de fatigue MFA sur Okta, puis le triage, l'investigation (souvent 20 à 40 minutes) et les détections sur ces sources.
- [Benchmarking Microsoft Perception for Agentic Pen Testing](https://techcommunity.microsoft.com/blog/perception-blog/benchmarking-microsoft-perception-for-agentic-pen-testing/4573271). Hari Pulapaka, 17 novembre 2026. Le détail du banc Incalmo : 175 tâches, le même modèle GPT-5.5 des deux côtés, 31 % contre 15,2 % pour Codex, 91 % contre 50 % pour le harness Terminus sur les tests de périmètre. Préversion sur invitation. L'équipe rouge est menée par Abe Starosta.
- [What's new with Microsoft Perception at Ignite 2026](https://techcommunity.microsoft.com/blog/perception-blog/whats-new-with-microsoft-perception-at-ignite-2026/4571834). Hari Pulapaka, 17 novembre 2026. La disponibilité générale, les 80 %, les sources tierces, MDASH, Intune, le coût.
- [How TÜV SÜD and Insight Enterprises are using Project Perception](https://techcommunity.microsoft.com/blog/perception-blog/how-t%C3%BCv-s%C3%BCd-and-insight-enterprises-are-using-project-perception-to-investigate-/4571188). Innocent Wafula, 11 novembre 2026. Chez TÜV SÜD, un incident Kubernetes déjà ouvert depuis deux heures revient en environ 15 minutes. Chez Insight, un cas ClickFix passe d'environ 90 minutes à une heure, et plusieurs investigations partent ensemble via le MCP.
- [Introducing the Project Perception Community](https://techcommunity.microsoft.com/blog/perception-blog/introducing-the-project-perception-community/4570251). Vicki Gach, 4 novembre 2026. Le lieu des annonces, des démos et des questions. Le programme Ignite d'origine y est aussi.
- [Security for the agentic era, powered by Microsoft Perception](https://www.microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception/). Aleš Holeček, 17 novembre 2026. La pile, les agents, le coût.
- [Microsoft Ignite](https://ignite.microsoft.com). Le catalogue.
- [BRK323, Project Perception Roadmap: New Capabilities, Use Cases & What's Next](https://ignite.microsoft.com/sessions/BRK323). Hari Pulapaka, 17 novembre. La feuille de route : personnes, agents, et contrôles.
- [LTG1447, Find. Prove. Fix. AI for Offensive Security](https://ignite.microsoft.com/sessions/LTG1447). Abe Starosta, 18 novembre. Le titre est celui du programme publié par l'équipe Perception. La fiche Ignite ne le renvoie pas dans la page.
- [LTG1225, Project Perception Live: turn threat intel into detections](https://ignite.microsoft.com/sessions/LTG1225). Naama Ben Dov. Un rapport tiers devient des détections proposées, vérifiées contre le tenant, avec les trous de couverture visibles avant le déploiement.
- [LAB681, Turn signal into real-time protections with Project Perception](https://ignite.microsoft.com/sessions/LAB681). Le lab : agents rouge, bleu et vert, du signal à la protection.

# English

**Project Perception**

**How agentic security works**

Corina Feuerstein and Naama Ben Dov · Microsoft · Ignite 2026

[YouTube](https://www.youtube.com/watch?v=SAg2w_LxGEQ) · 46:39 · 20 November 2026 · [Transcript](<Project Perception How Agentic Security Works  BRK318.md>)

---

## 1:23 a.m., nobody is awake · [1:00](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=60s)

Corina Feuerstein opens on a night. Caldova is a fictional financial services company. It is Tuesday, 1:23 a.m. Defender has detected malware on FIN-SQL-03, a critical asset. A few alerts, an incident marked New. The SOC does not know: they are asleep. The incident joins the queue. The attacker's system is not waiting.

The attack did not start at 1:23. It started long before that. Perception, she says, is born that day: the product reaches general availability.

> « so we can fight agents on the attacker side with agents on the defense side. »

Naama Ben Dov is beside her. Together they lead the product. The talk says what Perception is, how the agents work, and how an agentic defense answers attackers who already have agents of their own.

## In brief

- At Caldova the alert is there at 1:23 a.m., the SOC is asleep, and the finance data is gone by 2 a.m. The challenge is turning information into action fast enough.
- Perception, generally available that day, lines up blue, red, and green agents on a shared context: signals from the security products, a context layer, then the agents.
- Every new incident can start triage and investigation. Custom detections wait for approval. The first non-Microsoft sources, through Sentinel, are AWS, Okta, and Salesforce.
- The web app pen test, in public preview, only tests apps you can prove you own. Forty-eight MDASH findings become three reproduced weaknesses. The pull requests go out for review. They are not merged on their own.
- One question, "are we protected from Onyx Sleet?", chains threat intel, recon, detection, and posture. At Nationwide, threat-intel analysis goes from four weeks to four hours. Sensitive actions stay behind an approval, an agent identity, and least privilege.

## Key points

### 1. The countdown nobody saw · [2:05](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=125s)

The slide rewinds. At T−30 days, a report on Onyx Sleet is published. The intelligence is there. Caldova's team has no time to read it. At T−3 days, scans show potential vulnerabilities. The team is overloaded: nothing is validated as exploitable, nothing is prioritized. At 1:23 a.m., the malware is on FIN-SQL-03. The SOC does not look at the incident until 9:04 a.m., seven hours later. Around 2 a.m., the finance data is gone.

Defender had detected the threat. The signals and the intelligence were already in the building. Corina then sets Perception's three jobs: move from the incident to the answer, find and fix weaknesses before the attacker, and have specialist agents work one shared mission.

![Countdown: threat intel, exposure, the SOC, then the attacker at 2 a.m.](<Project Perception How Agentic Security Works  BRK318.frames/frame-02-05.jpg>)

> « The challenge wasn't lack of information. It was turning that information into action fast enough. »

### 2. Three layers, then blue, red, and green · [5:50](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=350s)

The stack has three floors. At the bottom, signals, sensors, and actuators from the security products: that is what gives the agents visibility and a way to act. In the middle, a context layer joins security data and intelligence. On top, the agents, the harness, and the models carry reasoning, investigation, and coordinated action. The human stays above that, on a small banner: stay in control.

The flow they show starts from a question. An analyst shares a threat-intel article and asks: are we protected? Perception understands the request, builds a plan, and splits the work. The blue team analyzes the intelligence, investigates, and writes detections. The red team maps attack paths, simulates, and exposes vulnerabilities. The green team prioritizes risk, prepares fixes, and closes gaps with the teams who keep the decision. One question becomes action across the stack.

![The Perception loop: blue, red, and green around "Are we protected?"](<Project Perception How Agentic Security Works  BRK318.frames/frame-05-50.jpg>)

> « So together, these agents turn a single question into coordinated action across the security stack. »

### 3. Every new incident starts on its own · [9:12](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=552s)

A SOC's ordinary day: an alert, an incident, and questions that take time when the evidence is scattered. Is it a real threat, what happened, how far did it spread, what do we do? Blue agents take triage and investigation so the analyst starts from answers.

Naama opens Caldova's fictional tenant. The queue is assigned to David Weston. He is the CVP who carried Perception to general availability, and in the demo he is the analyst who would inherit that list. She puts the work in hours. She turns on the Investigate attack playbook for every new incident: the triage agent confirms the threat, the attack investigation agent takes over, and the flow is set to write a detection when a coverage gap shows up. The "All new incidents" toggle is the one they recommend.

Perception does not stop at Defender data. The scope extends to sources already in the SOC and in Sentinel. The first ones: AWS, Okta, and Salesforce. More will follow.

![Investigate attack playbook, turned on for every new incident](<Project Perception How Agentic Security Works  BRK318.frames/frame-09-12.jpg>)

> « this is going to take him hours. »

### 4. The detection is written in the same flow, and it waits · [14:02](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=842s)

Naama opens an incident already underway: compromised Okta user activity, with AWS and Okta accounts. The investigation agent does not stop at the scope of the attack. It marks detection gaps, then hands off to the agent that writes detections. One agent's context becomes the next agent's input. Without that, the gap goes to a detection engineer's queue, and can sit there for days.

The report proposes rules built for this environment: clustered destructive AWS API activity, IAM permission expansion, an Okta sign-in followed by AWS federation. The agent does not publish. A low signal-to-noise detection would fill the queue. Naama reviews, then submits. The radar afterward shows coverage before and after: three rules enabled in Defender.

Corina goes back to 1:23 a.m. Triage and investigation can start before the analyst arrives. Work that took hours moves in minutes. The analyst decides. They do not reopen the case from scratch, and the next day's detection is already written.

![Coverage radar: three custom detections enabled](<Project Perception How Agentic Security Works  BRK318.frames/frame-14-02.jpg>)

> « Assuming I'm actually satisfied with this report, the detection authoring agent will not automatically push this into my environment. »

### 5. Forty-eight findings, three reproduced weaknesses · [20:22](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=1222s)

Reacting is not enough. Corina wants a step ahead: prioritize and fix weaknesses that have already been validated. Red and green agents look for what is exploitable, rank it, and speed up the fix. The demo is the web app pen test, in public preview.

Naama starts the Protect web app playbook against an application she owns. The point she stops on: the agent does not pen test an arbitrary URL. A DNS check confirms the domain is yours. MDASH has already scanned the portal's repo. The pen test reads those findings, then checks which ones are actually exploitable. Code is rarely clean, and the list can be long. The attack plan asks for approval before it runs. The test comes from the outside, inside the allowed scope, and brings back evidence.

The report on screen: 48 MDASH findings, three reproduced vulnerabilities. A SQL injection on an invoice lookup, a stored XSS on a profile, a missing ownership check. Naama names the SQL injection and the cross-site scripting. The rest of the list was not reproduced.

She then approves sending the fixes. The risk reduction agent prepares the pull requests with GitHub. It does not submit them. A coding agent drafts the fixes, and the developer who owns the application sees them with the context: why it is critical, what was reproduced, what was not. Approval inside Perception does not replace code review. Security and engineering close the gap together.

![Report: 48 MDASH findings narrowed to 3, and the request to open the PR](<Project Perception How Agentic Security Works  BRK318.frames/frame-20-22.jpg>)

> « You should only be pen testing your own applications. »

### 6. The slide says hundreds, the demo had counted 48 · [23:40](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=1420s)

Back to Caldova, three days before the attack. The potential vulnerabilities were already visible. The team, overwhelmed, could not tell which ones to fix, and fixed none of them. Corina ties that to tools that read code, MDASH included, and to AI speeding up how code is written: far more vulnerabilities get discovered, so there is far more to fix.

In the demo, 48 findings became three weaknesses proved in production. Out loud, she says "dozens." The recap slide writes "hundreds → three": potential vulnerabilities, three risks validated and prioritized. Exploitability was checked, risks were ranked, remediation was guided. Fixing everything takes time. Perception is for keeping the list short, and for putting mitigations in place while the code fixes are written. The countdown marker is back on T−3 days, the Exposure slot.

![Hundreds struck through, three: from potential vulnerabilities to validated risks](<Project Perception How Agentic Security Works  BRK318.frames/frame-23-40.jpg>)

> « So not just vulnerabilities that might exist, but weaknesses that were proven exploitable by the pen test agent in the production environment. »

### 7. A playbook is a job, and the model changes with the job · [25:05](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=1505s)

The two demos sat on the same mechanism. A playbook is a multi-agent job, a team of experts brought together on one task. It starts from a security objective, kicked off by an analyst or by an event. Perception picks the agents, red, blue, green, or a mix, and tracks the flow to the end.

The diagram cuts it into four beats: set the objective, put the agents to work, share the context, drive the action. The analyst stays above: start, steer, review, approve. The inputs are Microsoft security data (Defender, Sentinel, Entra), third-party signals (AWS, Okta, Salesforce), threat intel, and user context. The output: validated findings, prioritized actions, a coordinated response.

The piece she isolates: the agents hand context across. One agent's output is the next agent's input. The analyst does not have to carry findings from one console to another. The work stays grounded in security data, and the critical decisions come back to the human.

The second floor, under the flow, is the models. Investigating an attack, testing a vulnerability, and prioritizing a fix do not need the same kind of reasoning. They score candidate models on quality, cost, and latency, for each agent's job, and they score again when a new model ships. Inside one playbook, recon, threat intelligence, and detection authoring can each run on a different model.

![A playbook in four beats, the analyst above, the models below](<Project Perception How Agentic Security Works  BRK318.frames/frame-25-05.jpg>)

> « The agents can share context The output or findings of one of the agents can go in as input to the other and inform it. »

### 8. One question, four agents, days that become hours · [37:35](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2255s)

Back to T−30 days. The threat-intel article landed, and nobody acted. Corina sets the alternative: what if the article became the start of a defense plan, analysis, detection, and risk reduction in one flow?

Naama starts from the CISO's question. She can pick the playbook, or describe the intent and let Perception choose. Here it is Protect against a threat, and the Onyx Sleet article already in Microsoft Threat Intelligence. They announce, in public preview, support for external threat-intel articles, beyond what Defender already holds. Without the agents, she puts the work in hours or days: pull what the article says, translate it into the network, find the gaps.

The agents are the same ones as in the earlier demos. The work changes with the context they are given. The threat-intel agent extracts the artifacts and hands them on. The agent that writes detections can close a gap after an incident, or from the article: reactive and proactive. Recon asks permission before it scans a production asset. Naama approves. The agent flags a web app and hands it to the pen test, which tests that actor's techniques, not the application in general. The MDASH findings are in the same context. The proposed detections are cut for the environment and for this threat, before the fixes, which are the slower move. On posture, the recommendation list is often in the hundreds. The agents pull a short list, and it is reviewed. A code fix can go out to GitHub. The final report says what was achieved, the gaps, the detection coverage, the hardening. That is the document she takes back to the CISO.

The closing slide strikes through "days" and leaves "hours." Four boxes: threat intel, recon, detection, posture. The marker is back on T−30 days.

![Days struck through, hours: threat intel, recon, detection, posture](<Project Perception How Agentic Security Works  BRK318.frames/frame-37-35.jpg>)

> « and we are now providing answers and improving our security within hours. »

### 9. Six agents, generally available · [38:40](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2320s)

Corina recaps what is generally available that day. Six agents, across blue, red, and green. Predefined playbooks for jobs security teams already do.

The slide lists eight. Protect against a threat, identify attack paths, assess identity risks, triage an alert, investigate an attack, extract threat intelligence, detect emerging threats, plan posture remediation. The agents: recon (red), triage, attack investigation, threat intelligence, detection authoring (blue), posture prioritization (green). The badge says Generally available. Teams can put it to work immediately.

![Eight playbooks and six agents, Generally available badge](<Project Perception How Agentic Security Works  BRK318.frames/frame-38-40.jpg>)

### 10. The web preview, and the agents that will defend agents · [39:35](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2375s)

What comes next is on another slide, split in two. In public preview: think like an attacker, with the web pen test and the Protect web app playbook, and secure the foundation, with exposure-risk reduction. The named agents are the Web App Pen Test Agent and the Risk Reduction Agent. Under "coming soon," a third column: secure the enterprise agent, several playbooks, and an AI Risk Remediation Agent.

Corina points to the insider AI risk sessions. The direction she gives: leave response-only defense, and hold a continuous protection, including for AI-powered environments.

She then asks the room to picture the same "are we protected?" flow as it exists in most organizations. Once every six months, or once a year. Experts, a pen-test team, then the lessons traveling to the teams who fix and who write detections. A lot of people, a heavy process, costly. The same chain can run with agents collaborating.

![Public preview: web pen test and risk reduction. Coming soon: enterprise agents](<Project Perception How Agentic Security Works  BRK318.frames/frame-39-35.jpg>)

### 11. Autonomy stops at Approve · [42:12](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2532s)

When these agents run together, the question becomes who keeps the decision. Autonomy does not mean giving up oversight. The agents carry work on their own, and they want them more autonomous. At critical actions, the team decides: a manual review, or let it proceed.

The slide shows the queue. A web pen test against contoso-shop.net is waiting. Approve and Deny sit side by side. Next to it: a protect-against-a-threat and an investigation already in progress, and a triage as well. Three lines on the left. Critical actions ask for approval. Every action is logged and auditable. Agents run under their own identity, not under a human identity, with the least privilege the job needs and nothing else. The speed is the agents'. The visibility, the permissions, and the control stay with the team.

![Autonomy with control: the web pen test waits on Approve or Deny](<Project Perception How Agentic Security Works  BRK318.frames/frame-42-12.jpg>)

> « With perception, autonomy doesn't mean giving up oversight. »

### 12. Nationwide: four weeks of analysis, four hours · [44:02](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2642s)

What the team gets fits on four cards. Faster: less time piecing evidence together, answers sooner. Broader: incidents that used to sit in the queue get triaged and investigated. Earlier: exploitable weaknesses are found and prioritized before an attacker uses them. And the control, already covered.

This is not only a demo. A preview program has been running for a few months. Nationwide worked with them on these scenarios. Threat-intel analysis that took them four weeks now takes four hours, by their own account. The time returned goes to action. Agents carry the analysis, experts review and decide. The slide adds that the product was shaped by Nationwide's testing.

![Nationwide: 4 weeks struck through, 4 hours of threat-intel analysis](<Project Perception How Agentic Security Works  BRK318.frames/frame-44-02.jpg>)

> « work that previously took them four weeks of threat intelligence analysis can now be done in just four hours is what they report. »

### 13. Three ways to put it to work today · [45:10](https://www.youtube.com/watch?v=SAg2w_LxGEQ&t=2710s)

They leave three starting points, in order. First, turn on automatic triage and investigation. Incidents overnight, and the ones between shifts, no longer wait for someone to pick them up. In the morning, the analyst looks at the top of the list.

Second, run the code scanners, then the web app pen test, to validate what is exploitable in production. The line she repeats: validate, and fix.

Third, when the team is ready, the long flow: when a relevant threat report comes in, the loop triggers, on its own or on demand. Scan, detection gaps, priorities, hardening. There is no need to connect everything on day one. One high-value workflow, a result, then expand. The aim: security work keeps moving when the team is looking elsewhere.

![Three steps: automatic triage, web pen test with MDASH, protect against a threat](<Project Perception How Agentic Security Works  BRK318.frames/frame-45-10.jpg>)

> « So you don't have to do everything at once. »

## Open questions

- Model choice is continuous: quality, cost, latency, a score per job, and they rescore when a new model ships. The talk does not say which model holds which agent today, or who signs off a model change before it takes a real incident.
- External threat-intel articles are coming in public preview. Nothing is said about how much trust an outside source gets before recon asks to scan a production asset.
- The AI Risk Remediation Agent is announced as "coming soon," with no boundary: what it would be allowed to change inside an enterprise agent, and which approval comes before that move.
- Nationwide's number is four hours of threat-intel analysis, in place of four weeks. The talk does not say whether the fixes are inside those four hours, or whether the approval queue becomes the new delay.

## Resources

The session publishes three links, and four neighboring sessions. The pages, read after the talk, put names and numbers on what Corina and Naama show.

Project Perception is now Microsoft Perception, generally available since Ignite. On 17 November, Hari Pulapaka writes that the Triage Agent covers about 80% of the alerts in a typical Defender queue. The note measures aggregate coverage across about 8 million alerts, all Defender workloads together. It does not promise that rate to every tenant. The Attack Investigation Agent then takes the confirmed incidents: endpoints, identities, email, Active Directory, cloud, including activity that raised no alert.

The non-Microsoft sources differ by agent. Investigation: Okta and AWS. Detection authoring: Okta, Salesforce, and AWS. Triage: Okta and Salesforce. More vendors are announced for the months ahead. The Threat Intelligence Agent can start from an external article. The Detect emerging threats playbook turns that into tenant-specific KQL detections, tried against history before an analyst activates them.

MDASH is written Codename MDASH. It scans from the Defender portal, the command line, GitHub Actions, and Azure DevOps. While the code fix is still being written, the Protect web app playbook can propose web application firewall rules on Azure Front Door. Reduce exposure risk can coordinate the patch through Intune. Playbooks also start through an API and through MCP, from an ITSM, a SIEM, or a SOAR. A usage dashboard and a cost estimator ship with them. Microsoft publishes an Incalmo benchmark of the web pen test: 31% of tasks solved, against 15.2% for OpenAI Codex, and 91% of the safety-constrained tests stayed inside the authorized scope.

The same day, Aleš Holeček names the six generally available agents: triage, investigation, detection authoring, threat intelligence, recon, and posture prioritization. The web pen test and risk reduction stay in preview. Among the sensors in the bottom layer, he names Defender, Entra, Intune, Purview, and Sentinel. On the product page, Tim Russell, Cybersecurity Director at Nationwide, says the flow runs from the threat through to remediation, where several tools used to be required.

- [Microsoft Perception](https://aka.ms/PerceptionWeb). The product page: the agents, the harness, the models, the control, and Tim Russell's line.
- [Perception blog](https://aka.ms/PerceptionBlog). The hub. Six posts as of 10 December 2026.
- [From first alert to verified outcome](https://techcommunity.microsoft.com/blog/perception-blog/from-first-alert-to-verified-outcome-how-to-operationalize-microsoft-perception/4580424). Hari Pulapaka, 9 December 2026. The operations guide in five steps: get ready, start in the SOC, move to proactive protection, validate the first week, measure. The ARTEX example starts from a threat report.
- [More signals, stronger defense](https://techcommunity.microsoft.com/blog/perception-blog/more-signals-stronger-defense-microsoft-perception-expands-to-third-party-data/4573037). Alex Kolmann, 19 November 2026. AWS, Okta, and Salesforce, connector by connector. A real Okta MFA-fatigue attack, then triage, investigation (often 20 to 40 minutes), and detections on those sources.
- [Benchmarking Microsoft Perception for Agentic Pen Testing](https://techcommunity.microsoft.com/blog/perception-blog/benchmarking-microsoft-perception-for-agentic-pen-testing/4573271). Hari Pulapaka, 17 November 2026. The Incalmo benchmark in detail: 175 tasks, the same GPT-5.5 model on both sides, 31% against 15.2% for Codex, 91% against 50% for the Terminus harness on scope tests. Invite-only preview. The red team is led by Abe Starosta.
- [What's new with Microsoft Perception at Ignite 2026](https://techcommunity.microsoft.com/blog/perception-blog/whats-new-with-microsoft-perception-at-ignite-2026/4571834). Hari Pulapaka, 17 November 2026. General availability, the 80%, the third-party sources, MDASH, Intune, cost.
- [How TÜV SÜD and Insight Enterprises are using Project Perception](https://techcommunity.microsoft.com/blog/perception-blog/how-t%C3%BCv-s%C3%BCd-and-insight-enterprises-are-using-project-perception-to-investigate-/4571188). Innocent Wafula, 11 November 2026. At TÜV SÜD, a Kubernetes incident already open for two hours comes back in about 15 minutes. At Insight, a ClickFix case goes from about 90 minutes to an hour, and several investigations start together through MCP.
- [Introducing the Project Perception Community](https://techcommunity.microsoft.com/blog/perception-blog/introducing-the-project-perception-community/4570251). Vicki Gach, 4 November 2026. The place for announcements, demos, and questions. The original Ignite schedule is there too.
- [Security for the agentic era, powered by Microsoft Perception](https://www.microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception/). Aleš Holeček, 17 November 2026. The stack, the agents, the cost.
- [Microsoft Ignite](https://ignite.microsoft.com). The catalog.
- [BRK323, Project Perception Roadmap: New Capabilities, Use Cases & What's Next](https://ignite.microsoft.com/sessions/BRK323). Hari Pulapaka, 17 November. The roadmap: people, agents, and controls.
- [LTG1447, Find. Prove. Fix. AI for Offensive Security](https://ignite.microsoft.com/sessions/LTG1447). Abe Starosta, 18 November. The title is the one in the schedule the Perception team published. The Ignite page itself does not return it.
- [LTG1225, Project Perception Live: turn threat intel into detections](https://ignite.microsoft.com/sessions/LTG1225). Naama Ben Dov. A third-party report becomes proposed detections, checked against the tenant, with the coverage gaps visible before deployment.
- [LAB681, Turn signal into real-time protections with Project Perception](https://ignite.microsoft.com/sessions/LAB681). The lab: red, blue, and green agents, from the signal to the protection.
