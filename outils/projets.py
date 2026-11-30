"""Génère les pages projet (projet/*.html) à partir des données ci-dessous : python3 outils/projets.py
Mise en page : en-tête (catégorie, titre, accroche, visuel), 01 contexte, 02 approche, 03 solution en six points,
04 réalisation et technologies, écrans ou vidéos, l'idée derrière le projet, projet suivant."""
import html, pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent
e = html.escape

P = [
 dict(slug='flashdevis', nom='Flash|Devis.', categorie='Application SaaS · Artisans du bâtiment',
  accroche="Le devis prêt avant de quitter le chantier.",
  intro="Un artisan perd des soirées à recopier ses prix et à relancer ses clients. FlashDevis transforme une description dictée sur le chantier en devis chiffré avec ses propres tarifs, que le client signe sur son téléphone.",
  tags=['Application SaaS', 'Bâtiment', 'Voix et IA'], statut="Application en ligne · Abonnement Pro actif",
  visuel=('img', '/assets/apercus/flashdevis-accueil.webp', "Page d'accueil de FlashDevis", 'Page d’accueil · FlashDevis'),
  contexte=("Un devis, c'est souvent une soirée de perdue.",
   ["Sur le chantier, l'artisan prend des notes. Le soir, il recopie ses prix, recalcule la TVA, vérifie les mentions obligatoires, envoie un PDF, puis attend une signature papier.",
    "Les impayés s'oublient, les numéros de facture se mélangent, et l'obligation de facture électronique arrive en 2027 pour les micro-entreprises.",
    "FlashDevis part de ce constat : le devis doit pouvoir être prêt avant même de quitter le client."]),
  approche=("Moins de saisie, plus de pré-rempli.",
   "L'artisan décrit les travaux comme à un collègue. L'application écrit les lignes, reprend ses tarifs déjà validés et ne lui demande que ce qu'elle ne peut pas deviner.",
   ["Chaque prix confirmé est mémorisé et proposé au devis suivant. Un prix suggéré par l'assistant est toujours signalé comme estimation à vérifier.",
    "L'interface est pensée pour une seule main, sur téléphone, avec une barre de navigation en bas et un gros bouton micro toujours accessible."]),
  solution=("Du chantier au paiement, en un seul outil.", [
   ('Devis à la voix', "Dictée dans le navigateur, puis rédaction des lignes par Claude : quantités, unités, TVA et prix, avec une sortie structurée validée."),
   ('Signature à distance', "Le client reçoit un lien secret, consulte le devis et signe sur son téléphone, sans créer de compte. L'artisan est prévenu par e-mail."),
   ('Documents conformes', "PDF de devis et de factures avec SIRET, TVA ou franchise, assurance, validité, acompte et pénalités. Numérotation sans trou."),
   ('Suivi et relances', "Tableau de bord : à signer, à facturer, impayés. Facture d'acompte, relance d'un impayé en un geste, courbe des encaissements."),
   ('Fiche entreprise pré-remplie', "Recherche dans le registre des entreprises par nom ou SIREN, adresses complétées automatiquement, import d'un ancien devis ou d'une facture."),
   ('Abonnement Pro', "3 devis par mois offerts, puis 12 € HT par mois avec 14 jours d'essai. Paiement et résiliation gérés par Stripe.")]),
  realisation=("Des règles tenues par la base, pas par l'interface.",
   "L'application est une PWA React servie par Vercel, avec Supabase pour les comptes, les données et la sécurité.",
   ["Les règles sensibles vivent dans PostgreSQL : chaque artisan ne voit que ses données (RLS), la numérotation reste continue même en parallèle, le quota gratuit est appliqué par la base, et une facture émise est figée.",
    "Les fonctions serveur gardent les clés hors du navigateur : génération par Claude limitée par compte, webhook Stripe signé, e-mails transactionnels Brevo.",
    "Les calculs, l'export comptable et les règles SQL sont couverts par des tests automatisés."]),
  techno=['React 19', 'TypeScript', 'Vite', 'Tailwind', 'Supabase', 'PostgreSQL', 'Vercel', 'Stripe', 'Claude API', 'Brevo', 'Zod', 'PWA'],
  ecrans=('flashdevis', 4), videos=None,
  idee=("Partir du chantier", "pour concevoir un outil", "qu'on ouvre d'une main."),
  idee_txt="FlashDevis est né d'échanges avec des artisans : chaque écran a été simplifié jusqu'à pouvoir être utilisé entre deux interventions, sans formation.",
  liens=[('Ouvrir FlashDevis', 'https://flashdevis.opsvera.fr')]),

 dict(slug='gowithme', nom='GoWith|Me.', categorie='Marketplace mobile · Colivraison',
  accroche="Envoyer un colis avec quelqu'un qui part déjà.",
  intro="Entre l'Afrique et l'Europe, envoyer un colis coûte cher et prend du temps. Pendant ce temps, des voyageurs ont des kilos libres dans leur valise. GoWithMe met les deux en relation, avec une identité vérifiée et un paiement sécurisé.",
  tags=['Application mobile', 'Marketplace', 'Paiements'], statut="En développement · Lancement public à venir",
  visuel=('tel', '/assets/apercus/gowithme-1.webp', "Écran d'accueil de GoWithMe", 'Application mobile · GoWithMe'),
  contexte=("Des kilos libres d'un côté, des colis en attente de l'autre.",
   ["Beaucoup de familles envoient régulièrement des colis entre l'Europe et l'Afrique. Les transporteurs sont chers et lents, et l'envoi par connaissance repose sur la confiance.",
    "En face, chaque vol emporte des voyageurs dont la valise n'est pas pleine.",
    "Le défi n'est pas technique d'abord : il faut que l'expéditeur et le voyageur puissent se faire confiance."]),
  approche=("Construire la confiance dans le produit.",
   "Chaque étape a été pensée pour rassurer les deux côtés : savoir qui transporte, être sûr d'être payé, prouver la remise et la livraison.",
   ["Le voyageur fait vérifier son identité, son vol est contrôlé, et l'argent reste bloqué tant que le colis n'est pas livré.",
    "Les codes de remise et de livraison ferment la boucle : le paiement n'est libéré qu'au bon moment."]),
  solution=("Une marketplace complète, de l'annonce à la livraison.", [
   ('Annonces et recherche', "Les voyageurs publient leurs trajets et leurs kilos disponibles, les expéditeurs trouvent le bon départ."),
   ('Identité vérifiée', "Vérification d'identité avec Didit avant de pouvoir transporter un colis."),
   ('Vols contrôlés', "Les données de vols AeroDataBox confirment le trajet annoncé par le voyageur."),
   ('Paiement séquestré', "Stripe pour l'Europe, Flutterwave pour l'Afrique : l'argent est libéré à la livraison."),
   ('Codes de remise', "Un code à la remise, un autre à la livraison, pour prouver chaque étape."),
   ('Suivi en temps réel', "Les deux parties suivent l'avancement du colis et échangent dans l'application.")]),
  realisation=("Un monorepo pour l'appli, l'API et le back-office.",
   "Le projet partage son code entre l'application mobile, l'API et l'outil d'administration.",
   ["L'API NestJS s'appuie sur PostgreSQL et Redis. L'application mobile est écrite en React Native avec Expo.",
    "Les environnements tournent en Docker Compose, et chaque push passe par une CI GitHub Actions : lint, tests et build."]),
  techno=['React Native', 'Expo', 'NestJS', 'TypeScript', 'PostgreSQL', 'Redis', 'Stripe', 'Flutterwave', 'Didit', 'Docker', 'GitHub Actions'],
  ecrans=('gowithme', 5), videos=None,
  idee=("Rapprocher deux besoins", "qui se croisent déjà", "dans chaque avion."),
  idee_txt="GoWithMe montre comment un produit peut créer de la confiance entre inconnus : vérification, paiement bloqué et preuves à chaque étape.", liens=[]),

 dict(slug='splitease', nom='Split|Ease.', categorie='Application web installable · Finances entre amis',
  accroche="Les comptes entre amis, sans calculs ni malaise.",
  intro="En voyage ou en colocation, les dépenses s'accumulent et personne ne sait qui doit quoi. SplitEase garde la trace de chaque dépense et calcule le moins de remboursements possible.",
  tags=['PWA', 'Temps réel', 'Accessibilité'], statut="Application en ligne",
  visuel=('tel', '/assets/apercus/splitease-1.webp', "Écran de SplitEase", 'Application installable · SplitEase'),
  contexte=("Qui doit combien à qui ?",
   ["Après un week-end à plusieurs, chacun a payé quelque chose : l'essence, les courses, le logement. Refaire les comptes prend du temps et crée des tensions.",
    "Les tableurs partagés se perdent, et les remboursements croisés se multiplient."]),
  approche=("Le moins de virements possible.",
   "L'application ne se contente pas d'additionner : elle simplifie les dettes pour que chacun fasse le minimum de remboursements.",
   ["Elle doit marcher partout, même sans réseau en voyage, et s'installer comme une vraie application.",
    "Mobile d'abord, avec un thème clair ou sombre et une accessibilité WCAG AA."]),
  solution=("Tout ce qu'il faut pour partager les frais.", [
   ('Groupes partagés', "Un groupe par voyage ou colocation, partagé par un simple lien."),
   ('Simplification des dettes', "Un algorithme de graphe réduit le nombre de remboursements nécessaires."),
   ('Temps réel', "Les dépenses ajoutées apparaissent instantanément chez tous les membres."),
   ('Hors ligne', "Les dépenses saisies sans réseau se synchronisent au retour de la connexion."),
   ('Export CSV', "Les comptes du groupe s'exportent pour être archivés ou analysés."),
   ('Accessible', "Navigation au clavier, contrastes vérifiés, thème clair ou sombre.")]),
  realisation=("Une PWA légère adossée à Supabase.",
   "L'interface est écrite en React et TypeScript, l'authentification, la base et la synchronisation reposent sur Supabase.",
   ["Les données vivent dans PostgreSQL, avec une synchronisation en temps réel entre les membres d'un groupe.",
    "L'application s'installe sur l'écran d'accueil et fonctionne hors ligne grâce au service worker."]),
  techno=['React 18', 'TypeScript', 'Supabase', 'PostgreSQL', 'Tailwind', 'PWA'],
  ecrans=('splitease', 6), videos=None,
  idee=("Enlever le malaise", "des comptes entre amis", "en un seul écran."), idee_txt="SplitEase montre qu'un bon algorithme peut se cacher derrière une interface très simple.",
  liens=[('Ouvrir SplitEase', 'https://splitease.opsvera.fr')]),

 dict(slug='doodle-video', nom='Doodle Video.', categorie='Automatisation · Production vidéo',
  accroche="Du script à la vidéo publiée, sans montage à la main.",
  intro="Publier une vidéo animée par jour demande normalement des heures de travail. Doodle Video est un plugin Claude Code qui pilote toute la chaîne : script, voix, animation, contrôles qualité et export pour les réseaux.",
  tags=['Claude Code', 'Animation', 'Pipeline'], statut="74 épisodes produits · Un par jour sur TikTok",
  visuel=('video', '/assets/videos/ep74.mp4', '/assets/videos/ep74.jpg', 'Épisode 74 · style Blocs 3D'),
  contexte=("Une vidéo par jour, c'est un métier à plein temps.",
   ["Écrire, enregistrer la voix, animer, sous-titrer, monter et exporter dans plusieurs formats : chaque vidéo courte représente des heures de travail.",
    "L'objectif était de garder la main sur l'histoire et de confier tout le reste à un pipeline fiable."]),
  approche=("Valider ce qui coûte, automatiser le reste.",
   "Le script est validé avant toute dépense : la voix n'est générée qu'une fois le texte accepté, et chaque phrase payée est mise en cache.",
   ["Chaque image est calculée par du code à partir du minutage de la voix : les mouvements, les sous-titres et les bruitages tombent au bon mot.",
    "Des contrôles automatiques refusent une vidéo avant publication : plan figé, texte dans les zones masquées, voix mal comprise, rythme trop lent."]),
  solution=("Un studio d'animation en ligne de commande.", [
   ('Écriture guidée', "Formats éprouvés (histoires, énigmes, « Dans ce monde »), règles d'écriture et vérification du script avant la voix."),
   ('Voix expressive', "Voix ElevenLabs avec émotions, une voix par personnage, alignées mot à mot."),
   ('Animation 2D et 3D', "Moteur 2D en canvas, puis personnages en blocs 3D avec three.js : gestes, expressions, câlins, caméra par plan."),
   ('Sous-titres et effets', "Sous-titres colorés selon le sens des mots, bouche calée sur le volume de la voix, secousses, zooms et flash."),
   ('Contrôle qualité', "Zones sûres, images noires ou figées, volume à -14 LUFS, transcription Whisper comparée au texte."),
   ('Export multi-formats', "TikTok, Reels, Shorts et Instagram 4:5, couvertures et textes de publication.")]),
  realisation=("Un rendu déterministe, image par image.",
   "Chaque film est une page web dont l'état dépend uniquement du temps : le navigateur headless calcule chaque image, FFmpeg assemble l'image, la voix et la musique.",
   ["Le pipeline est découpé en outils Python et JavaScript appelés par les skills du plugin : synthèse et alignement de la voix, minutage, rendu, mixage, sous-titres et vérifications.",
    "Le même projet peut être rendu en vertical, en carré ou en 16:9 sans réécrire les scènes."]),
  techno=['Claude Code', 'JavaScript', 'three.js', 'Python', 'Playwright', 'FFmpeg', 'Whisper', 'ElevenLabs'],
  ecrans=None, videos=[('ep74', 'La batterie', 'histoire 3D'), ('ep59', 'Vendredi 13', 'comédie 2D'), ('ep58', "Tu l'as vu ?", 'énigme 2D')],
  idee=("Garder la main", "sur l'histoire", "et automatiser le reste."), idee_txt="Doodle Video illustre une démarche d'outillage : transformer un travail répétitif en pipeline contrôlé, mesurable et reproductible.", liens=[]),

 dict(slug='gaming-clips-factory', nom='Gaming Clips|Factory.', categorie='Automatisation · Clips gaming',
  accroche="Un stream de trois heures, dix clips verticaux prêts à publier.",
  intro="Repérer les meilleurs moments d'un stream, les recadrer en vertical et les sous-titrer prend des heures. GamingClips Factory le fait automatiquement, à partir de vidéos dont on détient les droits, et produit des clips prêts pour TikTok, Shorts et Reels.",
  tags=['Vidéo', 'IA', 'Pipeline'], statut="Application en ligne · Phase 2 en grande partie livrée",
  visuel=('tel', '/assets/apercus/gcf-1.webp', "Tableau de bord de GamingClips Factory", 'Tableau de bord · GamingClips Factory'),
  contexte=("Les meilleurs moments sont noyés dans des heures de vidéo.",
   ["Un créateur gaming produit des heures de stream. Les moments qui feraient un bon clip, une action folle, un fou rire, une surprise, ne durent que quelques secondes.",
    "Les retrouver, les recadrer en vertical, ajouter des sous-titres, un hook et des hashtags demande un travail de montage répétitif pour chaque clip."]),
  approche=("Hybride, pas « tout IA ».",
   "Le traitement lourd passe par FFmpeg, OpenCV et Whisper, le choix des moments par des règles explicables. Le LLM reste optionnel et n'intervient que là où il apporte de la valeur.",
   ["Chaque étape coûteuse est mise en cache : une analyse interrompue reprend là où elle s'était arrêtée.",
    "Le cadre légal fait partie du produit : confirmation des droits à l'import, domaines autorisés, aucun contournement de protection et aucune publication automatique."]),
  solution=("Un studio de clips de bout en bout.", [
   ('Détection des moments', "Scoring de l'audio, de l'image et de la transcription : surprise, action, émotion, humour, avec un contexte avant et après."),
   ('Transcription', "faster-whisper avec mots horodatés, sur processeur ou carte graphique."),
   ('Cadrage 9:16', "Suivi du visage et six stratégies de cadrage : gameplay, streamer, écran partagé, webcam, suivi, fond flou."),
   ('Sous-titres et hook', "Presets de sous-titres animés, mot surligné, hook tiré du contenu réel du clip."),
   ('Titres et hashtags', "Titres, descriptions et hashtags adaptés au jeu détecté."),
   ('Contrôle et export', "Contrôle qualité, variantes de clips, export MP4, SRT et metadata.json.")]),
  realisation=("Une API, un worker, une CLI et une interface web.",
   "Le backend Python expose une API FastAPI et une CLI Typer ; une file de tâches persistée en base fait tourner les traitements, avec reprise après erreur.",
   ["L'interface Next.js permet d'importer une vidéo, de parcourir les moments détectés et d'ajuster chaque clip.",
    "Tout se règle sans toucher au code : durées, poids du scoring, presets de sous-titres et jeux reconnus sont dans des fichiers de configuration. Docker Compose lance l'ensemble, avec un déploiement prévu sur Vercel et Railway."]),
  techno=['Python', 'FastAPI', 'SQLModel', 'FFmpeg', 'OpenCV', 'faster-whisper', 'Claude API', 'Next.js', 'TypeScript', 'Docker'],
  ecrans=('gcf', 4), videos=None,
  idee=("Laisser la machine", "chercher les moments", "et garder le dernier mot."), idee_txt="GamingClips Factory illustre une approche pragmatique de l'IA : des règles explicables et testées d'abord, un modèle de langage seulement là où il fait la différence.", liens=[('Voir le code', 'https://github.com/adiel-sml/gaming-clips-factory')]),

 dict(slug='ca-joue', nom='Ça joue.', categorie='Application installable · Jeux de soirée',
  accroche="Quinze jeux de soirée dans un seul téléphone.",
  intro="Un téléphone qu'on se passe autour de la table, et la soirée démarre. Ça joue rassemble Mimes, Time's Up, Undercover, Loup-garou, Action ou Vérité, des jeux pour les couples et trois jeux solo. Gratuit, sans compte, sans publicité.",
  tags=['PWA', 'Hors ligne', 'Jeux'], statut="Application gratuite · Hors ligne",
  visuel=('tel', '/assets/apercus/cajoue-1.webp', "Écran d'accueil de Ça joue", 'Application installable · Ça joue'),
  contexte=("Une soirée, dix applis, des publicités partout.",
   ["Pour jouer en groupe, il faut souvent une application par jeu, un compte, et des publicités qui coupent la partie.",
    "Les cartes physiques s'usent et se perdent, et le contenu s'épuise vite."]),
  approche=("Un seul téléphone, aucun obstacle.",
   "Pas de compte, pas de réseau nécessaire, pas de publicité : on ouvre et on joue.",
   ["Le contenu est volumineux pour ne jamais tourner en rond : 2 250 questions de quiz, des centaines de mots et de cartes par jeu.",
    "Le Loup-garou a même un meneur vocal, pour que tout le monde puisse jouer."]),
  solution=("Des jeux pour chaque type de soirée.", [
   ('En équipes', "Faire deviner (Mimes, Mot interdit, Time's Up) et un Quiz de culture générale."),
   ('Tous ensemble', "Action ou Vérité, Je n'ai jamais, Tu préfères, Le plus susceptible de, La Bombe."),
   ('Rôles secrets', "Undercover et Loup-garou, avec un meneur vocal pour que tout le monde joue."),
   ('Pour les couples', "Un jeu de couple trois en un, et un rendez-vous surprise qui donne une mission à chacun."),
   ('Tout seul', "Mot mystère, mini mots croisés et mots mêlés, avec des points."),
   ('Hors ligne', "Tout le contenu est embarqué : l'application marche sans réseau."),
   ('Tablette et téléphone', "Mise en page élargie sur tablette, en portrait comme en paysage.")]),
  realisation=("Du JavaScript léger, installable partout.",
   "L'application est construite avec Vite, installable comme une PWA et empaquetée avec Capacitor pour les stores.",
   ["Tout le contenu est chargé localement, pour un démarrage instantané et un fonctionnement sans connexion."]),
  techno=['JavaScript', 'Vite', 'PWA', 'Capacitor'], ecrans=('cajoue', 6), videos=None,
  idee=("Faire disparaître", "l'application", "derrière la soirée."), idee_txt="Ça joue montre qu'un produit grand public réussi est d'abord un produit qui ne gêne jamais.", liens=[('Jouer à Ça joue', 'https://cajoue.opsvera.fr')]),

 dict(slug='lab-devops', nom='Lab DevOps.', categorie='Infrastructure · GitOps',
  accroche="Toute la chaîne IaC, Kubernetes et GitOps sur des VM locales.",
  intro="Avant de mettre quelque chose en production, je le teste dans mon laboratoire : des machines provisionnées en code, un cluster Kubernetes, et des déploiements synchronisés sur un dépôt Git.",
  tags=['IaC', 'Kubernetes', 'GitOps'], statut="Laboratoire personnel · En évolution",
  visuel=('pipeline', ['Terraform', 'Ansible', 'kind', 'Helm', 'Argo CD', 'GitLab CI'], None, 'De la VM au déploiement'),
  contexte=("Tester sans risquer la production.",
   ["Les outils d'infrastructure évoluent vite, et une erreur en production coûte cher.",
    "Il me fallait un environnement reproductible pour essayer, casser et reconstruire."]),
  approche=("Tout décrire en code.",
   "Chaque élément du lab est versionné : les machines, leur configuration, le cluster et les applications.",
   ["Le dépôt Git devient la source de vérité : ce qui est fusionné est déployé, ce qui est retiré disparaît du cluster."]),
  solution=("Une plateforme complète, de bout en bout.", [
   ('Provisionnement', "Les VM sont créées en Terraform."),
   ('Configuration', "Des playbooks Ansible installent et configurent les machines."),
   ('Kubernetes', "Les applications tournent sur un cluster kind."),
   ('Packaging', "Chaque application est packagée en chart Helm : déploiements, services, configuration."),
   ('GitOps', "Argo CD synchronise en continu le cluster sur le dépôt Git."),
   ('Pipelines', "GitLab CI valide et construit à chaque modification.")]),
  realisation=("Reconstruire à l'identique, à tout moment.",
   "Le lab peut être détruit et recréé entièrement à partir du dépôt.",
   ["C'est là que je prépare les migrations, comme le passage de Docker à Kubernetes, avant de les proposer en production."]),
  techno=['Terraform', 'Ansible', 'kind', 'Kubernetes', 'Helm', 'Argo CD', 'GitLab CI', 'Linux'], ecrans=None, videos=None,
  idee=("Tester ici", "pour ne jamais improviser", "en production."), idee_txt="Ce lab illustre ma façon de travailler en DevOps : reproductible, versionné et vérifié avant d'arriver chez l'utilisateur.", liens=[]),
]

NOMS = {'flashdevis': 'FlashDevis', 'gowithme': 'GoWithMe', 'splitease': 'SplitEase', 'doodle-video': 'Doodle Video', 'lab-devops': 'Lab DevOps', 'ca-joue': 'Ça joue', 'gaming-clips-factory': 'GamingClips Factory'}

def titre_html(nom):
    debut, _, fin = nom.rpartition('|') if '|' in nom else nom.rpartition(' ')
    return (e(debut) + '<br>' if debut else '') + f'<em>{e(fin)}</em>'

def visuel(v):
    kind = v[0]
    if kind == 'img': return f'<figure class="pj-visuel large"><figcaption>{e(v[3])}</figcaption><img src="{v[1]}" alt="{e(v[2])}" width="1200" height="750"></figure>'
    if kind == 'tel': return f'<figure class="pj-visuel"><figcaption>{e(v[3])}</figcaption><div class="telephone"><img src="{v[1]}" alt="{e(v[2])}" width="540" height="1169"></div></figure>'
    if kind == 'video': return f'<figure class="pj-visuel"><figcaption>{e(v[3])}</figcaption><video src="{v[1]}" poster="{v[2]}" controls preload="none" playsinline></video></figure>'
    etapes = ''.join(f'<li><span>{i + 1:02d}</span>{e(x)}</li>' for i, x in enumerate(v[1]))
    return f'<figure class="pj-visuel"><figcaption>{e(v[3])}</figcaption><ol class="pj-pipeline">{etapes}</ol></figure>'

def page(p, suivant):
    ctx = ''.join(f'<p{" class=lead" if i == 0 else ""}>{e(t)}</p>' for i, t in enumerate(p['contexte'][1]))
    app = f'<p class="lead">{e(p["approche"][1])}</p>' + ''.join(f'<p>{e(t)}</p>' for t in p['approche'][2])
    sol = ''.join(f'<div class="pj-point"><span>{i + 1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(p['solution'][1]))
    rea = f'<p class="lead">{e(p["realisation"][1])}</p>' + ''.join(f'<p>{e(t)}</p>' for t in p['realisation'][2])
    tech = ''.join(f'<li>{e(t)}</li>' for t in p['techno'])
    tags = ''.join(f'<li>{e(t)}</li>' for t in p['tags'])
    medias = ''
    if p['ecrans']:
        app_id, n = p['ecrans']
        medias = '<section class="pj-bloc"><div class="pj-wrap"><p class="pj-eyebrow">Écrans</p><div class="ecrans pj-ecrans">' + ''.join(
            f'<figure class="telephone"><img src="/assets/apercus/{app_id}-{i + 1}.webp" alt="{e(p["nom"].rstrip("."))}, écran {i + 1}" loading="lazy" width="540" height="1169"></figure>' for i in range(n)) + '</div></div></section>'
    if p['videos']:
        medias = '<section class="pj-bloc"><div class="pj-wrap"><p class="pj-eyebrow">Rendus produits par le plugin</p><div class="videos">' + ''.join(
            f'<figure><video src="/assets/videos/{v}.mp4" poster="/assets/videos/{v}.jpg" controls preload="none" playsinline></video><figcaption>{e(t)} <small>{e(s)}</small></figcaption></figure>' for v, t, s in p['videos']) + '</div></div></section>'
    liens = ''.join(f'<a class="btn" href="{u}" target="_blank" rel="noopener">{e(t)} →</a>' for t, u in p['liens'])
    a, b, c = p['idee']
    nom_simple, nom_suiv = NOMS[p['slug']], NOMS[suivant['slug']]
    corps = f'''<main class="pj">
  <section class="pj-hero"><div class="pj-wrap pj-hero-grille">
    <div>
      <a class="retour" href="/projets">← Tous les projets</a>
      <p class="pj-eyebrow">{e(p['categorie'])}</p>
      <h1 class="pj-titre">{titre_html(p['nom'])}</h1>
      <p class="pj-accroche">{e(p['accroche'])}</p>
      <p class="pj-intro">{e(p['intro'])}</p>
      <ul class="pj-tags">{tags}</ul>
      <p class="pj-statut">{e(p['statut'])}</p>
    </div>
    {visuel(p['visuel'])}
  </div></section>
  <section class="pj-bloc"><div class="pj-wrap pj-deux"><div><p class="pj-eyebrow">01 / Le contexte</p><h2>{e(p['contexte'][0])}</h2></div><div class="pj-texte">{ctx}</div></div></section>
  <section class="pj-bloc bande"><div class="pj-wrap pj-deux"><div><p class="pj-eyebrow">02 / L'approche</p><h2>{e(p['approche'][0])}</h2></div><div class="pj-texte">{app}</div></div></section>
  <section class="pj-bloc"><div class="pj-wrap"><p class="pj-eyebrow">03 / La solution</p><h2 class="pj-h2-seul">{e(p['solution'][0])}</h2><div class="pj-points">{sol}</div></div></section>
  <section class="pj-bloc bande"><div class="pj-wrap pj-deux"><div><p class="pj-eyebrow">04 / Réalisation</p><h2>{e(p['realisation'][0])}</h2></div><div class="pj-texte">{rea}<p class="pj-eyebrow pj-tech-titre">Technologies</p><ul class="pj-tags">{tech}</ul></div></div></section>
  {medias}
  <section class="pj-bloc pj-fin"><div class="pj-wrap">
    <p class="pj-eyebrow">L'idée derrière le projet</p>
    <h2 class="pj-idee">{e(a)}<br>{e(b)}<br><em>{e(c)}</em></h2>
    <p class="pj-intro">{e(p['idee_txt'])}</p>
    <div class="cta center">{liens}<a class="btn ghost" href="/projet/{suivant['slug']}">Projet suivant : {e(nom_suiv)} →</a></div>
  </div></section>
</main>'''
    titre_page = f"{nom_simple} · Adiel Sanga"
    desc = f"{nom_simple} : {p['accroche']} {p['intro'][:140]}"
    return GABARIT.replace('{{TITRE}}', e(titre_page)).replace('{{DESC}}', e(desc)).replace('{{MAIN}}', corps)

GABARIT = '''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITRE}}</title>
<meta name="description" content="{{DESC}}">
<meta property="og:title" content="{{TITRE}}">
<meta property="og:description" content="{{DESC}}">
<meta property="og:image" content="/assets/adiel-sanga.jpg?v=3">
<script>try{const t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}catch(e){}</script>
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
  <script defer src="/_vercel/insights/script.js"></script>
</head>
<body class="page-projet">
<header class="nav">
  <a class="logo" href="/">Adiel Sanga</a>
  <nav><a href="/a-propos">À propos</a><a href="/experiences">Expériences</a><a href="/projets" aria-current="page">Projets</a><button type="button" class="theme" aria-label="Changer de thème"><svg class="soleil" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="lune" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button></nav>
</header>
{{MAIN}}
<footer class="pied">
  <div class="pied-cols">
    <div><h4>Explorer</h4><a href="/">Accueil</a><a href="/a-propos">À propos</a><a href="/experiences">Expériences</a><a href="/projets">Projets</a></div>
    <div><h4>Me retrouver</h4><a href="https://github.com/adiel-sml" target="_blank" rel="noopener">GitHub</a><a href="https://www.linkedin.com/in/adiel-sanga" target="_blank" rel="noopener">LinkedIn</a><a href="mailto:leolinsanga@gmail.com">E-mail</a><a href="https://opsvera.fr" target="_blank" rel="noopener">Opsvera</a></div>
  </div>
  <p>© <span id="annee">2026</span> Adiel Sanga</p>
</footer>
<script>document.getElementById('annee').textContent = new Date().getFullYear();</script>
<script>document.querySelector('.theme').addEventListener('click', () => {
  const sombre = matchMedia('(prefers-color-scheme: dark)').matches, actuel = document.documentElement.dataset.theme || (sombre ? 'dark' : 'light');
  const t = actuel === 'dark' ? 'light' : 'dark'; document.documentElement.dataset.theme = t; try { localStorage.setItem('theme', t); } catch (e) {}
});</script>
</body>
</html>
'''

COURT = {'flashdevis': "Devis dictés sur le chantier, signés sur le téléphone du client.", 'gowithme': "Colivraison entre l'Afrique et l'Europe, paiement séquestré et identité vérifiée.",
  'splitease': "Les comptes entre amis, avec le moins de remboursements possible.", 'doodle-video': "Plugin Claude Code qui produit seul des vidéos animées en 2D et en 3D.",
  'gaming-clips-factory': "Des streams gaming transformés automatiquement en clips verticaux sous-titrés.",
  'ca-joue': "Quinze jeux de soirée sur un seul téléphone, hors ligne.", 'lab-devops': "Terraform, Ansible, Kubernetes et Argo CD sur des VM locales."}
VIGNETTE = {'flashdevis': '/assets/apercus/flashdevis-1.webp', 'gowithme': '/assets/apercus/gowithme-1.webp', 'splitease': '/assets/apercus/splitease-1.webp',
  'doodle-video': '/assets/videos/ep74.jpg', 'ca-joue': '/assets/apercus/cajoue-1.webp', 'lab-devops': None, 'gaming-clips-factory': '/assets/apercus/gcf-1.webp'}
VIDE = {'lab-devops': 'IaC<br>K8s<br>GitOps', 'gaming-clips-factory': '9:16<br>Clips<br>Auto'}

def liste():
    lignes = ''
    for i, p in enumerate(P):
        v = VIGNETTE[p['slug']]
        img = f'<img src="{v}" alt="" loading="lazy" width="540" height="1169">' if v else f'<span class="pj-vide">{VIDE[p["slug"]]}</span>'
        lignes += (f'<li><a href="/projet/{p['slug']}"><span class="pj-num">{i + 1:02d}</span><span class="pj-ligne-txt"><span class="pj-eyebrow">{e(p['categorie'])}</span>'
                   f'<span class="pj-ligne-titre">{e(NOMS[p['slug']])}</span><span class="pj-ligne-desc">{e(COURT[p['slug']])}</span><span class="pj-ligne-voir">Voir le projet →</span></span><span class="pj-vignette">{img}</span></a></li>')
    corps = f'''<main class="pj">
  <section class="pj-hero"><div class="pj-wrap">
    <p class="pj-eyebrow">Side projects</p>
    <h1 class="pj-titre pj-titre-liste">Ce que je<br><em>construis.</em></h1>
    <p class="pj-intro">Des applications que je conçois, développe et mets en production de bout en bout : produit, code, infrastructure et livraison.</p>
  </div></section>
  <section class="pj-bloc pj-bloc-liste"><div class="pj-wrap"><ol class="pj-liste">{lignes}</ol></div></section>
  <section class="pj-bloc bande pj-fin"><div class="pj-wrap">
    <p class="pj-eyebrow">On discute ?</p>
    <h2 class="pj-idee">Un poste, une mission,<br><em>un projet à lancer.</em></h2>
    <p class="pj-intro">Applications web et mobiles, API, CI/CD, conteneurs et supervision. Mobilité France entière.</p>
    <div class="cta center"><a href="mailto:leolinsanga@gmail.com" class="btn">leolinsanga@gmail.com</a><a href="https://github.com/adiel-sml" class="btn ghost" target="_blank" rel="noopener">GitHub</a><a href="https://www.linkedin.com/in/adiel-sanga" class="btn ghost" target="_blank" rel="noopener">LinkedIn</a></div>
  </div></section>
</main>'''
    desc = "Side projects d'Adiel Sanga : " + ', '.join(NOMS[p['slug']] for p in P) + '.'
    return GABARIT.replace('{{TITRE}}', 'Projets · Adiel Sanga').replace('{{DESC}}', e(desc)).replace('{{MAIN}}', corps)

if __name__ == '__main__':
    (RACINE / 'projets.html').write_text(liste(), encoding='utf-8'); print('projets.html')
    for i, p in enumerate(P):
        (RACINE / 'projet' / f"{p['slug']}.html").write_text(page(p, P[(i + 1) % len(P)]), encoding='utf-8')
        print('projet/' + p['slug'] + '.html')
