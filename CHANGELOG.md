# Journal des versions

Les versions sont suivies **par classe**, chacune évoluant à son rythme.
Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).

Rubriques employées : *Ajouté*, *Modifié*, *Corrigé*, *Préservé* (défauts amont
laissés intacts et consignés), *Connu* (limitations non résolues).

---

## a.4 (en cours) — 19 septembre 2026

**Chantier ouvert le 19/09/2026**, le jour de la publication de la a.3, sur la
branche `version-a.4`.

#### Modifié

- `compiler.bat` et `fenetre_compilation.py` : étiquette de version `a.4`.

#### Ajouté — manuel HAREC, partie III, liminaires et formulaire (23/12/2026)

- Deux examens blancs au format de l'examen (2 × 20 questions chacun,
  barème +1 / 0), corrigés commentés, formulaire, avant-propos et mode
  d'emploi de l'examen. 80 questions écrites pour l'ouvrage.
- `harec/examens.py` : source unique des questions, des grilles et des
  corrigés ; `--verifier` contrôle que les fichiers produits la suivent.
- Moteur inchangé. Livre complet pas encore recompilé.

#### Ajouté — `build_book.py` v0.41, choix du catalogue de questions (22/12/2026)

- L'amont livre désormais deux éditions du catalogue (3b et 4). Le script
  s'arrête (rc=2) si l'instantané en contient plusieurs sans choix ;
  `--catalogue 3b|4` choisit, textes et métadonnées ensemble.
- En 4ᵉ édition, une réponse réduite à une grandeur siunitx reste en ligne.
- Neutre pour la a.4, qui reste en 3ᵉ édition (décision de Pierre, feuille
  nº 17) : arbres N, E, A, NEA, SWL, CA, CIR 1, CIR 2, HAREC et A allemand
  identiques à la v0.40, par génération sans compilation.

#### Corrigé — E et A, sigles allemands dans quatre dessins d'émetteurs (13/12/2026)

- E/914 (ALC, section `alc`) : « NF » devient « BF », « Balance- /
  modulateur » devient « Modulateur / équilibré ».
- A/759 et A/500 (fork neuf) : `f_\mathrm{OSZ}` devient `f_\mathrm{OSC}`,
  graphie que le texte de `modulatoren` employait déjà.
- A/155 (fork neuf, `fm_3`) : « NF/BB » devient « BF ».
- Relevé en préparant le chapitre II.5 du manuel HAREC. `sonde_dessins.py`
  ne connaît ni « NF » ni « OSZ » : il rendait 0 avant comme après.
  Livres E et A non recompilés.

#### Corrigé — E et A, abréviations « ZF » et « NF » dans les synoptiques de récepteurs (12/12/2026)

- Les synoptiques de récepteurs gardaient « ZF » (*Zwischenfrequenz*) et
  « NF » (*Niederfrequenz*) pour FI et BF, **y compris ceux déjà forkés**
  (1055 en A et E, 810 en A). Relevé en rédigeant le chapitre II.4 du
  HAREC ; décision de Pierre : corriger les forks.
- « ZF » devient « FI », « NF » devient « BF » (« 1.ZF », « 2.ZF » : « FI 1 »,
  « FI 2 ») : dessins **803** (E), **913** (A, E), **838** (A, E), **839** (E),
  **1055** (A, E), **810** (A), **142** (A). Sept forks neufs, enregistrés au
  manifeste ; 24 substitutions comptées, arrêt si l'une ne trouvait rien.
- Dessin **808** (A, `spiegelfrequenzen`) : « Filtert $f_\text{e2}$ raus »
  était traduit « Filtre $f_\text{e2}$ », ce qui dit l'inverse. Devient
  « Élimine $f_\text{e2}$ ».
- **Laissés tels quels :** les indices $f_\text{ZF}$ des dessins 806, 807 et
  808 (A), parce que le texte de `spiegelfrequenzen` emploie cette notation
  dans ses formules, verbatim de l'amont. Le HAREC en porte des copies en
  $f_\text{FI}$ (`harec/dessins/9806.tex`, `9808.tex`).
- `verifier_amont.py` rc=0 (682 éléments), `sonde_dessins.py` rc=0, **qui
  rendait déjà 0 avant** : sa liste ne connaît ni « ZF » ni « NF ». Dessins
  913, 810, 1055, 838, 839, 142 composés sans erreur dans le document réduit
  HAREC ; 803 non composé seul (même modification que 838 et 839).
- **Livres E, A et NEA non recompilés.**

#### Corrigé — A, abréviation allemande « OW » dans deux dessins forkés (28/11/2026)

- Dessins **868** (`unerwuenschte_aussendungen_3`) et **869**
  (`nicht_sinus_signale`), forkés le 15/08/2026 : les étiquettes gardaient
  « OW » (*Oberwelle*) et « Harm. ». Remplacées par « HS » (harmonique
  supérieure, féminin comme dans le texte du livre A) et « harm. *n* » ;
  légende du 868 alignée (« (HS), harmoniques (harm.) »). Relevé en
  rédigeant le HAREC.
- Dessins compilés seuls sans erreur ; `verifier_traduction.py` rc=0 sur
  la section, `verifier_amont.py` rc=0 (675 éléments), `sonde_dessins.py`
  rc=0 — **qui rendait déjà 0 avant** : sa liste ne connaît pas « OW ».
- **Livre A et NEA non recompilés.**

#### Corrigé — E et N, « OW » et indice `f_T` dans trois dessins forkés (28/11/2026)

- Dessin **1008** (E, `unerwuenschte_aussendungen_2`, repris par le HAREC
  en I.3) : « Harmoniques (OW) » et « 1. OW » à « 4. OW » deviennent
  « Harmoniques supérieures (HS) » et « HS 1 » à « HS 4 », comme dans le
  868 de A ; légende de la section alignée.
- Dessins **743** (N et E, fichiers identiques) et **1056** (E) : la
  porteuse notée `f_T` (*Träger*) devient `f_p`, notation de A
  (`am_2`) et du HAREC. 8 occurrences, aucun texte n'y renvoyait.
- Dessins compilés seuls sans erreur ; `verifier_traduction.py` rc=0 sur
  E/`unerwuenschte_aussendungen_2`, `verifier_amont.py` rc=0 (675),
  `sonde_dessins.py` rc=0. Plus aucun « OW » ni `f_T` dans les dessins
  forkés. **Livres N, E, NEA et HAREC non recompilés.**

#### Corrigé — A et E, abréviation « NA » (05/12/2026)

- Dessins **868** (A) et **1008** (E) : « NA » (*Nebenaussendungen*)
  devient « **EP** », les légendes disant déjà « émissions parasites » ;
  légendes de `unerwuenschte_aussendungen_3` (A) et
  `unerwuenschte_aussendungen_2` (E) alignées. Dessins compilés seuls sans
  erreur ; `verifier_traduction.py` rc=0 sur les deux sections,
  `verifier_amont.py` rc=0 (675), `sonde_dessins.py` rc=0. **Livres non
  recompilés.**

#### Corrigé — N, carte des Régions de l'UIT illisible en noir et blanc (05/12/2026)

- Dessin **658** (N, `itu_regionen`, repris par le HAREC en I.1, fig. 1.2) :
  en gris, le rouge de la Région 1 et le vert de la Région 2 donnaient
  presque la même teinte (luminance 118 contre 104 sur 255). Le vert de la
  Région 2 et de son étiquette passe à `DARCgreen!60!black` (luminance 62) :
  la carte reste en couleur dans N, et les trois Régions se séparent en gris
  (62 · 118 · 181). Relevé par Pierre sur l'épreuve du HAREC.
- Compilé seul en couleur (classe de E) et en gris (classe du HAREC), puis
  dans sa mise en page HAREC : 0 erreur, teintes distinctes à l'œil.
  `verifier_amont.py` rc=0, `sonde_dessins.py` rc=0. **Livres N, NEA et
  HAREC non recompilés.**

#### Connu — défauts voisins encore présents (28/11/2026)

- Relevés le 05/12/2026 en rédigeant le HAREC (II.3) : « A » (*Ausgang*,
  sortie) dans les dessins **amont** 136, 140 et 1091 (A) ; « NF » et « ZF »
  dans le dessin **amont** 141 (A) ; « NF » dans le dessin **forké** 153
  (A) ; un « 0 » égaré dans le dessin forké 45 (A), invisible, signalé au
  journal comme caractère manquant de la *nullfont*.
- `U_\text{NF}` dans les dessins **amont** 827 et 910 (E, non forkés) ;
  `\Delta f_{\textrm{T}}` dans le **texte** de E/`fm_2` (règle de Carson).

#### Corrigé — N, encart « Écoute libre, mais secret des correspondances » (30/10/2026)

- `fernmeldegeheimnis_abhoerverbot` : l'exclusion des bandes d'amateur,
  de la radiodiffusion, des installations L33-3 et de la CB était rattachée
  à l'art. R. 226-3 du code pénal ; elle relève de l'**annexe II** de
  l'arrêté du 4 juillet 2012, donc de l'**art. R226-7** (acquisition ou
  détention). Retiré aussi « depuis 1990, l'écoute est libre et la détention
  d'un récepteur n'est soumise à aucune déclaration », dont aucune source n'a
  été retrouvée. Textes relus sur Légifrance le même jour (décision de
  Pierre). `verifier_traduction.py` rc=0. **N et NEA non recompilés.**

#### Ajouté — manuel HAREC A5 noir et blanc, outillage (22/10/2026)

- Feuille d'arbitrage nº 13, validée par Pierre. `harec/PROGRAMME.md` et
  `harec/programme.json` : programme en vigueur (arrêté du 21/09/2000 modifié
  le 02/03/2021, lu sur Légifrance) et table rubrique → sections NEA.
  **Barème depuis 2021 : +1 / 0, plus de point négatif.** Épreuve de
  réglementation à moitié technique (brouillages, décibels, antennes, lignes).
- `build_book.py` **v0.38** : `--format a5` (une colonne, notes de marge dans
  le corps, leurs figures bornées à 0,6 de la largeur), `--nb` (xcolor
  `gray`), `--edition HAREC` (répertoire `harec/`). Neutralité prouvée par
  génération sans compilation sur 9 éditions : 0 écart hors horodatage du
  dessin 202.
- Document réduit A5 nb (1 section, hors dépôt) : 10 pages, 0 erreur,
  0 débordement, **0 pixel coloré** (la même source sans `--nb` : jusqu'à
  168 685), folio à 6,6 mm du bord fini.

#### Connu — HAREC A5

- Page de titre non adaptée à l'A5 : texte du pied sous le bandeau, sous-titre
  coupé « HA-REC ».
- En gris, des couleurs claires deviennent trop pâles (étiquette « U »,
  emphase des encadrés « Approfondissement ») et le fond de ces encadrés
  fonce : palette noir et blanc à régler.

#### Corrigé — E, schémas de réseaux de résistances superposés (21/10/2026)

- Relevé par Pierre en 20 × 24 (p. 108-109), présent aussi en A4 et dans
  l'amont : questions ED114, ED115, ED116 et fig. « Étape 0 » de
  `reihe_parallel_widerstandsnetz_1`. Dessins 306, 395, 396 et 1141 forkés :
  composants réduits à `bipoles/length=0.7cm`, boucle supérieure à 3 unités,
  montage inchangé. Document réduit 20 × 24 : 0 erreur, plus aucun
  chevauchement. `docs/defauts-amont.md` § 30. **E et NEA non recompilés.**
- Fig. « Étapes 1 à 3 » (816, 817, 818) forkées à leur tour, **décision de
  Pierre** : mêmes composants réduits que l'étape 0, géométrie amont
  inchangée, pour une série homogène (les quatre au même facteur, 0,573).
  E : 73 → **80** dessins forkés.

#### Ajouté — livret « Corrigés de la classe A », outillage (21/10/2026)

- Feuille d'arbitrage nº 12, option D (livret séparé). Les « Lösungshinweise »
  de l'amont (`contents/solutions/`), affichés sur le site et absents du livre
  allemand : **281** pour les questions du livre A. **Aucun traduit à ce jour.**
- Instantané amont basculé de `48e18bf4` à `0d034a09` : `diff -r` = les
  9 corrigés neufs annoncés par l'API, 4 277 blobs identiques à l'arbre amont,
  0 nom corrompu. L'ancien est conservé sous `50ohm-contents-dl-48e18bf4`.
- `build_book.py` v0.37 : édition `CA`. Ordre et numéros du livre A, question
  complète puis corrigé, étiquettes de figure suffixées au numéro de question,
  index des numéros, « *n* corrigés sur *m* » en page de titre. En français,
  seuls les corrigés traduits ; arrêt fatal sur corrigé hors manifeste, sans
  original amont ou dont la question n'est plus appelée. **Neutralité prouvée**
  par génération sans compilation : arbres N, E, A, NEA, SWL, CIR 1 et CIR 2
  identiques à la v0.36. Prototype allemand généré (281 corrigés, 70 sections),
  **jamais compilé**.
- `verifier_amont.py` v0.4 : type `corriges` (`traductions/A/solutions/`,
  `solutions-manifest.json`), essayé dans les quatre cas (non suivi, suivi,
  dérive, introuvable).
- `veille.py` v0.2 : les corrigés du livret A sortent du R0 (R1 traduits, R2 à
  traduire) ; ligne d'information « *n* traduits sur *m* ».
- **Document réduit** (six corrigés, voie française, 20 × 24 marge) : 18 pages,
  0 erreur, 0 question ni figure coupée, 0 `??`, numéros de chapitre et de
  section identiques au livre A du 27/09. Il a corrigé deux défauts du livret :
  l'index pointe sur l'énoncé (`DARCq@debut@…`) et non sur une étiquette
  posée avant la boîte, restée une page trop tôt (AF201) ; et
  `verifier_figures.py` v0.2 connaît le livre `CA` (il rendait `rc=2`).
- **Trois unités non déclarées par l'amont** dans six corrigés : `\Ohm`,
  `\decibelmilliwatt`, `\dezibel` (`docs/defauts-amont.md` § 27). Déclarées
  dans le bloc d'unités commun, comme `\dBc` (décision de Pierre). Seule la
  classe des sept autres éditions change, de ces quatre lignes.
- **Prototype compilé le 21/10/2026** (allemand, 20 × 24 marge, 281 corrigés,
  6 min 53 s) : **278 pages**, contre 130 à 170 estimées — l'estimation
  sous-comptait la place des questions ; environ une page par corrigé, 9 pages
  blanches seulement. Contrôles : 0 erreur, 0 `??`, 0 question coupée,
  0 figure coupée sur 14, 0 note de marge rétrogradée, 171 295 chaînes sur
  475 704. **278 n'est pas un multiple de 4** (pour l'imprimeur : +2 pages
  Notes). Compressé en `/ebook` : 1,5 Mo.
- `fix_latex()` : trois règles pour les calculs passés à `\qty` et `\num`
  dans les corrigés (`docs/defauts-amont.md` § 28) — 14 expressions fatales
  et 1 silencieuse (AI306, « 10:1 » non imprimé), relevées toutes ensemble
  par composition une à une des 685 expressions des corrigés. Neutralité
  prouvée sur les huit arbres (sept éditions et A allemand).
  La règle d'AI306 est postérieure au prototype compilé, qui porte encore
  « mit einem -Tastkopf » ; vérifiée par composition isolée.
- `verifier_traduction.py` v0.2 : option `--corriges` ; `--tout` couvre aussi
  les corrigés. Sections inchangées (412 éléments, même verdict qu'en v0.1).
- Livret : les intertitres des corrigés (« Gegeben », « Lösungsweg ») sortent
  en `\minisec` au lieu de sous-sections numérotées inscrites au sommaire
  (47 entrées parasites sur le prototype).
- `fenetre_compilation.py` v0.6 : case « Corrigés A » (édition `CA`,
  `--translations traductions/A`, étiquette a.4, ni pièce liminaire ni
  couverture, `verifier_figures.py` lancé). Commande vérifiée par script en A4
  et en 20 × 24 marge ; la fenêtre elle-même n'a pas été ouverte.
- **Tranche 1 traduite** (chapitre 2, 21 corrigés, ~1 400 mots), en attente de
  relecture par Pierre : `verifier_traduction.py` 21/21 conformes, manifeste
  enregistré (`verifier_amont.py` : 666 éléments, 0 dérive), document réduit
  compilé (22 pages, 0 erreur, 0 `??`, 0 question coupée). Défauts amont
  relevés : `docs/defauts-amont.md` § 29. Deux corrigés de fond, décision de
  Pierre du 21/10/2026 : AB503 « Résistance » (l'amont écrit *Strom*), AI105
  échauffement « proportionnel au carré de l'intensité » (l'amont : à
  l'intensité).

#### Modifié — le CIR devient CIR 1, le BIR devient CIR 2 (11/10/2026)

- Décision de Pierre. `build_book.py` : éditions `CIR1` (répertoire `cir/`)
  et `CIR2` (répertoire `bir/`) ; les codes `CIR` et `BIR` ne sont plus
  acceptés. Titre « Certificat d'Initiation / à la Radio — 1 » (ou 2),
  filigrane de quatre caractères empilés (C/I/R/1, C/I/R/2) — **pile à
  vérifier sur épreuve**, surtout en 20 × 24.
- `fenetre_compilation.py` v0.4 : cases « CIR 1 » et « CIR 2 ». Sorties
  `build-CIR1-…`, `livre-CIR2-…`, `corrige-CIR2.txt`.
- Textes imprimés du CIR 2 (sections, questions RE2210, RE2301, RE2310,
  fiches, livre du formateur, référentiel), documents d'accompagnement
  (`BIRdoc.cls`, `composer.py`, D7, D8), export Moodle et mode d'emploi :
  « BIR » → « CIR 2 », « Brevet d'Initiation à la Radio » → « Certificat
  d'Initiation à la Radio 2 ».
- Inchangés : répertoires `bir/` et `cir/`, idents `bir_*` et `cir_*`,
  macros `\BIR…`, champ `"class": "BIR"` des catalogues.
- Exercice de Morse de la séance 12 (fiche élève, livre du formateur) :
  « BIR » → « CIR2 » (décision de Pierre).
- « CIR 2 » et « Radio 2 » **insécables** (décision de Pierre) : U+00A0 dans
  le Markdown et le JSON (un `~` y serait imprimé en tilde), `~` dans les
  `.tex` ; blocs de code laissés en espace ordinaire. Prouvé par document
  réduit à coupure forcée (l'espace ordinaire coupe, l'insécable tient) ;
  `composer.py` : référentiel, formateur, fiches élève, mode d'emploi,
  0 caractère manquant, 0 débordement.
- Neutralité vérifiée par génération sans compilation : arbres CIR1 et
  CIR2 identiques à ceux de CIR et BIR hors page de titre et texte renommé ;
  corrigés identiques. **Rien compilé.**

#### Ajouté — édition BIR, Brevet d'Initiation à la Radio (30/09/2026)

Ouvrage français autonome pour collégiens et lycéens, adapté des contenus
amont et non traduit. Dossier `bir/` : plan en 24 séances de 1 h 30,
référentiel, et la séance pilote nº 8 (chapitre du manuel, page du formateur,
fiches d'activité, dix questions neuves).

- **`build_book.py` v0.34** — `--edition BIR` : sommaire, sections et
  questions lus dans `bir/` ; dessins francisés des livres de classe repris ;
  chapitres numérotés par séance ; réponses mélangées avec corrigé
  (`corrige-BIR.txt`) ; page de titre propre ; encart `<france>` refusé.
- Page de titre arrêtée sur épreuve : « Brevet d'Initiation à la Radio » sur
  deux lignes, « Manuel de l'élève » en sous-titre, BIR empilé dans le
  bandeau.
- Pour le BIR seul, une ligne vide est rétablie avant une figure de marge :
  le moteur amont fondait en un seul les paragraphes qui l'entourent.
- `fenetre_compilation.py` : édition BIR, sans pièces liminaires, étiquette
  de version `0.1` proposée d'office.
- `bir/exporter_moodle.py` : export de la banque de questions au format
  GIFT, pour un examen en ligne sous Moodle ou éléa. Import non essayé.
- Les sept éditions existantes ne changent pas (arbres N et SWL comparés).

#### Ajouté — BIR, premier jet complet (30/09/2026)

- **Manuel de l'élève** : les 23 chapitres (séances 1 à 23 ; la séance 24
  est l'examen), 87 sections, figures reprises des livres de classe.
- **Livre du formateur** : une page par séance, 1 à 24.
- **Fiches d'activité** : élève et encadrant, séances 1 à 23, avec les
  savoir-faire à valider dans le livret.
- **Banque de questions** : 230 questions, dix par séance ; export GIFT
  régénéré.
- **`bir/MODE-EMPLOI.md`** : récupérer les fichiers, les modifier,
  recompiler le manuel, régénérer la banque Moodle.
- `bir/SOURCES.md` : section amont de chaque section du BIR, et état de
  chaque affirmation réglementaire (reprise d'un encart du livre N, ou
  écrite de mémoire et à vérifier).
- Réponses purement numériques écrites en texte (« 1,5 V ») : composées en
  formule centrée par le moteur amont, elles triplaient la hauteur des
  questions.

*Connu :* premier jet, jamais compilé en PDF ; plusieurs points
réglementaires à relire à la source (`bir/PLAN.md`, § 5).

#### Corrigé — SWL : 60 questions sur 71 en allemand (30/09/2026)

Relevé par Pierre. Soixante des 71 questions du cursus SWL sont des questions
de la classe N, traduites dans `traductions/N/questions.json` et nulle part
ailleurs ; le lanceur ne passait au SWL que `traductions/SWL`, qui ne porte
que les 11 questions propres au cursus. Les 60 autres sortaient telles que le
catalogue allemand les donne — **dans la release a.3 comme dans le SWL a.4 du
27/09**. Le journal l'annonçait : « 11 questions traduites ».

- **`build_book.py` v0.33** — option `--questions-from <répertoire>`,
  répétable : seul son `questions.json` est repris, ni sections, ni titres,
  ni dessins. Les répertoires `--translations` gardent la priorité.
- **`build_book.py` v0.33** — garde-fou : en `--lang fr`, toute question sans
  énoncé français arrête le script avant la compilation (rc=1, numéros
  listés). Fatal et non simple message : le message existait déjà.
- `fenetre_compilation.py` : le SWL reçoit `--questions-from traductions/N`.
- Prouvé sans compiler : 71 questions traduites ; les 30 sections générées
  sont identiques à celles du 27/09 hors texte des questions ; les 15 dessins
  appelés sont identiques. SWL seul : refusé, 60 questions listées. N, E, A,
  NEA : acceptés, et l'arbre N est identique à celui du 27/09.
- N, E et A audités : aucun énoncé non traduit (571 · 462 · 717 questions).
  Les réponses laissées au catalogue amont sont des valeurs, des sigles ou
  l'alphabet d'épellation.

#### Corrigé — chapeaux de chapitre en allemand : SWL 10, NEA 3 (30/09/2026)

Trouvé en relisant le texte extrait du SWL recompilé. Un chapeau s'indexe
dans `titles.json` par son texte allemand, au caractère près : la rubrique
était vide pour le SWL, et les sommaires combinés formulent trois chapeaux
autrement que ceux de N, E et A. Défaut présent dans la release a.3.

- `traductions/SWL/titles.json` : les 10 chapeaux.
- `traductions/N/titles.json` : 5 chapeaux des sommaires NE et NEA.
- `build_book.py` v0.33 : le garde-fou s'étend aux titres de chapitre, aux
  chapeaux et aux titres de section. Testé dans les deux sens.

SWL recompilé le 30/09 (questions) : 68 pages, 0 question ni figure coupée,
0 « ?? ».

*Connu :* le SWL et le NEA sont à recompiler pour les chapeaux. N, E et A ne
sont pas touchés.

---

## a.3 — 19 septembre 2026

**Publiée le 19/09/2026** : tag `a.3`, release « Version a.3 », cinq PDF
(NEA A4 818 p. ; N 318, E 276, A 482, SWL 68 en 20 × 24 marge).
<https://github.com/DrPLG/50ohm-fr/releases/tag/a.3>

**Chantier ouvert le 20/08/2026 : refonte amont du chapitre DSP.**

### 19 septembre 2026 — questions trop hautes, livres de la release recompilés

#### Corrigé — `build_book.py` v0.31 puis v0.32 : questions plus hautes que la page

En 20 × 24 marge, **AD406, AD416 et AD502** (classe A, réponses en image)
laissaient chacune une page presque blanche : un fragment de cadre vide en
haut, la question entière à la page suivante. La question dépassait
`\textheight`, et son contenu insécable ne pouvait pas se répartir.

- **v0.31** : `\QuestionMD` compose la question dans une boîte, la mesure, et
  la réduit à la hauteur du bloc de texte si elle ne tient pas. Sinon, la
  boîte est jetée et la question composée par le code d'origine.
- **v0.32** : la v0.31 composait **toutes** les questions deux fois. À la
  1re passe, sans cache d'images, chaque dessin de réponse créait ses
  chaînes deux fois, et le **NEA A4 a échoué** : « TeX capacity exceeded
  [number of strings=475704] », p. 655. Mesuré sur un extrait de la partie A
  du NEA, une passe : v0.30 **359 317** chaînes, v0.31 **418 037**,
  v0.32 **359 362**. La mesure n'est plus faite que pour une question
  **coupée à la passe précédente** (labels de contrôle sur deux pages), ou
  **déjà réduite** (marque `\DARCqReduite` écrite dans le `.aux`, sans
  laquelle la réduction oscillerait d'une passe à l'autre).

*Neutralité :* un livre sans question coupée est composé exactement comme en
v0.30. **E** : identique au pixel à sa référence du 17/09, hormis la date de
la page de titre. **N** : identique au pixel à la v0.31, elle-même identique
à la v0.30 hormis la date. **SWL** : identique au pixel en v0.31.
Seul **A en 20 × 24** a des questions réduites : AD406, AD416, AD502.

#### Corrigé — N, `betriebliche_abkuerzungen`

La ligne « K » du tableau récapitulatif portait encore l'aide-mémoire
allemand « *K*ommen ». Réduite à « Invitation à émettre ».

#### Modifié — SWL : avant-propos et remerciements

Le cursus SWL reçoit les deux pièces liminaires, comme les livres de classe
(décision de Pierre). **64 → 68 pages** en 20 × 24 marge.

#### Livres recompilés en v0.32

| livre | format | pages | « ?? » | notes rétrogradées |
| --- | --- | ---: | ---: | ---: |
| N | 20 × 24 marge | 318 | 0 | 1 |
| E | 20 × 24 marge | 274 (+ 2 pages Notes = 276) | 1 | 1 |
| A | 20 × 24 marge | 482 | 1 | 5 |
| NEA | A4 | **818** | **2** | 5 |
| SWL | 20 × 24 marge | 68 | 0 réelle | 1 |

Tous : 0 question coupée, 0 figure séparée de sa légende, 0 erreur fatale.
Le NEA passe de 816 à 818 pages : ses sources ont changé depuis sa dernière
compilation A4 (09/09) ; la part de chaque changement n'a pas été mesurée.
Les deux « ?? » du NEA (`e_ssb_am_modulation`, `a_zeppelinantenn`) étaient
déduits ; ils sont désormais **mesurés**.

### 18 septembre 2026 — la fenêtre de compilation prépare l'impression

#### Ajouté — `fenetre_compilation.py` v0.3

Trois options, demandées par Pierre après la mise en impression de E à la
main la veille :

- **compléter à un multiple de 4 pages** : pages « Notes » (0 à 3) composées
  dans la sortie avec la classe du livre, fusionnées en
  `book-<ÉD>-complet.pdf` (/prepress) sans recompiler. La compression repart
  des sources, pour ne pas recompresser les images deux fois ;
- **PDF intérieur pour l'imprimeur** (`-IMPRESSION`, /prepress), avec en
  option le **fond perdu de 3 mm** : généralisation de
  `impression/fondperdu-E.tex` à tout format ;
- **reliure de la couverture** en boutons radio : dos carré collé ou
  couverture rigide. En rigide sans dos imposé, un avertissement demande
  l'épaisseur à l'imprimeur.

**Essais de bout en bout**, livre non recompilé :

- **E, 20 × 24 marge, rigide** : **0 pixel différent** avec les fichiers faits
  à la main le 17/09 — pages Notes, livre complété, intérieur avec fond perdu
  (5 pages comparées à 254 dpi), couverture épreuve et impression ;
- **N, A4** : feuille de 216 × 303 mm, fond perdu de la page de titre sans
  blanc, avertissement « 262 pages : pas un multiple de 4 ». Fichiers d'essai
  supprimés, N étant périmé.
- Cas de trois pages ajoutées à partir d'une page paire : pas de page blanche
  parasite (`open=any`), lignes du bon côté de la marge.

#### Corrigé — deux encarts de N, vérifiés à la source avant la release a.3

Les points « à vérifier avant publication » ont été lus à la source :
taxe de 46 € (loi n° 2018-1317, communiqué ANFR), décret n° 67-1171
(art. 1), arrêté du 23 avril 2012 (art. 2 et 3), décret n° 2014-1621 —
**confirmés**. Deux retouches, décidées par Pierre :

- `funkamateur` : l'arrêté de 2012 « a supprimé l'épreuve de télégraphie et
  unifié les certificats » → « a institué un certificat d'opérateur unique,
  dont l'examen ne comporte plus que deux épreuves, réglementation et
  technique » : c'est ce que dit son art. 2 ;
- `gebuehren_beitraege` : examen et certificat « gratuits **depuis 2021** » →
  « gratuits ». Aucune base officielle trouvée pour la date (l'art. 64 de la
  loi n° 2020-1721, souvent cité, ne parle pas des radioamateurs).

`verifier_traduction.py` : 0 écart. N non recompilé.

### 17 septembre 2026 — quatrième resynchronisation, relectures du livre N

#### Modifié — resynchronisation `04cc9316` → `48e18bf4` (7 commits, classe A seule)

`diff` des deux instantanés : **exactement les 7 fichiers annoncés par l'API**,
0 nom corrompu, 911 dessins, 410 sections. N, E et SWL ne sont pas touchés.

- `A/mehrwegeausbreitung` retraduite : l'amont **retire lui-même la référence
  morte `a_mehrwegeausbreitung_ionosphäre`** (remplacée par un `%TODO`, repris
  verbatim), allonge la légende du dessin 1064 et retouche trois tournures.
  Quatrième défaut que l'amont corrige seul. **A attendu à 1 `??`, NEA à 2**,
  à mesurer à la prochaine compilation.
- `A/antennenformen_3` (*Halbwellenantenne*) et `A/modulatoren` (article) :
  corrections de l'allemand seul, français déjà juste — réenregistrées.
- `solutions/AF307` et trois diapositives : hors livre.
- Générateur (`f2994275` → `28cf1143`) : `renderer/morse.py` déjà évalué le
  26/08 ; le reste sert le site web. Sans effet.

Manifeste : **645 éléments, 0 dérive**.

#### Ajouté — feuille d'arbitrage nº 10

Relectures du **livre N** : Jérôme (ch. 3 à 14, J25-J59) et une seconde relecture (ch. 1 à
8, ~120 annotations sur 88 pages, crayon iPad aplati en calque image). Constat
principal : les deux lisent l'ouvrage comme un manuel de la licence
**française** — question de positionnement laissée ouverte par Pierre.

#### Corrigé — livre N (sources seulement, N non recompilé)

- **Tableau des préfixes spéciaux imprimé deux fois** (p. 75-76) : conservé
  dans `besondere_anlaesse`, réduit à une phrase de renvoi dans
  `rufzeichenzusaetze`. Défaut de notre fait.
  La phrase « réattribués d'une année sur l'autre », absente de l'art. 7 de
  l'arrêté du 21/09/2000, est alignée sur le texte : « Les indicatifs
  spéciaux sont réattribuables. » Vérifié à la source par Pierre.
- **Dessin 630 forké** : *Netzwerk* → « Réseau », *CAT-/Digimode-Interface* →
  « Interface CAT / digimode ». Inventorié au chantier nº 3
  (`ANALYSE-DESSINS.md` l. 95), jamais forké : `sonde_dessins.py` ne voit que
  les forks. Compilé isolément, vérifié au rendu.
- **Mnémotechniques allemands** (J27, J35, P05) : HV, OE, QRV, QRM, QRO, QSB,
  K — remplacés par un équivalent français ou anglais, ou retirés.
- **Retouches de langue** (J03, J51, P12) : 8 sections.

`verifier_traduction.py` : 12 sections, 0 écart.

#### Ajouté — impression de E en couverture rigide

Livre E en 20 × 24 marge 52 mm (274 p., v0.30), mis aux exigences de
l'imprimeur **sans recompiler** :

- **multiple de 4 pages** : deux pages « Notes » (p. 275-276), composées avec
  la classe du livre — `impression/notes-E.tex` — puis fusionnées au PDF ;
- **fond perdu de 3 mm** (fichier de 206 × 246 mm) : `impression/fondperdu-E.tex`
  pose chaque page à l'échelle 1 et prolonge les aplats de la page de titre,
  seule à toucher le bord ; TrimBox et BleedBox déclarées. Contrôle au pixel
  à 254 dpi : aucun contenu déplacé.
- *Connu :* les folios sont à 4,2 mm de la coupe, pour 5 mm demandés —
  accepté.

#### Modifié — `couverture.tex` : `\Reliure{souple|rigide}`

En rigide : plats de format + 5 mm, rabat de 15 mm, dos sans filets et bleu
élargi de 2 mm par côté (tolérance de ±10 % annoncée sur le dos). **Dos de E
imposé à 17 mm** (276 p., reliure collée). Le dos imposé porte désormais sa
reliure, et un avertissement signale une pagination qui n'est pas un multiple
de 4. Fichier produit : **457 × 275 mm**, conforme au devis.
**Mode souple neutre : 0 pixel différent** sur l'épreuve et le fichier
d'impression.

### 16 septembre 2026 — fenêtre de compilation, page de titre 20 × 24, couverture

#### Ajouté — `fenetre_compilation.py` v0.2

Lanceur Tkinter : tome (les sept éditions), format, langue, version, pièces
liminaires ; purge, `build_book.py`, contrôles du § 4, compression. Il couvre
ce que `compiler.bat` ne sait pas faire — NEA et SWL, qui exigent de répéter
`--translations`. Une compilation du livre demande une confirmation
récapitulative, avec la durée attendue.

Les deux vérificateurs tournent aussi sur une sortie au nom non canonique
(`build-NEA-20x24-marge`), par une jonction temporaire. **La v0.1 les sautait,
et c'est ainsi qu'est passé le premier constat ci-dessous.**

#### Ajouté — `couverture.tex`, versé au dépôt

Le gabarit dos carré collé du 20/08, jusque-là dans `Fichierstravail/`, est
appelé par la fenêtre (case « couverture pour l'imprimeur » : épreuve et
fichier d'impression). Nouveautés : format en paramètre, pagination lue dans
le journal du livre réellement compilé, dos imposé appliqué seulement à la
pagination et au format pour lesquels l'imprimeur l'a donné, et **contrôle de
superposition calculé par LaTeX** à partir des boîtes des nœuds.

- **Neutralité :** en A4, N (258 p.) et NEA (816 p.), épreuve et impression,
  rendu identique au pixel au gabarit d'origine.
- **Le contrôle sait dire non :** cinq fautes injectées, cinq alertes.
- **20 × 24 :** six éditions, épreuve et impression — **0 alerte, 0 ligne
  trop longue**. Paginations mesurées pour N (318), E (270) et NEA (1036) ;
  estimées pour A, NE et EA, jamais compilées dans ce format.
- **Dos du NEA en 20 × 24 : 56,2 mm** (1036 pages), calculé avec la main
  estimée de 1,206.
- Le SWL est refusé : sa 4e de couverture n'est pas rédigée.

#### Corrigé — `build_book.py` v0.30 : le filigrane empilé suit la hauteur

NEA en 20 × 24 : le A du filigrane tombait sur « Cours complet / Classes N,
E et A ». Défaut **de notre fait, introduit par la v0.29**, qui cotait le
corps du filigrane en largeur de papier et le titre en hauteur. Corps et
interligne de la pile = minimum des deux cotes.

- **A4 identique à l'octet** (NEA et N, rendus à 150 dpi, 0 pixel différent).
- **20 × 24 :** 9,8 mm d'air entre le A et le titre (−9 mm avant).
- Portée : NE, EA, NEA, SWL. N, E et A n'ont qu'une lettre.

#### Connu — NEA 20 × 24 (marge 52 mm), compilé le 16/09/2026

| | A4 | 20 × 24 marge |
| --- | ---: | ---: |
| pages | 816 | **1036** |
| notes de marge rétrogradées | 5 | **7** (685 et 621 pt, sous le nouveau seuil de 574,7) |
| questions séparées de leurs réponses | 0 | **3** — AD406, AD416, AD502 |
| figures séparées de leur légende | 0 | 0 (624 contrôlées) |
| lignes débordant dans la gouttière (> 7 mm) | 3 (tableau CEPT, connu) | 5 |

Les deux débordements neufs existaient en A4, plus petits : `fernmeldegeheimnis_abhoerverbot`
(19,7 → 31,0 pt, le mot composé *Telekommunikation-Digitale-Dienste-Datenschutz-Gesetz*)
et `widerstand_materialien` (9,4 → 20,8 pt). Aucun ne chevauche une note de
marge — vérifié sur les pages 225 et 1019.

### 4 septembre 2026 — troisième resynchronisation amont

**`bc8dfcd8` → `04cc9316`, 16 commits, 12 sections traduites en retard** —
8 en classe E, 3 en A, 1 en N. Le catalogue de questions n'a pas bougé :
aucune question gagnée, perdue ni déplacée. Le cursus SWL n'est pas touché.

Le piège du § 10 s'est présenté pour la troisième fois : `verifier_amont.py`
rendait `rc=0` sur 643 éléments pendant que l'amont avait 16 commits d'avance.
**Seul le contrôle réseau voit cette dérive** — le contrôle local ne compare
qu'à l'instantané téléchargé.

**Les trois classes recompilées en v0.28, toutes à pagination inchangée :**

| | pages | notes de marge | « ?? » | figures contrôlées | compressé |
| --- | ---: | ---: | ---: | ---: | ---: |
| N | **262** | 1 (attendu 1) | 0 | 148 | 3,05 Mo |
| E | **214** | 0 (attendu 0) | 1 (amont, §8) | 197 | 3,03 Mo |
| A | **386** | 4 (attendu 4) | 2 (amont, §8) | 290 | 5,41 Mo |
| NEA | **816** (814 → 816) | 5 (attendu 5) | 3 (amont, §8) | 624 | 11,05 Mo |
| SWL | **52** | 1 (doc. corrigée) | 3, dont **0 réelle** | 16 | 1,15 Mo |

`14.63995pt`, `lost some margin notes` et `Float too large` à **0** partout ;
`verifier_questions.py` et `verifier_figures.py` en `rc=0` sur les trois.
Le contexte de chaque « ?? » a été lu, pas seulement compté — ce sont bien les
trois orphelines amont connues.

Que cinq paragraphes neufs et deux figures n'aient coûté **aucune page** en
classe A est le résultat le plus inattendu de la journée. **Le NEA, lui,
gagne bien ses deux pages** (814 → 816) : la même matière, composée dans un
flux de 816 pages, ne retombe pas sur les mêmes coupures.

### Le tome SWL — recompilé, et deux valeurs de référence corrigées

**Aucune de ses 30 sections n'était touchée** par la resynchronisation —
vérifié en dépliant `toc/swl.json`, pas supposé. Il ne lui manquait que la
recompilation : son PDF datait du **25/08**, veille de la v0.26.
`verifier_traduction.py` : 29 conformes, 1 dérogation assumée (les codes Q,
dont les moyens mnémotechniques reposent sur les mots allemands), 0 écart.
**52 pages, inchangées.**

**Le § 4 se trompait sur deux de ses valeurs attendues, et les deux erreurs
allaient dans le sens rassurant :**

- **note de marge : 1, non 0.** `swl_steckverbinder` culmine à 808,94 pt pour
  un seuil de 711,32. Ce n'est **pas** une régression de la v0.28 : le journal
  du 25/08 portait déjà l'avertissement, à la hauteur identique au centième.
- **« ?? » : 3 dans le PDF, 0 réelles.** C'est le faux positif BB203 déjà
  décrit au § 4 — deux `?` légitimes qui se collent dans une réponse restée en
  allemand, que l'espace fine française ne sépare donc pas.

### Deux correctifs aux vérificateurs

Trouvés en contrôlant le SWL, et le second est le plus important :

- **le chemin du `.aux` était en dur** en `build-<livre>`. Le SWL se compile
  dans `build-SWL-fr` (il existe aussi en allemand, dans `build-SWL-de`) : les
  deux scripts ne trouvaient rien. Ils acceptent désormais le suffixe de langue.
- **`verifier_questions.py` rendait `rc=0` après avoir dit « .aux absent ».**
  Un contrôle qui n'a rien lu et rend vert est indiscernable d'un vrai succès —
  il a trompé **deux fois le 05/09/2026**, d'abord sur un argument erroné, puis
  sur le SWL. Il rend maintenant **`rc=2` « aucun verdict rendu »**, comme
  `verifier_figures.py` le faisait déjà, et nomme les classes réellement
  examinées dans son message de succès.

Non-régression vérifiée sur les quatre autres tomes : `rc=0`, 1 259 figures
contrôlées.

### Compilation du NEA — ce que l'interruption a appris

Le premier lancement s'est arrêté à la 3ᵉ passe, page 682, machine éteinte.
**Tout n'a pas eu à être purgé**, et la distinction vaut d'être retenue :

- **l'arbre généré par Python** (379 sections, 911 dessins, le 202
  précompilé) était écrit **1 h 37 avant l'arrêt** — intact, conservé ;
- **le `.aux` était tronqué**, mesuré et non supposé. C'est lui qui porte le
  `\DARCimageCache` : lui seul, avec les autres auxiliaires, devait partir.

*Faux signal écarté en chemin :* le test de troncature du § 4
(`[ -n "$(tail -c 1 "$f")" ]`) a désigné **50 `.tex` générés** comme
suspects. Ils ne le sont pas — ce test vise les **auxiliaires LaTeX**, et
les fichiers du générateur se terminent normalement sans saut de ligne
final. Ce sont les horodatages qui ont tranché, pas le test.

*Piège Ghostscript, et il a failli passer :* la compression a d'abord
échoué en `rc=127` — Ghostscript est ici en **32 bits**
(`gswin32c.exe` sous `Program Files (x86)`, § 11) — **et le fichier
`livre-NEA-a.3.pdf` existait quand même**, à 11,03 Mo. C'était celui du
26/08. Un `ls` sur le PDF de sortie n'atteste donc rien : **vérifier son
horodatage**, pas sa seule présence.

*Durée mesurée :* **1 h 39** pour trois passes, arbre déjà généré — le § 2
annonçait « ~1 h ». Corrigé.

*Piste ouverte :* le **gardien d'auxiliaires** du § 4, qui copie
périodiquement le `.aux` sain, est décrit comme réservé à la classe A. Le
NEA étant deux fois plus long, il y aurait davantage sa place — les deux
premières passes, déjà convergées à 816 pages, ont été entièrement
reperdues faute de lui.

**E et A ont été compilées en parallèle**, sur remarque de Pierre : la règle du
§ 4 disait « une seule compilation à la fois » alors que ce qui s'écrase, ce
sont les auxiliaires d'un *même* répertoire. Règle réécrite — le parallélisme
entre classes est permis, la limite réelle étant la mémoire disponible, à
mesurer avant de lancer.

### Ajouté

- **v0.28 — `\DeclareSIUnit{\dBc}{dBc}`.** L'amont emploie `\dBc` six fois
  dans `unerwuenschte_aussendungen_3` sans l'avoir jamais déclarée : erreur
  **fatale**, latexmk en rc=12. C'est la répétition exacte de `\sample`
  (§ 18 des défauts amont), quinze jours plus tard. Décision de Pierre :
  déclarer plutôt qu'écrire l'unité en littéral, pour garder les six formules
  verbatim. Détail au § 24 de `docs/defauts-amont.md`.
- **Cinq paragraphes neufs en classe A** (`unerwuenschte_aussendungen_3`) :
  les valeurs limites d'émissions non désirées en $\unit{\dBc}$, et la
  comparaison entre la norme ETSI EN 301783 (appareils commercialisés dans
  l'Union) et la Verfügung 33/2007 (appareils construits soi-même).
- **Dessin 1139 forké et francisé** (`a_etsi_vfg`) — deux libellés d'axes,
  `Frequenz` et `Grenzwert`. Les noms propres « ETSI » et « Vfg. 33/2007 »
  sont conservés, comme « Verfügung 33 » l'est dans la prose. **229 dessins
  forkés** au total, 644 éléments suivis au manifeste.
- **Dessins 1140 et 1141 appelés sans fork.** Le 1141 (réseau de résistances)
  ne porte aucun texte ; le 1140 ne porte que les libellés `1. OW / 2 Harm.`,
  **déjà laissés tels quels dans le 868** et glosés par la légende française.
  Cohérence avec le précédent, pas oubli.

### Modifié

- **Radio-clubs allemands : l'indicatif n'est plus limité à cinq ans**
  (`klubstationen`, classe N). Il est désormais attribué en règle générale
  sans limitation de durée ; seules les stations particulières, comme les
  stations de radiocommunication d'urgence, gardent une durée de cinq ans.
  C'est le seul changement de **fond réglementaire** de la salve.
- `schwingkreis_1` (E) : l'amont corrige sa propre coquille d'ident,
  `e_wiederstaende_*` → `e_widerstaende_*`. Suivi sur les quatre occurrences,
  déclarations et renvois. **C'est le troisième défaut que l'amont corrige
  seul**, après `a_sender` et les trois coquilles du 19/08.
- `reihe_parallel_widerstandsnetz_1` (E) : le dessin 306 est remplacé par le
  1141 en amont.
- Gloses et reformulations : `bfo_1` et `bfo_2` (BFO développé en anglais),
  `ueberlagerungsempfaenger_einfachsuper_1` (VFO développé, `$f_z$` passé en
  `$f_\mathrm{z}$`), `widerstand_materialien` et `widerstand_ntc_ptc`
  (phrases ajoutées sur les applications HF et les usages des thermistances).

### Préservé

- **Trois sections n'ont demandé aucune retouche française** —
  `detektorempfänger` (E), `leistungsvertaerker` (A) et
  `unerwuenschte_aussendungen_2` (E). L'amont y a corrigé sa seule
  orthographe allemande (`Detektor-Empfänger` → `Detektorempfänger`,
  `Parallel-Schwingkreis` → `Parallelschwingkreis`), invisible en français.
  Seule leur empreinte a été réenregistrée. Une seule glose allemande citée
  dans notre prose était touchée, `(Geradeaus-Empfänger)`, mise à jour.
- **Douze corrigés amont neufs** (`contents/solutions/`, AD508 à AJ211) restent
  hors périmètre : ni `build_book.py` ni nos livres ne lisent ce répertoire,
  qui alimente le site 50ohm.de. À rouvrir si l'on veut un jour ces
  démonstrations dans les PDF.

### Connu

- **Deux unités non déclarées en trois semaines.** `\sample` le 20/08,
  `\dBc` le 04/09 : ce n'est plus un accident isolé mais un mode de
  défaillance récurrent du corpus amont, entièrement invisible aux huit
  contrôles du § 5 — `verifier_traduction.py` compare nos formules aux siennes
  et les trouve identiques, ce qu'elles sont. **Seule une compilation le
  voit.** Argument net en faveur du document réduit systématique après chaque
  resynchronisation.

### 26 août 2026 (soir) — les adresses imprimées, et un disque plein

**v0.27 compilée et contrôlée.** N reste à **262 pages** : imprimer les
39 adresses de la classe N n'a coûté **aucune page**, et 5 Ko sur le PDF
compressé. Le pari des URL courtes — médiane 20 caractères — est tenu.

Contrôles tous verts : les quatre du §4, `verifier_figures` **148 figures,
0 coupée**, `verifier_questions` 0, `??` 0. Les corrections de la journée sont
vérifiées **dans le PDF** : « bande haute des ondes courtes », « Le plafond est
de », « charge fictive », « la SSB », et le lien « … du DARC (50ohm.de/tr) ».

#### L'incident qu'il faut consigner : `fwrite() failed`

La première tentative a échoué en `rc=1`, avec au journal :

```
! error:  (file io): fwrite() failed
!  ==> Fatal error occurred, no output PDF file produced!
```

**Ce n'est pas une erreur LaTeX, c'est une erreur d'écriture : le disque C:
était plein**, 0 Go libre. Le PDF brut de N pèse 313 Mo, celui du NEA 648.

Il aurait été facile d'incriminer la v0.27, écrite dans l'heure. Le journal
disait la vérité dès la première ligne — c'est la même leçon que le 25/08, où
trois diagnostics faux se sont succédé alors que la cause était affichée en
clair.

> **Et un piège autrement plus grave a été évité.** Chacun des répertoires
> `build-*` contient **trois jonctions** pointant vers
> `50ohm-contents-dl-main\contents\photos` — l'instantané **en service**. Un
> `rm -rf` ordinaire les aurait traversées et aurait détruit les 343 photos de
> l'amont, qu'il aurait fallu retélécharger.
>
> **Marche à suivre pour supprimer un répertoire de build :** retirer d'abord
> les jonctions une à une (`cmd /c rmdir`, qui ne les suit pas), puis le reste,
> puis **vérifier l'amont** — compte des photos et `verifier_amont.py`.
> Fait ici : 343 photos intactes, 643 éléments, 0 dérive.

Libéré 1,54 Go sur décision de Pierre : les trois builds d'essai
(`build-N-2024`, `build-N-2024m`, `build-N-de`) et `build-NEA`. Les PDF
correspondants sont conservés — ce sont eux qui servent de référence, pas les
arbres de compilation.

*Conséquence à connaître :* `build-NEA` n'ayant plus de `.aux`,
`verifier_figures.py` ne peut plus rien dire du NEA. Il le **signale** en
rendant `rc=2` et « AUCUN VERDICT RENDU », au lieu d'un `rc=0` trompeur.

*Reste à surveiller :* 3,8 Go libres. NEA demande à lui seul ~700 Mo de PDF
brut. Les deux gros postes écartés — `slides-bandbreite` (1,55 Go) et les deux
instantanés périmés (1,16 Go) — redeviendront la question à sa recompilation.

### 26 août 2026 (suite) — une figure ne se sépare plus de sa légende

Deux défauts de mise en page relevés par Sylvain F6DBI, traités selon deux
approches différentes à la demande de Pierre : le premier au cas par cas, le
second **en règle**, le format 20 × 24 devant de toute façon redistribuer tous
les points de coupure.

#### Corrigé — S07, un chevauchement qui rendait une valeur illisible

Dessin **680** (figure 12.8, `netzgeraet_1`) : l'étiquette « ⎓13,8 V » et le
label « Risque de court-circuit et d'inversion de polarité » se recouvraient,
et le PDF donnait à lire « 13,8 **Ⅴ**isque de court-circuit… ».

*Cause :* le label français fait **50 caractères** là où l'allemand
(*Kurzschluss- und Verpolungsgefahr*) en fait **33** — une fois et demie plus
long. Centré sur le fil du bas, il atteignait la sortie de l'alimentation.
C'est le motif déjà rencontré en a.2 avec le `{lX}` de
`widerstand_materialien`.

*Correctif :* le texte passe sur deux lignes dans un `\parbox` centré. Rien
n'est retiré, la largeur est divisée par deux. Dessin compilé isolément et
**relu à l'écran**, pas seulement recompilé.

#### Corrigé — S10, et la cause racine était de notre fait

Une figure et sa légende pouvaient être séparées par un saut de page : le
lecteur voyait un graphique sans titre, puis un titre sans graphique.

*Cause, et elle nous appartient.* L'amont protégeait déjà le couple —
`\WebMargin` valait `\noindent\parbox{\linewidth}{#1}`, et un `\parbox` ne se
coupe pas. Notre patch du `.sty` l'a rendu **sécable** pour qu'un grand tableau
cesse de déborder sous le bas de page, retirant du même coup la protection des
**figures**. Un correctif en avait donc créé un autre, dans une famille
voisine.

*Correctif, v0.25 → **v0.26**.* `\DARCfigbloc` rend insécable le couple
{image + légende}. Il agit dans `render_image`, et non dans `\WebMargin` :
les cas relevés se répartissent sur **trois** contextes — `\WebMargin` (corps),
`\Margin` (note de marge) et le corps sans enveloppe — dont `render_image` est
le seul point commun.

*Limite assumée, décidée par Pierre :* les **tableaux restent sécables**. Un
tableau plus haut qu'une page doit pouvoir se couper, sous peine de déborder —
c'est précisément ce que le patch du `.sty` corrigeait. Séparer le traitement
des images et celui des tableaux évite de rouvrir le défaut qu'on vient de
fermer.

*Coût mesuré, sur le livre entier :* **N passe de 260 à 262 pages**, soit
**deux pages** pour 148 figures protégées. Rendre une figure insécable la fait
basculer entière, ce qui peut laisser du blanc en bas de page ; l'extrapolation
faite depuis un document réduit de cinq sections (+1 page) aurait donné un
chiffre bien plus élevé — une raison de plus de mesurer sur le livre.

*Résultat, contrôlé :* `verifier_figures.py` rend **148 figures repérées,
0 coupée**. La figure 2.29 des taches solaires, celle que Sylvain avait
signalée, a ses deux repères **page 58** ; elle était à cheval sur 57 et 58.
Vérifié aussi sur épreuve, à l'écran.

#### Ajouté — `verifier_figures.py` v0.1

Deux `\label` par figure, relus dans le `.aux`, exactement comme
`verifier_questions.py` le fait depuis la v0.18. Entre au tableau des contrôles
du §4.

> **La leçon a été payée deux fois, et c'est la même.** Un premier contrôle
> comptait les légendes ouvrant une page dans le texte extrait du PDF. Il
> annonçait **8 cas**. Plusieurs étaient **faux** : une photographie ne contient
> aucun texte extractible, si bien que sa légende apparaît comme première ligne
> de la page alors que l'image est juste au-dessus. Vérifié par les repères :
> la photo du tableau AFuV, déclarée orpheline, a ses deux repères **sur la même
> page**.
>
> C'est mot pour mot l'erreur décrite dans la docstring de
> `verifier_questions.py` — « elle était bruitée… douze faux positifs » —
> commise à nouveau sur les figures. **Le PDF n'est pas un oracle ; LaTeX l'est.**
>
> **Et le texte extrait ment aussi dans l'autre sens.** Le même jour, trois
> corrections pourtant bien présentes dans le PDF ont été introuvables au
> `grep` : `efficace` y est composé avec une **ligature ﬃ** et ressort en
> « efÏcace » ; `(self)` ressort en « (self )», une espace ayant été insérée ;
> et `pdftotext` sort par défaut en **ISO-8859**, pas en UTF-8, ce qui casse
> tout motif accentué. Un faux positif et trois faux négatifs le même jour.
>
> Les consignes qui en découlent sont au §4 du `CLAUDE.md` : `-enc UTF-8`
> systématique, chercher un fragment sans ligature ni ponctuation, et mesurer
> toute question de **pagination** par des `\label` relus dans le `.aux`.

Le script rend **rc=2** quand il n'a rien pu contrôler, et non rc=0 : un
contrôle sans verdict ne contrôle rien — c'est le piège de `sonde_dessins.py`
au §12, qui rendait rc=0 pendant que 39 dessins étaient fautifs.

### 26 août 2026 — le tableau que personne n'avait vu

**Aucune dérive amont, pour la première fois.** L'instantané en service
(`bc8dfcd8`) est **exactement** le `main` du DARC : zéro commit d'écart, zéro
section à traduire. Le manifeste suit 643 éléments, 0 dérive.

Seul le **générateur** a bougé — 2 commits, un fichier : `renderer/morse.py`,
qui corrige les prosignes CW (`ar`, `bk`, `sk`, `correction`), jusqu'ici épelés
lettre par lettre. **Sans effet sur nos livres** : `morsetelegrafie` contourne
ce défaut depuis longtemps en écrivant les suites à la main, et les quatre ont
été vérifiées symbole par symbole contre le parseur corrigé — **identiques**.
Notre contournement devient redondant ; il n'est pas faux.

#### Corrigé

- **Le tableau CEPT de `funken_im_ausland` ne tenait pas dans sa colonne de
  marge**, et cela ne s'est vu qu'en ouvrant le livre. La resynchronisation de
  la veille l'avait fait passer de deux colonnes courtes à **trois**, dont deux
  portant des intitulés officiels anglais non sécables — le tout dans un
  `<margin>` de 52 mm.
  *Ce que cela donnait, mesuré :* note de marge de **1133,75 pt** pour un seuil
  de 711,32, débordement de 230,78 pt, troisième colonne composée **à un mot
  par ligne** (« Ex-pli-ca-tion »), tableau occupant **une page entière** et
  légende restée **seule** en haut de la suivante. Le livre gagnait 4 pages.
  *Correctif :* deuxième colonne passée en largeur élastique
  (`| l: Document CEPT | X: Intitulé | X: Explication |`). Dérogation assumée au
  balisage amont, décidée par Pierre — le défaut est amont, et le livre
  **allemand** en souffre probablement davantage, ses cellules étant plus
  longues. Consigné au §23 de `docs/defauts-amont.md`.
  *Ce qui ne suffisait pas, et c'est instructif :* changer le spécificateur
  laisse la mesure de la note **inchangée au centième** — 1133,74988 pt dans les
  deux cas — parce qu'elle est prise à la largeur de la marge, **avant** toute
  rétrogradation. Seule la recomposition dans le corps en profite.
  **L'avertissement subsiste donc au journal alors que le rendu est correct :
  ici, l'avertissement n'est pas l'oracle.** Vérifié sur épreuve, p. 102.

#### Modifié

- **`compiler.bat` : la classe N attend désormais 1 note de marge rétrogradée,
  et non 0.** Même mouvement que la classe A passée de 3 à 4 en v0.18 : le
  garde-fou v0.13 fait son travail, les deux erreurs fatales restent à 0, et la
  note se compose correctement dans le corps.

#### Recompilé

| livre | avant | après | pourquoi |
| --- | ---: | ---: | --- |
| N | 258 | **260** | 66 « und », « domicile fiscal », `funken_im_ausland`, tableau CEPT |
| NEA | 812 | **814** | contient N |

**E, A et SWL n'ont pas été recompilés**, et c'est une décision mesurée, pas
une économie : `funken_im_ausland` n'apparaît que dans les sommaires de N et
NEA, aucun de leurs fichiers n'a bougé depuis leur dernière compilation
(vérifié par dates **et** par git), et le SWL a été compilé après la correction
des questions dont il dépend.

*Une compilation NEA a été lancée puis **interrompue** en cours de première
passe, le défaut du tableau ayant été découvert entre-temps : elle aurait
produit un livre à jeter en une heure de machine. Auxiliaires purgés avant
relance, conformément au §4.*

#### Contrôlé

Tous verts. `??` : **3 en NEA — et le contexte de chacun a été lu**, non
déduit : ce sont bien les trois références orphelines connues
(`a_mehrwegeausbreitung_ionosphäre`, la figure SSB de la classe E,
`a_zeppelinantenn`). La valeur de 3, portée « à confirmer » au §4 depuis le
20/08, est désormais **confirmée**.

#### Relectures reçues

Les premiers retours de **Jérôme F4JTL** (26 remarques, chapitres 1 et 2) et
**Sylvain F6DBI** (31 remarques, les 258 pages) sont dépouillés, ancrés sur les
sections et versés en feuille d'arbitrage nº 9. **Rien n'est appliqué** :
Pierre les valide une par une.

Trois enseignements se dégagent du dépouillement :

- **une remarque de relecteur est un échantillon, pas un inventaire.** Sylvain
  signale deux répétitions « En France / En France » ; il y en a **19** sur 77
  encarts (N 13, E 2, SWL 4). Les corriger page à page en aurait laissé 17 ;
- **cinq remarques n'en font qu'une** : le germanisme *regeln* rendu par
  « régler » là où le français dit « fixer » ou « définir » ;
- **le recouvrement avec l'outillage est faible.** Sur 57 remarques, deux
  seulement recoupent ce que nos contrôles avaient déjà corrigé. Les deux
  dispositifs attrapent des choses différentes — c'est une bonne nouvelle.

### 25 août 2026 — quatrième resynchronisation, et un cinquième tome

**L'amont est passé de `7c1d87a3` à `bc8dfcd8` : 46 commits, 78 fichiers.**
Mais le périmètre réel est bien plus étroit que ces chiffres, et c'est encore
une fois la mesure qui l'a établi : **une seule** de nos sections est touchée,
et **aucun** de nos 228 dessins forkés.

L'essentiel de ces 78 fichiers est un **cursus entièrement nouveau**.

#### Resynchronisé

- **`funken_im_ausland`** (classe N), seule section de notre périmètre touchée.
  Le tableau CEPT passe de deux à trois colonnes, avec les intitulés officiels
  des documents (*Radio Amateur Entry Level Examination and Licence*, *CEPT
  Novice Radio Amateur Licence*…), conservés en anglais puisque ce sont des
  titres officiels ; l'ordre des lignes change. Une précision d'examen est
  ajoutée sur la traduction allemande *ECC-Empfehlung*.
  **Un changement réglementaire réel** au passage : l'amont retire la mention
  CEPT-Novice / classe E du dispositif de reconnaissance en cas d'installation
  durable à l'étranger, et ne garde que le HAREC / classe A.
  Huit contrôles du §5 au vert, manifeste réenregistré, dérive revenue à 0.

#### Ajouté

- **Le cursus SWL entre dans le périmètre — ce sera un cinquième tome.**
  Décision de Pierre du 25/08/2026. L'amont a publié un « SWL-Kurs » préparant
  l'examen **DE** du DARC — un insigne d'écouteur, **pas** une licence
  d'émission.

  | | |
  | --- | ---: |
  | chapitres · sections | 10 · 30 |
  | prose à traduire | **5 613 mots** (3,9 % du corpus) |
  | questions appelées | 71 |
  | — déjà traduites chez nous | **60** |
  | — restant à traduire | **11** (`SWL001`–`SWL011`) |
  | dessins · photos · tableaux | 3 · 13 · 9 |
  | balises employées | toutes déjà gérées |

- **v0.24 — le générateur sait produire le tome SWL.** Quatre points de code
  étaient prévus ; un cinquième est apparu à la mesure.
  1. `--edition` accepte `SWL` ;
  2. le sommaire est résolu **sans tenir compte de la casse** : l'amont a nommé
     le sien `swl.json` quand les six autres sont `A.json`, `NEA.json`… Une
     résolution générale a été préférée à une exception écrite en dur ;
  3. le chargement des questions prend **tous** les `fragenkatalog*.json` :
     les 11 questions du cursus vivent dans un fichier séparé, et le code
     citait `fragenkatalog3b.json` en dur ;
  4. titre français et filigrane à trois lettres, que la v0.20 empile déjà ;
  5. **l'imprévu** : `build()` exigeait *à la fois* la question et ses
     métadonnées. L'amont livre son catalogue **sans** `metadata_swl.json`
     (`defauts-amont.md` §22), si bien que les 11 questions étaient déclarées
     « introuvables » alors qu'elles étaient correctement chargées. Le code
     distingue désormais une **question** absente — vrai défaut — d'une
     **métadonnée** absente, qui n'a aucun effet quand la question n'a pas
     d'image, ce qui est le cas des onze.

  *Neutralité vérifiée par comparaison des arbres générés* : la classe N sort
  identique à la v0.23, à l'horodatage près du journal de précompilation.

### 20 août 2026, après-midi — le livre allemand, et le format en paramètre

Séance en trois temps : compiler pour la première fois le livre **allemand**,
recompiler les livres de la a.3, et rendre le **format de page** paramétrable.

Contrôle de dérive amont en ouverture : `7c1d87a3` en local **et** sur le
dépôt du DARC. Pour la première fois depuis que ce contrôle existe, le réseau
et l'instantané concordent — aucune dérive à rattraper.

#### Ajouté

- **v0.23 — option `--format a4|20x24`** (feuille nº 8, D2 = variante C, D3a).
  La maquette n'était pas paramétrable : papier, cinq cotes, folio et largeur
  du dessin 202 étaient écrits en dur. Ils passent dans un tableau `FORMATS`.
  **Défaut `a4`** : sans l'option, le `.cls` produit ne diffère de celui de la
  v0.22 par **aucune ligne de code** — seul un commentaire se déplace, les
  cotes en toutes lettres n'étant plus écrites qu'une fois, là où le format les
  décide. Quatre points de code suffisaient : tout le reste de la mise en page
  est en unités relatives, y compris les clamps v0.17 et v0.18, la page de
  titre et **907 des 908 dessins amont**.
  Maquette 20 × 24 retenue : `15 + 125 + 6 + 42 + 12 = 200 mm`, hauteur de
  texte 202 mm, folio à 45 mm — cette dernière valeur n'étant pas devinée mais
  calculée par `2 × (paperwidth/2 − (inner + textwidth/2))`, formule que
  l'A4 vérifie (elle y redonne les 56 mm déjà codés).
- **Le livre N en allemand**, compilé pour la première fois dans ce dépôt :
  **230 pages**, quatre contrôles du §4 verts, 2,86 Mo après compression.
  La traduction française coûte donc **28 pages, soit +12,2 %** (258 contre
  230) — premier chiffre dont nous disposions sur ce point.

#### Compilé

- **Classe A, a.3 : 386 pages** (384 en a.2), 5,40 Mo. Convergée, aucune erreur
  fatale, et **les deux seuils annoncés tranchés par la mesure — un seul des
  deux bougeait** :
  - **notes de marge : 4, inchangé.** On en attendait 5, en croyant que
    `fehlerkorrektur` viendrait s'ajouter aux quatre existantes après que
    l'amont eut rallongé son encart Hamming. Elle y était **déjà** : comparée à
    la console de la a.2, les trois premières hauteurs sont identiques au
    centième (731,83 · 976,66 · 828,91 pt) et la quatrième passe de 919,69 à
    **1035,49 pt**. Elle a grossi, elle ne s'est pas ajoutée. `compiler.bat`
    avait raison, rien n'a été touché ;
  - **références `??` : 3 → 2, confirmé sur le PDF.** L'amont a corrigé
    `a_sender` en `a_sdr_sender`. Restent `a_mehrwegeausbreitung_ionosphäre` et
    `a_zeppelinantenn`. **Deuxième défaut que l'amont corrige seul** sans que
    nous l'ayons signalé, après les trois coquilles du 19/08.
- **Classe N, a.3 : 258 pages**, pagination inchangée. N n'était pas au
  programme de la a.3 : elle y est entrée par la correction des doubles
  crochets, qui touche `wellenlaenge`. Quatre contrôles verts, convergée.
- **Classe E, a.3 : 214 pages**, 3,02 Mo. Les quatre contrôles du §4 sont
  verts, une seule référence `??` (le défaut amont `e_ssb_am_modulation`), et
  aucun « Rerun » demandé — le document est convergé.
  **La pagination ne bouge pas** : 214 pages en a.2 comme en a.3, malgré
  l'ident renommé et la section réécrite.
  *À savoir pour les diagnostics futurs :* l'index de la classe E est **vide**,
  et c'est normal. E ne porte **aucune** entrée `\index{}` (N en compte 77) —
  un `book-E.idx` à zéro octet n'est donc pas le symptôme d'une compilation
  incomplète, contrairement à ce qu'il donnerait à croire en classe N.

#### Corrigé

- **v0.22 — la francisation typographique n'est plus inconditionnelle.** Trois
  réglages de la v0.17 (arbitrage nº 1) s'appliquaient quelle que soit la
  langue : `\babelprovide{french}` en langue **principale**, les puces en tiret
  cadratin avec le séparateur de légende « -- », et les listes resserrées. Le
  livre allemand aurait donc été coupé selon les règles **françaises** et aurait
  porté des espaces fines devant « : ; ! ? » — deux fautes en allemand. Vérifié
  après correction, sur document réduit : `Fern-mel-de-an-la-ge`,
  `Be-triebs-span-nung`, et le séparateur redevenu `Abb. 1:`.
- **`compiler.bat` ne pouvait plus être lancé.** Le `.gitattributes` portait
  `* text=auto eol=lf`, qui normalise en LF **le répertoire de travail** —
  y compris les `.bat`. Sur des fins de ligne LF nues, cmd.exe se désynchronise
  en lisant le script et perd des caractères en tête de ligne : « setlocal »
  devient « tlocal », « chcp » devient « cp », et le batch part en cascade de
  « n'est pas reconnu en tant que commande interne ou externe ». Règle
  `*.bat text eol=crlf` ajoutée, fichier reconverti en binaire.
- **Les quatre scripts de contrôle plantaient sur la console Windows.**
  `verifier_traduction.py --tout` s'interrompait sur un `λ` par
  `UnicodeEncodeError`, APRÈS avoir affiché la moitié de ses résultats : son
  code de retour devenait celui d'un plantage, **indiscernable d'un `rc=1`
  légitime**. Un contrôle qui ne peut pas rendre son verdict ne contrôle rien.
  Les quatre reconfigurent désormais leur sortie en UTF-8. Verdict complet
  retrouvé : **382 sections, 355 conformes, 7 dérogations, 20 écarts** — tous
  préexistants et documentés.

- **Doubles crochets d'unité ramenés au crochet simple** — 20 formules, 3
  sections (`N/wellenlaenge`, `E/wellenlaenge_2`, `E/formeln_umstellen`).
  L'amont écrit `$f[[\unit{\mega\hertz}]]$` ; rien n'absorbe le doublement — ni
  le parseur, qui ne traite pas `[[`, ni LaTeX, où les crochets sont des
  délimiteurs ordinaires en mode mathématique — et le PDF composait
  littéralement **« f [[MHz]] »**, sans le moindre avertissement.
  Le **principe** du crochet est conservé : c'est la *zugeschnittene
  Größengleichung* du formulaire officiel que le candidat aura sous les yeux à
  l'examen, et le texte amont dit lui-même en venir. Seul le doublement tombe.
  Relevé par Pierre à la lecture du N en 20 × 24 ; décision du 20/08/2026.
  Dérogation assumée à « formules verbatim » (§6), déclarée dans
  `verifier_traduction.py`, détaillée en `defauts-amont.md` §21.
  **Conséquence : N et E sont à recompiler.** La classe A n'a aucune
  occurrence et n'est pas concernée.

- **66 connecteurs allemands « und » traduits en « et »**, dans **15 questions
  de la classe N**. Le §6 classe pourtant une question en « forme complète »
  précisément quand ses réponses contiennent de la prose allemande,
  « connecteurs compris (und, bis, ca., Punkt, beides) » : la règle était
  écrite, elle n'avait pas été appliquée sur ces quinze-là.
  Questions touchées : `BD303` à `BD318` (13 sur les indicatifs de pays),
  `NA101` et `VD738`. **E et A sont indemnes** — zéro occurrence, mesuré.
  **Deux exceptions conservées, vérifiées une par une** : `VC104`
  (« Bundesanstalt für Post und Telekommunikation » est un nom propre
  d'institution, comme « Bundesnetzagentur » dans la même question) et `VE501`
  (« Elektromagnetische Verträglichkeit in der Umwelt » est la glose du sigle
  EMVU, sujet même de la question).
  **Conséquence : N et NEA sont à recompiler.**

  *Comment il a été trouvé, et c'est le plus instructif.* Pas par un contrôle,
  mais en **lisant** le rendu Beamer de `bandbreite` : « 135,7 à 137,8 kHz,
  472 à 479 kHz **und** 10100 à 10150 kHz ». Aucun de nos quatre scripts ne
  regarde `questions.json` — `verifier_traduction.py` compare les sections à
  l'amont, `sonde_dessins.py` lit les dessins. Ce défaut était dans les PDF
  publiés de la **a.2** depuis le 19/08, sous les yeux de tous. **Un prototype
  écrit pour répondre à une question de faisabilité a trouvé un défaut que
  l'outillage ne pouvait pas voir.**

#### Préservé

- Le défaut amont **§20** (marqueurs `[photo:…][index:…]` accolés) est
  désormais constaté **dans le PDF allemand** : la photo du S-mètre manque et
  son renvoi pend en « Wie im Bild ?? zu sehen ist ». C'est la capture qui
  manquait au courrier `COURRIER-DARC-DE.md`.

#### Connu

- **`compiler.bat` ne peut pas aller au bout en processus détaché**, et ce
  n'est pas un défaut : sa ligne 274 demande `Compresser le PDF avec
  Ghostscript maintenant ?`, conformément au §2 qui veut que la compression
  soit décidée par Pierre. Sans console interactive, la question reste sans
  réponse et le batch attend — après avoir tout fait, contrôles compris.
  Pour un lancement automatique : `echo O | compiler.bat N`.

  *Trois diagnostics faux avant celui-là, et c'est la leçon de la journée.*
  L'arrêt des batches a été successivement attribué à un `find` parcourant le
  disque, puis à `find.exe` bloqué sur son entrée standard — au point qu'un
  correctif a été écrit pour ce second motif. Il n'a rien changé : à la
  compilation suivante, le batch s'est arrêté au même endroit, **sans le
  moindre `find.exe` vivant**. La vraie cause était affichée en clair dans la
  console depuis le début. Le correctif du comptage est conservé — il est
  équivalent, vérifié 4 = 4 — mais son commentaire a été rectifié.
  **Lire ce que la machine affiche avant de théoriser sur ce qu'elle fait.**

- **Le comptage des `??` dans le PDF sur-compte en allemand.** Le §4 érige ce
  comptage en référence contre le journal, qui sous-compte — vrai en français,
  trompeur en allemand : le PDF N allemand porte **4 occurrences pour 1 seul
  vrai défaut**, les trois autres étant la question BB203 sur les codes Q, où
  deux `?` légitimes se collent (`bestätigen??`). En français, l'espace fine
  de la v0.17 les sépare. Le contrôle se relit, il ne se prend pas au mot.
- **Les 260 « Missing character » sur le caractère `` ` ``** ne concernent
  **que la classe E** : le N allemand comme le N français en comptent **zéro**,
  et leurs profils sont par ailleurs identiques (51 caractères manquants, dont
  42 `;` du défaut `\tikzstyle` et 9 `0` venant des formes circuitikz). En E,
  ils apparaissent page 23, après le dessin 992 — dont les 7 826 lignes de
  `filecontents` émettent des messages du type `` `world.dat' ``. Piste, pas
  conclusion.

### 20 août 2026 — troisième resynchronisation amont (feuille d'arbitrage nº 7)

**Ce n'est plus une dérive de contenu, c'est une restructuration de périmètre**
— une première pour ce dépôt. L'amont est passé de `07f3c861` à `7c1d87a3` :
**56 commits, 75 fichiers, 20 sections traduites** (19 en A, 1 en E), et
**5 sommaires** touchés.

| | avant | après |
| --- | ---: | ---: |
| sections classe A | 152 | **148** |
| sections classe E | 103 | 103 |
| sections classe NEA | 383 | **379** |
| dessins forkés (N · E · A) | 39 · 73 · 113 | 39 · 73 · **116** |
| éléments suivis au manifeste | 611 | **610** |

Le chapitre `a_digitale_signalverarbeitung` passe de 14 à 8 sections,
`a_digitale_uebertragungsverfahren` de 13 à 15, et **deux sections changent de
chapitre** (`iq_verfahren`, `polarmodulation`).

#### Ajouté

- **5 sections traduites** : `dac_adc`, `anti_alias_rekonstruktionsfilter`,
  `symbole_symbolrate`, `digital_iq` (classe A) et `datenuebertragungsrate`
  (classe E).
- **3 dessins forkés et francisés** : 1130 (convertisseurs A/N et N/A), 1131
  (filtres anti-repliement et de reconstruction, avec `A` → `S` pour la
  sortie), 1132 (« Autres parties du récepteur », « Information de commande »).
  **13 dessins nouvellement appelés ont été examinés un à un** ; les 10 autres
  ne composent aucun texte allemand.
- 4 titres de section neufs, 1 abstract de chapitre.

#### Modifié

- **11 sections resynchronisées** : `psk`, `qam`, `sampling_quantisierung`,
  `iq_verfahren`, `mapping` et `fourier_transformation` sont des réécritures
  quasi complètes ; `digitale_filter`, `fehlerkorrektur`, `ofdm`,
  `parasitaere_schwingungen` et `sende_empfangsketten` sont des ajouts ciblés.
- **2 titres changés en amont** : `psk` devient « Modulation par déplacement de
  phase : PSK et QPSK », `iq_verfahren` « Représentation I/Q et diagramme de
  constellation ».

#### Retiré

- **9 traductions**, dont les 8 sections de la classe A fondues dans les
  nouvelles (`analog_digital_umsetzer`, `digital_analog_umsetzer`,
  `anwendung_dac_adc`, `anti_alias_filter`, `rekonstruktionsfilter`,
  `sampling`, `quantisierung`, `mehrwertige_verfahren`) et
  `datenuebertragungsdrate` en classe E. Décision de Pierre : suppression
  simple, git fait mémoire.
- L'ident amont `datenuebertragungs**d**rate` est corrigé en
  `datenuebertragungsrate`. **Ce n'est pas un simple renommage** : la section
  est aussi réécrite et amputée de la notion de rapidité de modulation.

#### Corrigé

- **`\sample`** (`digital_iq`) : l'unité n'est déclarée nulle part en amont et
  l'erreur est **fatale** — `latexmk` sort en `rc=12`. Rendue `\mega\sps`.
  Voir `docs/defauts-amont.md` §18.
- **`<tipp>`** (`elektrische_geaete_oeffnen_2`) : marqueur DARCdown inexistant,
  qui **s'imprime littéralement dans le PDF allemand**. Rendu `<tip>`. §17.
- **Référence orpheline `a_sender`** : corrigée en amont (`a_sdr_sender`),
  correction adoptée. La classe A devrait passer de **3 à 2 `??`** — confirmé
  par le validateur du générateur, à vérifier sur le PDF.

#### Préservé

- **Labels dupliqués `a_adc_4bit` et `a_adc_12bit`** : les dessins 300 et 299
  sont déclarés dans `dac_adc` **et** `anti_alias_rekonstruktionsfilter`, avec
  des légendes différentes et un renvoi de part et d'autre. Défaut **introduit
  par la refonte**, confirmé à la compilation (`multiply defined`). §13.
- Trois coquilles allemandes (`ofdm`, `datenuebertragungsrate`,
  `parasitaere_schwingungen`). §14.
- **La classe E emploie le baud sans plus le définir** : la rapidité de
  modulation part en classe A, alors que `9600_port` écrit
  `\qty{9600}{\baud}` douze fois. Suivi tel quel (décision de Pierre, D6a) —
  l'examen E n'interroge pas dessus. §16.

#### Connu

- **Une cinquième note de marge rétrogradée en classe A**, dans
  `fehlerkorrektur` : l'amont a rallongé l'encart `<indepth>` du code de
  Hamming, qui culmine à **1035,5 pt** pour un seuil de 711,3 pt. Le garde-fou
  v0.13 fait son travail, mais le compte du §4 passe de 4 à 5.
- Les avertissements « Missing character … in font nullfont » ont été
  **mesurés** : ils viennent des formes circuitikz du dessin 196 et des
  `\tikzstyle` dépréciés, **aucun texte lisible ne disparaît**. Les dessins ASK
  et FSK, rendus en image, portent bien leurs six bits. §19.

#### Mesuré

- **L'hypothèse du remontage était fausse.** La note de clôture du 19/08
  pariait qu'il y aurait « beaucoup à réemployer plutôt qu'à retraduire » :
  comparaison phrase à phrase des 5 sections neuves (142 phrases), **95 % de
  prose neuve**, et 4 des 7 phrases reprises sont de simples lignes
  `[question:…]`. C'est une réécriture, pas un remontage.
- **Aucune question perdue ni gagnée** : 717 · 462 · 1 750, usages identiques.
  Les 28 mouvements sont des déplacements, et nos `questions.json` étant
  indexés par identifiant, ils ne coûtent rien.
- Instantané rebasculé et vérifié : **4 162 blobs sur 4 162 identiques** à
  l'arbre amont par empreinte git, **0 nom corrompu**.
- `verifier_traduction.py` : **20 écarts**, contre 22 avant la session — tous
  préexistants et documentés dans `docs/ecarts-traduction.md`. Aucun écart neuf
  n'a été introduit.

---

## a.2 — 14 au 19 août 2026 — **première version publiée**

Publiée le 19/08/2026, tag `a.2`. C'est la **première release du dépôt** : la
`a.1` du 14/08 était un test de la chaîne de publication, supprimée le jour
même avec son tag.

| Classe | Sections | Questions | Encarts | Dessins forkés | Pages (a.1 → a.2) |
| ------ | -------: | --------: | ------: | ---: | ----: |
| N | 131 | 571 | 55 | 39 | 254 → 258 |
| E | 103 | 462 | 6 | **73** | 206 → 214 |
| A | **152** | 717 | 5 | **113** | 372 → **384** |
| NEA | 383 | 1 751 | 64 | 225 | — → **816** |

### 19 août 2026 — seconde resynchronisation amont, et publication

**Deuxième passage du cycle complet** de l'objectif nº 1 de la a.2, deux jours
après le premier. L'amont était passé de `a290eb28` à `07f3c861` : **18 commits,
6 fichiers, 5 sections traduites**, toutes en classe A. Aucun dessin forké
touché — confirmé par `diff -rq` entre les deux instantanés, qui rend exactement
les 6 mêmes fichiers que l'API.

Le piège du §10 s'est présenté une fois de plus, en vraie grandeur :
`verifier_amont.py` rendait **`rc=0` sur 611 éléments** pendant que l'amont
avait 18 commits d'avance. Les deux disaient vrai. **Seul le contrôle réseau
le montrait.**

- **`polarmodulation`** (+22/−6) — réécriture pédagogique : avertissement
  explicite qu'aucune question d'examen ne porte sur le sujet, trois paragraphes
  neufs qui **construisent** l'idée au lieu de la poser, un paragraphe sur
  l'amplificateur d'enveloppe, un bloc `<indepth>` historique (HELAPS, satellite
  AO-7), et une entrée d'index. Section entièrement réécrite côté français.
- **`snr_rauschzahl`** (+6/−2) — le passage `Rauschzahl` → `Rauschmaß` n'est
  plus présenté comme une conversion mais comme deux **représentations** de la
  même grandeur ; bloc `<indepth>` neuf sur la définition DIN.
- **`verstaerker_klasse`** (+6/−6) — la linéarité n'est plus définie par la
  rectitude du tracé, c'est l'inverse : la rectitude en devient une conséquence
  observable. Et **le paragraphe sur la puissance de sortie, avec la question
  `AD424`, passe après le tableau récapitulatif** — un déplacement, pas une
  suppression.
- **`emitterschaltung`** et **`kollektorschaltung`** (+4/−4 et +2/−2) — glose de
  `bias`, précision « à la base » sur la tension d'entrée, et une phrase en
  double supprimée.

**A : 382 → 384 pages. NEA : 814 → 816 pages** — exactement les deux mêmes.
Compteurs de clamp **545 · 4 · 4** et **966 · 10 · 7**, identiques au 17/08 :
aucun clamp ne s'est mis à ne plus se déclencher. `??` à **3** et **4**, valeurs
documentées. Contrôles du §4 verts, notes de marge rétrogradées à 4 sur les deux,
`verifier_questions.py` rc=0 sur 717 et 1 750 questions.

### Corrigé — les commentaires amont de la classe N

**Les 39 écarts de `verifier_traduction.py` ont été analysés** — c'est
`docs/ecarts-traduction.md` — puis les deux premiers chantiers exécutés :
**39 → 22**.

Dix-sept sections de la classe N ne préservaient pas les blocs commentés `%…`
de l'amont, ce que le §6 range parmi ce qui est **préservé verbatim** : 42
lignes perdues sur 13 sections, 4 sections aux commentaires traduits. Ce sont
des `[photo:…]` et `[table:…]` désactivés par l'amont, des blocs `%<indepth>`
commentés, trois `% TODO: Editionsspezifisch machen`. **Rien qui s'imprime** —
ce qu'on perdait, c'est la trace de ce que l'amont a délibérément désactivé, et
donc la possibilité de voir le jour où il le réactive.

Restauration verbatim, ancrée sur le nombre de marqueurs précédant chaque bloc.
**Aucun livre recompilé, et la neutralité est prouvée** : les `.tex` de la
classe N régénérés avant et après, normalisés par retrait des commentaires
LaTeX avec recollement de ligne, sont **identiques sur les 131 sections**. Un
`%` neutralise la fin de ligne *et* le saut de ligne — les 22 lignes du diff
qui n'étaient pas des commentaires relèvent toutes de cette équivalence.

`verifier_traduction.py` gagne une dérogation : **`N/morsetelegrafie`**, dont le
`[morse:ß]` ajouté à la table du code Morse — correction livrée en a.2 — décale
d'un rang tous les marqueurs suivants. Décision prise, jamais déclarée.

### Préservé

**Trois coquilles du relevé sont sorties de `docs/defauts-amont.md`** : l'amont
a corrigé de lui-même `Blochschaltbild`, `richtet sich Die Bezeichnung` et
`im vergleich`, sans que nous les ayons jamais signalées. Les quatre autres
subsistent, vérifiées une par une. **L'amont relit son propre corpus** — c'est
l'argument le plus concret en faveur du signalement au DARC, toujours en
attente.

### Ajouté — accueil des relecteurs

- **`CONTRIBUTING.md`**, que le README appelait depuis le 14/08 sans qu'il
  existe.
- **Gabarit d'*issue* « Relecture »** en formulaire GitHub : édition, version,
  page, titre de section, nature du défaut, citation exacte. Un signalement
  réglementaire sans source officielle ne peut pas être retenu, et le formulaire
  le dit.
- **Dix labels français** : `relecture`, `traduction`, `coquille`,
  `mise en page`, `reglementaire`, `defaut amont`, et un par édition.
- **`docs/ecarts-traduction.md`** — l'analyse des 39 écarts, famille par
  famille, avec l'ordre de travail et ce que chaque chantier coûte en
  recompilation.

**E et A recompilées les 16 et 17/08/2026** après la resynchronisation amont.

- **E : 214 pages, inchangées** malgré la figure ajoutée à `antennenformen_2`.
  Compteurs de clamp **289 · 5 · 3**, contre 288 · 5 · 3 le 14/08 — la figure
  de plus, et rien d'autre. PDF compressé : 3,03 Mo.
- **A : 376 → 382 pages**, les six pages des ~3 340 mots et 15 figures ajoutés.
  Compteurs de clamp **545 · 4 · 4**. PDF compressé : 5,23 Mo.

**Les quatre contrôles du §4 sont verts sur les deux classes**, notes de marge
rétrogradées comprises (E 0, A 4). `verifier_questions.py` rc=0 sur les 1 750
questions, `sonde_dessins.py` rc=0 sur les deux classes.

**Références `??` : E 1, A 3 — inchangées.** C'est le résultat de la décision
D2 : sans le renommage du renvoi, la classe A serait passée à 4. Vérifié sur le
PDF, pas sur le journal.

- **NEA : 808 → 814 pages**, exactement les six pages gagnées par A. 383
  sections, 1 751 usages de questions, 202 dessins francisés, 64 encarts.
  Compteurs de clamp **966 · 10 · 7**. Quatre contrôles du §4 verts, notes de
  marge rétrogradées à 4. **`??` : 4** — les trois de A plus celle de E, toutes
  documentées au §8.

**La classe N n'est pas recompilée** — aucune de ses sections n'était touchée
par la dérive amont.

Deux mots allemands subsistent dans le NEA (`Sperrkreis`, `Mantelwellensperre`,
4 occurrences) : ce sont des **gloses délibérées**, le terme allemand donné
entre parenthèses après sa traduction française. Pratique établie du corpus, et
utile puisque le lecteur passera un examen allemand.

`sonde_dessins.py` n'est pas lançable sur une édition combinée — elle indexe
les forks par `traductions/<CLASSE>/dessins`, qui n'existe pas pour NEA. Les
trois classes ont été sondées séparément, ce qui couvre le même corpus de
dessins.

Pagination inchangée après la francisation des dessins du 15/08, et compteurs de
clamp identiques à ceux du 14/08 (E : 288 · 5 · 3) — les libellés traduits n'ont
pas dérangé la mise en page.

Effet mesuré des corrections, sur les trois classes :

| mesure | a.1 | a.2 |
| --- | ---: | ---: |
| plus grand débordement horizontal (N · E · A) | 125 · 104 · 200 pt | **20 · 11 · 11 pt** |
| débordements > 20 pt (N · E · A) | 1 · 8 · 17 | **0 · 0 · 0** |
| pages « Underfull \vbox » (total) | 306 | **0** |
| questions séparées de leurs réponses | 19 relevées en N | **0 sur 1 750** |
| figures ramenées dans leur gabarit | 0 | **948** |
| tableaux et formules réduits | 0 | 10 et 9 |
| dessins affichant de l'allemand | 62 | **0** (24 au 14/08, puis 93 mesurés et traités le 15/08) |
| dessins forkés | 126 | **222** |

**Plus aucun débordement au-delà de 20 pt dans les trois livres**, alors qu'il y
en avait vingt-six, dont un à 200 pt.

**Chantier de mise en page**, ouvert après la relecture page à page de Pierre
(une quarantaine de défauts relevés sur les trois livres). Le parti pris a été
de chercher les causes racines plutôt que de retoucher page par page : quatre
corrections de classe, puis deux de plus, ont remplacé l'essentiel des
retouches ponctuelles.

### Ajouté
- **Typographie française** (A1). Les trois livres étaient composés avec la
  césure et les espacements **allemands** : le `.sty` amont fait
  `\PassOptionsToPackage{ngerman}{babel}`, et rien ne l'avait jamais corrigé.
  Mesuré par `\showhyphens` : « ali-men-ta-ti-on », « ray-onne-ment » — des
  coupures allemandes, fautives en français. Corrigé par le mode **moderne** de
  babel (`\babelprovide[import, main, transforms = punctuation.space]{french}`),
  qui insère les espaces fines avant « : ; ! ? » par transformation de nœuds
  LuaTeX, sans rendre aucun caractère actif — contrairement à `french.ldf`,
  dont les catcodes actifs se seraient heurtés à la syntaxe à deux-points de
  siunitx, tcolorbox, circuitikz et pgfplots. Chaque règle pose une pénalité de
  10000 : la ponctuation haute ne peut plus tomber en début de ligne.
  Conventions françaises complètes ajoutées explicitement : puces en tiret
  cadratin, listes resserrées, légendes « Fig. 1 – ».
- **Contrôle exact des questions coupées** (B6) : deux `\label` par question,
  comparés dans le `.aux` par `verifier_questions.py`. Remplace une lecture du
  PDF qui produisait douze faux positifs sur la seule classe N.
- **Sonde anti-germanisme sur les dessins** : `sonde_dessins.py`. Elle sépare
  les dessins **forkés** portant encore de l'allemand — un défaut — des dessins
  **non forkés**, qui sortent tels quels de l'amont et relèvent du chantier de
  francisation.

### Corrigé
- **Clamp de `\DARCimage` : il ne clampait rien** (A2). Il mesurait `\wd` d'une
  boîte contenant déjà le `\makebox[\linewidth]` final de la macro amont ; sa
  mesure valait donc toujours `\linewidth`. Vérifié sur quatre dessins d'essai,
  du minuscule au démesuré : 147,95 pt en marge et 335,74 pt dans le corps,
  sans une seule variation. Pire, dès que la cible était inférieure à
  `\linewidth`, la comparaison était vraie par construction et réduisait une
  figure conforme **au carré du facteur demandé** — une figure appelée à
  `0.5\linewidth` sortait à `0.25\linewidth`. 242 appels étaient concernés.
  La hauteur, elle, n'était comparée à rien. Réécrit : il mesure la boîte de
  l'autoscale amont avant tout `\makebox`, et borne largeur **et** hauteur.
- **Zones de vide** (A3). Le livre composait en `\flushbottom` alors que la
  classe amont fait `\raggedbottom` : le blanc laissé par un objet insécable
  était distribué entre les paragraphes au lieu d'être rassemblé en bas de
  page. 306 pages étaient concernées sur les trois classes.
- **Questions séparées de leurs réponses** (A4). L'énoncé est un paragraphe,
  les réponses un `tabular` insécable, et la boîte est `breakable` : la
  jointure était le seul point de rupture possible. Corrigé par `\samepage`.
- **Tableaux et formules débordant de la colonne de marge** (B1). Une fois les
  figures traitées, 151 des 180 débordements restants étaient du contenu
  insécable dans une colonne de 52 mm — jusqu'à 168,9 pt pour un tableau,
  97,2 pt pour une formule. Clamp analogue à celui des images.
- **Code Morse (classe N)** : quatre des cinq lignes du tableau des caractères
  spéciaux étaient fausses. Détail dans `docs/defauts-amont.md` §4.
- **Douze accolades imprimées** dans les énoncés de questions de la classe N
  (« ne devriez-vous **{pas}** établir… »), présentes depuis la a.1 : du LaTeX
  écrit dans un champ qui traverse le renderer, lequel échappe les accolades.
  Rétabli en markdown.
- **Dix dessins forkés** portaient encore de l'allemand (N 3 · E 5 · A 2),
  traduits avec le vocabulaire déjà en usage dans le corpus.

- **Francisation des dessins : 38 dessins forkés et traduits**, portant le total
  de 126 à 164. Les dessins affichant encore de l'allemand passent de 62 à 24
  (N 4 → 1 · E 21 → 10 · A 37 → 13). Le vocabulaire suit l'usage déjà établi
  dans les sections, relevé par comptage : « intensité de champ » (44 emplois),
  « longueur d'onde » (71), « porteuse » (177), « atténuateur » (36).
  La substitution ne touche **que les textes composés** — contenu de `\node{}`,
  `label=`, `\addlegendentry{}` — jamais le reste du fichier, où « der », « und »
  et « oder » se retrouvent dans des noms de macros et des clés de style. Les
  164 dessins forkés ont été compilés isolément avant toute recompilation :
  zéro erreur.
- **Pièces liminaires renommées** : `avant-propos-N.md` → `avant-propos.md` et
  `remerciements-N.md` → `remerciements.md`. Leur texte ne mentionne aucune
  classe et `compiler.bat` les imposait déjà aux trois : le suffixe `-N` était
  trompeur.
- **Tableau `{lX}` de `widerstand_materialien`** (classe E) : ne déborde plus.
  Sa colonne rigide portait « Résistances à couche d'oxyde métallique »
  (39 caractères) là où l'allemand tenait en 28 ; première colonne passée en
  `X`, sans toucher au texte.
- **Francisation des dessins, achevée** (15/08/2026, feuille d'arbitrage nº 3).
  L'inventaire a été refait par mesure sur la version **réellement composée** de
  chaque dessin — 861 couples (classe, dessin), 418 mots distincts extraits des
  seules zones de texte composé. Il a montré que le périmètre n'était pas de 24
  dessins mais de **93**, et surtout que **39 d'entre eux étaient des dessins
  forkés affichant encore de l'allemand dans les PDF a.2 livrés** :
  `Wert`, `Distanz`, `Mischer`, `Koaxialkabel` ne figuraient dans aucune des
  deux détections de la sonde, qui rendait `rc=0`.
  - Le plus visible : le dessin **1092** composait « 2. AM de 1 : Einton
    moduliert Amplitude de la porteuse ». Le dessin **996**, forké sur
    8 782 lignes, n'avait vu traduire que « Höhe » : sa légende portait encore
    *Winter Nacht, Sommer Tag* et son axe *Distanz [km]* voisinait avec un axe
    *Hauteur [km]*. Les dessins **434** et **435** affichaient « Auf le Signal
    perturbateur abgestimmt », moins lisible que l'allemand d'origine.
  - Traitement par **remplacements littéraux comptés** (chaîne exacte vers
    chaîne exacte, échec fatal sur écart de comptage), et non par substitution
    mot à mot — celle-ci étant justement la cause des libellés mixtes.
  - Dictionnaire établi par **comptage dans les 387 sections traduites**
    (1,94 M caractères) : *mélangeur* 117 contre *mixeur* 0, *atténuateur* 52
    contre *affaiblisseur* 0. `Treiber` → « Étage pilote » et `Stromrichtung` →
    « sens physique du courant » ont été réglés par un précédent déjà composé
    dans les livres, ce qui vaut mieux qu'un comptage.
  - Six arbitrages tranchés par Pierre : `Verbraucher` → charge ·
    `Einton`/`Zweiton` → un ton / deux tons · `Netzteil` → alimentation
    secteur · `Ort` → position · `Langwelle`/`Mittelwelle` → ondes longues /
    ondes moyennes · `Frequenzgemisch` → mélange de fréquences.
  - Deux angles morts trouvés en chemin : le texte en **mode mathématique**
    (dessin **488**, `$\mathrm{Audioverstärker}$`, `NF` passé à `BF`) et le
    **symbole `ü`** du rapport de transformation (dessins 260, 303, 315),
    remplacé par `m`.
  - **222 dessins forkés** au total, tous compilés isolément sans erreur avant
    toute recompilation de livre, tous enregistrés au manifeste (606 éléments
    suivis par `verifier_amont.py`, 0 dérive).
- **« CCathode » corrigé** (dessins 666, classes N et E). Un fork antérieur
  substituait `Kathode` → `Cathode` **puis** `athode` → `Cathode`, la seconde
  règle s'appliquant au résultat de la première : le livre imprimait un mot
  d'aucune langue, **depuis la a.1**, sans que la relecture l'ait relevé. Le
  libellé amont tronqué qui l'a rendu possible est consigné en défaut amont
  (`docs/defauts-amont.md` §5).
- **Le symbole `ü` du rapport de transformation remplacé par `m`** — 18
  occurrences dans 5 sections (A : `uebertrager_2` 10, `antennenformen_3` 2,
  `brueckengleichrichter` 1, `mantelwellen_2` 1 · E : `uebertrager_1` 4).
  Un `ü` **nu** en mode mathématique est composé dans l'italique mathématique,
  qui n'a pas le glyphe : il **disparaissait du PDF** sans erreur de
  compilation. Mesuré au journal — `Missing character U+00FC` sortait 17 fois
  en classe A et 5 fois en E. Le cas le plus grave n'était pas celui qui avait
  été relevé en a.1 : dans `uebertrager_2`, **la formule centrale du chapitre
  sur les transformateurs s'imprimait sans son membre de gauche**, et
  `antennenformen_3` donnait « un rapport de spires **()** de 1:7 ».
  Dérogation à la règle « formules `$…$` verbatim » assumée par Pierre, et
  cohérente avec la décision du même jour sur les dessins 260, 303 et 315 : sans
  elle, les figures auraient dit « m » et le texte rien. Le remplacement n'a eu
  lieu que dans les spans `$…$` — le commentaire allemand `prüfen` et l'ident
  de photo `Brückengleichrichter` sont intacts. Détail dans
  `docs/defauts-amont.md` §2.
- **`$\text{Ordnung}=m+n$` → `$\text{Ordre}=m+n$`** validé, et la légende
  « 3. Ordnung » du dessin 1096 traduite en « ordre 3 ». La décision, en
  suspens au §9 depuis plusieurs sessions, est close ; la dérogation à la règle
  « math verbatim » est assumée.

- **Relecture de la classe E, feuille d'arbitrage nº 4** (15/08/2026). Dix points
  relevés par Pierre sur le livre E, tous reproduits et leur cause mesurée, puis
  cherchés systématiquement en N et A.
  - **Nombres gras dans les énoncés** (v0.19, ci-dessous). Deux réglages
    seulement sur les dix touchaient les trois livres ; c'est le principal.
  - **Dessin 942** : « Bobine à noyau de ferrite » (25 caractères contre 20 à
    « Spule mit Ferritkern ») faisait se toucher les libellés voisins. Passés
    sur deux lignes.
  - **Dessins 911 et 96** : « Traitement numérique du signal » sortait de son
    encadrement, dont la largeur est fixée. Texte sur trois lignes en un seul
    nœud centré, boîte élargie. *Première tentative écartée* : deux nœuds
    ancrés au nord et au sud se chevauchaient, la boîte n'ayant pas la hauteur
    de trois lignes — vu à l'image, la compilation sortant en `rc=0`.
  - **Dessin 666** : « Anode » et « Cathode » écrits en entier. Le dessin porte
    un aide-mémoire où les tracés rouge et bleu forment un **A** et un **K** que
    le texte complète (*A*+*node*, *K*+*athode*). Le procédé ne survit pas au
    français, *Cathode* ne commençant pas par K.
  - **Dessins 434 à 437** (classe A, défaut non signalé, trouvé en cherchant les
    équivalents) : le livre affichait « 1/2 **le Longueur** d'onde » et « **le
    Fréquence** perturbatrice », l'amont « 1/2 der Wellenlänge / der
    Störfrequenz » ayant subi la substitution mot à mot du 14/08. Corrigé, puis
    **les libellés ancrés à l'est** : le français, plus long que l'allemand,
    chevauchait le circuit. Le texte croît désormais vers la gauche et ne peut
    plus l'atteindre.
  - **`spannungsteiler_1`** : point parasite avant un deux-points, reproduit de
    l'amont (`Formelsammlung finden.:`). Corrigé côté français.
  - **Préservés sur décision de Pierre** : l'espace fine avant `!` et `?`
    (babel applique la règle de l'Imprimerie nationale — 0,5 unité contre 1,0
    avant `:` ; ce n'est pas un bogue), l'absence de point devant les formules
    hors texte (usage allemand constant, 16 cas en E et 26 en A), et
    l'abréviation « OW » d'*Oberwellen*, que les légendes françaises emploient
    déjà.
  - **Une entrée de `docs/defauts-amont.md` rétractée** : le §5, écrit le matin
    même, qualifiait à tort l'aide-mémoire du dessin 666 de « libellés
    tronqués » et proposait de le signaler au DARC. Conclusion tirée du source
    sans regarder la figure. L'entrée est conservée sous forme rétractée.

- **Édition combinée NEA compilée pour la première fois** (15-16/08/2026) :
  **808 pages**, 384 sections, 1 751 questions, 805 dessins. Contrôles du §4
  conformes du premier coup, 4 références « ?? » — les quatre orphelines amont
  cumulées, rien de nouveau. Les compteurs de clamp cumulent proprement (948
  figures, 10 tableaux, 7 formules), ce qui confirme qu'aucun dessin n'est
  traité différemment en édition combinée. Durée : environ 1 h 15 pour cinq
  passes, contre 50 min pour la classe A seule.
  Un premier tirage avait donné 806 pages avec l'ordre `N, E, A` ; les deux
  pages d'écart viennent de `N_Ende`, dont la version A est plus longue que
  celle de N (5 497 octets contre 5 224). C'est la seule différence de contenu
  entre les deux tirages.
  - **Ordre des `--translations` arrêté : `A` en premier**, puis `E`, puis `N`.
    La portée du choix est étroite et a été mesurée : **une seule section** est
    traduite dans plusieurs classes, `N_Ende` (« Conclusion du cours »), du
    contenu français dont les trois versions renvoient chacune à l'examen de
    leur classe. Les **20 dessins forkés partagés sont identiques au contenu** —
    deux d'entre eux ne diffèrent que par leurs fins de ligne, CRLF contre LF.
  - **`vorwort` n'est pas dans le NEA.** La section est traduite et figure dans
    le livre N, mais le sommaire amont du NEA ne l'appelle pas : l'édition
    combinée perd l'avant-propos allemand. C'est aussi l'origine de
    l'avertissement « clé *vorwort* n'est pas un ident connu » de `titles.json`.

### Ajouté
- **Resynchronisation amont du 16/08/2026** — feuille d'arbitrage nº 5. C'est
  l'objectif nº 1 de la a.2, « suivre les évolutions des documents allemands »,
  concrétisé pour la première fois.
  Notre instantané a d'abord été identifié **par empreinte git** et non par la
  date des fichiers : ses 385 sections sont byte pour byte l'amont au commit
  `a74ed171`. Cela a corrigé le périmètre annoncé la veille — **23 commits et
  23 sections, non 28 et 28**. Cinq sections données pour en retard étaient
  déjà à jour, dont `antennenformen_3`, présentée comme le plus gros morceau du
  chantier.
  **22 sections traduites** (21 en A, 1 en E), environ 3 340 mots de prose
  allemande, dont ~1 900 inédits. **15 figures** nouvellement appelées, avec
  leurs légendes. **2 tableaux** amont neufs (`a_rg58`,
  `a_kabel_phasenverschiebung_table`). Aucune question perdue ni gagnée : les
  neuf mouvements sont des déplacements entre sections, la classe A reste à
  717 questions.
- **2 dessins forkés et francisés** : 1106 (« Richtantenne », « Dipol ») et
  **633 (« Dipolschenkel »)**. Le second était **déjà composé dans les livres E
  et A** : le mot figurait dans les PDF a.2 relus. `sonde_dessins.py` ne l'avait
  jamais vu — la liste contenait « Dipol », mais ses frontières de mot ne
  mordent pas dans un composé. Sonde passée en **v0.3**.

- **`verifier_traduction.py` (v0.1)** — mécanise les huit contrôles du §5 :
  marqueurs DARCdown (nombre, nature **et ordre**), formules verbatim,
  séparateurs, puces, commentaires, légendes sans « : », accents nus en mode
  mathématique, sonde anti-germanisme. C'est lui qui a fait remonter l'erreur
  des 6,25 mV ci-dessous.
  Il documente honnêtement **trois limites**, chacune payée par un faux
  positif : il ne voit pas une prose périmée (sur 21 sections en retard il en
  a signalé 19) ; il compte un ajout français hors encart `<france>` comme un
  écart ; et il prend une **glose allemande volontaire** pour un germanisme —
  dans `q_schluessel`, le mot allemand porte le moyen mnémotechnique du code Q,
  « grande puissance (gr*o*ße Leistung) » expliquant le O de QRO.
  État mesuré au 17/08 sur 386 sections : **345 conformes, 2 dérogations,
  39 écarts préexistants** non analysés, dont un commentaire amont réellement
  perdu dans `antennen`.

### Corrigé
- **`digital_analog_umsetzer` : un pas de quantification faux dans un livre
  livré.** La traduction avait perdu la phrase d'avertissement de l'amont
  (« avec 16 échelons, il n'y a que 15 pas intermédiaires »), rendu
  *Zwischenschritte* par « échelons », et affichait un pas de
  **$\qty{6,25}{\milli\volt}$ au lieu de $\approx\qty{67}{\milli\volt}$**.
  Trouvé en outillant les contrôles du §5, pas à la relecture.

### Supprimé
- **`frequenzabhaengige_stromverteilung`** (classe A), effacée en amont —
  fichier, entrée de sommaire, ligne de manifeste et titre. Ses quatre
  questions `AG203`–`AG206` sont reprises par `strom_spannung_speisung_2`, dans
  un texte neuf qui explique le phénomène au lieu de l'annoncer.

### Préservé
- **Label dupliqué `a_richtkoppler_rechts_links`** — les dessins 1109 et 1110
  déclarent le même label dans `swr_meter_2`, et le texte y renvoie deux fois.
  Préservé verbatim, légendes traduites.
- **`\qty{0,66}{\percent}`** pour le coefficient de vélocité d'un RG-58
  (tableau `a_rg58`) : erreur d'unité d'un facteur cent. Préservée, signalée.

### Modifié
- **Renommage de label `e_stromverteilungen` → `a_stromverteilungen`**, adopté
  sur **les deux lignes** — la figure et le renvoi. L'amont n'avait renommé que
  la figure ; comme `strom_spannung_speisung_1` n'est pas au sommaire de la
  classe A, le renvoi y pendait et **aurait fait passer la classe A de 3 à 4
  `??`**. Vérifié après coup : la référence a disparu de la liste des
  orphelines. Dérogation assumée à « marqueurs identiques à l'amont ».
- **`compiler.bat` : l'interpréteur Python est désormais essayé, pas supposé.**
  Chaque candidat (`OHM_PYTHON`, venv du générateur, `py -3.14/-3.13/-3.12`,
  `python`) doit prouver qu'il importe `mistletoe` à une version ≥ 3.12.
  L'ancienne règle fonctionnait ici — le venv `uv` du générateur est bien en
  place — mais son repli était un piège : sur une machine sans venv, elle
  retenait le `python` du PATH sans le vérifier, qui est ici celui d'Inkscape,
  en 3.9 et sans `mistletoe`.
- **`build_book.py` v0.21 : `\qty{5}{8}` → `\ensuremath{\frac{5}{8}}`.**
  Troisième défaut de la famille des v0.14 et v0.16 — une construction siunitx
  que l'amont n'écrit pas comme il la pense — mais le premier où l'erreur porte
  sur le **nombre et l'unité à la fois** : « 8 » y est passé comme unité de
  « 5 ». Cas amont : la légende du dessin 650, appelée par
  `elektrische_verlaengerung_verkuerzung` depuis le refactor du 14/08. Le corps
  de la **même section** écrit pourtant `\frac{5}{8}\lambda` trois fois — la
  coquille est certaine.
  **Mesuré sur document réduit puis extraction du PDF : la compilation réussit
  sans erreur et la légende compose « 58λ »**, barre de fraction perdue. Même
  signature que la v0.16 : aucune alerte, un rendu faux.
  `\ensuremath` plutôt qu'un `\frac` nu, parce que `\qty` s'emploie aussi hors
  mode mathématique dans le corpus, où un `\frac` nu ferait échouer la
  compilation ; vérifié dans les deux modes.
  **La portée a été mesurée avant d'écrire la règle**, et c'est ce qui l'a
  gardée étroite. Les `\qty{}{}` douteux du corpus se rangent en quatre
  familles, dont **deux seulement composent faux** :

  | famille | exemple | rendu | verdict |
  | --- | --- | --- | --- |
  | unité numérique | `\qty{5}{8}` | « 58 » | **cassé** — traité ici |
  | unité macro | `\qty{0.625}{\lambda}` | « 0,625 » | **cassé** — v0.16 |
  | unité vide | `\qty{30}{}` | « 30 » | sain |
  | unité en texte nu | `\qty{10}{dB}` | « 10 dB » | sain |

  Les **71 occurrences** de la dernière famille (`\qty{0,3}{V}`, `\qty{-5}{dBm}`
  dans 25 dessins) rendent exactement comme leur équivalent en macro siunitx :
  les convertir n'aurait rien corrigé et aurait touché des dessins déjà livrés.
  Elles restent en l'état. Neuf cas de test couvrent la règle, dont **quatre
  `\qty` légitimes qu'elle ne doit pas toucher**.
  Décision de Pierre du 16/08/2026 : appliquer la règle **et** corriger la
  légende côté français, les deux. La source amont n'est pas touchée.
- **`build_book.py` v0.20 : filigrane de la page de titre empilé.** Le bandeau
  de droite fait 0,34 de la largeur du papier, soit 71 mm en A4. La v0.9
  réduisait le corps du filigrane à mesure — 220 pt pour une lettre, 150 pour
  deux, 105 pour trois. **Mesuré sur épreuve : « NEA » à 105 pt débordait
  encore**, le N mordant sur la zone blanche à gauche et le A se faisant couper
  au bord droit. Dès deux lettres, elles sont désormais empilées une par ligne,
  centrées sur l'axe du bandeau et calées en haut, à 150 pt — lisibles à
  l'endroit, et sans débordement. Une lettre seule est inchangée.
  L'ancien gabarit ne pouvait faire varier que le corps et le texte, jamais
  l'ancrage ni la position : le nœud entier est maintenant construit côté
  Python. Trois dispositions ont été composées et comparées sur épreuve — à
  plat, pivotée à 90°, empilée — avant la décision de Pierre.
- **`build_book.py` v0.19 : nombres gras dans les énoncés de question.** Une
  ligne, pour un défaut qui touchait **418 énoncés** — N 102, E 122, A 194, soit
  un sur quatre. Le parseur amont rend « 230 V » par « `$230$\,V` », et le mode
  mathématique n'hérite pas du gras du texte.
  Le diagnostic a d'abord visé la définition de `\Question` ; elle était hors de
  cause. **L'amont demande déjà le gras mathématique**
  (`\newkomafont{questiontext}{\bfseries\boldmath}`), mais `settings.tex` charge
  `unicode-math` sans déclarer de version mathématique grasse : `\boldmath` est
  alors sans effet, **et sans le moindre avertissement**. Correctif :
  `\setmathfont[version=bold, FakeBold=2]{Libertinus Math}` après
  `\input{settings.tex}` — Libertinus Math n'ayant pas de fonte grasse compagne,
  le gras est synthétique. Vérifié sur document réduit avant application, puis
  dans le livre (question NA212, classe N).
- **`sonde_dessins.py` v0.2** : la liste de mots reçoit les termes de la feuille
  d'arbitrage nº 3. « Signal », « Filter » et « Band » ont été essayés puis
  **retirés** — ils sont aussi français et produisaient du bruit ; « Tag » et
  « Ort » sont écartés pour la même raison.
- **`verifier_amont.py` v0.3 : détection des forks absents du manifeste.** Le
  script ne comparait l'amont qu'aux entrées **déjà** enregistrées ; un fork
  créé sans `enregistrer` lui était donc entièrement invisible, et n'aurait
  **jamais** été signalé en dérive. Trois dessins de la classe A (260, 303, 315)
  étaient dans ce cas, forkés après un `initialiser` : `verifier` répondait
  « 261 éléments suivis, 0 dérive » sans rien dire. Le script compte désormais
  les fichiers réellement présents dans `dessins/` et `sections/` — c'est le
  dossier qui fait foi, le manifeste n'étant que sa mémoire — et sort en `rc=1`
  sur tout fork non suivi. Testé sur les trois cas : arbre propre (`rc=0`), fork
  jetable non enregistré (`rc=1`, signalé), retour à l'état propre (`rc=0`).

### Connu
- Les tableaux à colonne `X` échappent au clamp : `tabularx` fixe leur largeur
  à `\linewidth`, si bien que la mesure est toujours conforme même quand le
  contenu déborde. Ces cas se corrigent à la source, pas dans la classe.
- ~~**24 dessins affichent encore de l'allemand**~~ — **traité le 15/08/2026,
  et le compte était très en deçà de la réalité** : voir *Corrigé* ci-dessus.
- `sonde_dessins.py`, même enrichie, **lit le source TikZ et non le PDF**, et sa
  détection reste une liste de mots. Elle donnera toujours un plancher. Le
  contrôle qui a réellement trouvé les 39 défauts — extraction des zones de
  texte composé, puis relecture — est reproductible (méthode décrite au §4 de
  `docs/ANALYSE-DESSINS.md`) mais n'est pas outillée au dépôt.
- **La classe A passe de 3 à 4 notes de marge rétrogradées.** `schwingkreis_2`
  contient 22 formules hors texte ; la redéfinition de `displaymath` coûte
  environ 1 pt à chacune, et la note franchit le seuil de 23 pt. Pas d'erreur de
  compilation — le garde-fou la compose dans le corps, en boîte sécable — mais
  une section change de mise en page.

---

## a.1 — 14 août 2026

**Première release publiée.** Les trois classes portent désormais un numéro de
version commun. Les versions par classe antérieures (N v0.9, E v0.9, A v1.2)
restent consignées plus bas à titre historique.

| Classe | Sections | Questions | Encarts | Pages |
| ------ | -------: | --------: | ------: | ----: |
| N | 131 | 571 | 55 | 254 |
| E | 103 | 462 | 6 | 206 |
| A | 153 | 717 | 5 | 372 |

### Ajouté
- **Avant-propos et remerciements** dans les trois livres, en chapitres non
  numérotés inscrits au sommaire. C'est ce qui distingue `a.1` des versions par
  classe qui précèdent, et ce qui explique environ deux pages de plus chacune.
- Squelette de dépôt public : README, LICENSE, NOTICE, CONTRIBUTING,
  GUIDE-GITHUB, `.gitignore`, `docs/defauts-amont.md`.
- **Suivi de la dérive amont étendu aux sections.** `verifier_amont.py` suit
  513 éléments — 126 dessins forkés et 387 sections traduites — en comparant
  l'empreinte SHA-256 de l'original allemand à celle enregistrée. Il remplace
  `verifier_dessins.py`, qui ne couvrait que les dessins.

### Modifié
- **Resynchronisation de quatre sections de classe A** sur la dérive amont :
  `antennenformen_3`, `photovoltaik`, `polarisation_3`, `remote_station`. Du
  contenu allemand ajouté en amont depuis notre traduction manquait au livre
  français sans qu'aucun signal ne le révèle.
- Paginations relevées sur amont à jour : 254 · 206 · 372.
- `compiler.bat` localise seul les dépôts amont et l'interpréteur, au lieu de
  chemins codés en dur.

### Corrigé
- **Les pièces liminaires manquaient à toute compilation lancée par
  `compiler.bat`** : l'option `--front-matter` n'y figurait pas.
- `build_book.py` v0.16 — `\qty{0.05}{\lambda}` : `\lambda` n'étant pas une
  unité siunitx, le glyphe disparaissait du PDF sans la moindre erreur, et le
  lecteur lisait « au moins 0,05 », sans unité.
- Détection de Ghostscript en 32 bits, dont l'exécutable console porte un autre
  nom que celui de la version 64 bits.
- Le décompte des références non résolues se fait désormais dans le PDF et non
  dans le journal, qui ne conserve que la dernière passe et sous-compte.

### Préservé
- **Référence orpheline `a_zeppelinantenn`** dans `antennenformen_3` : l'ident
  est tronqué en amont, le dessin déclarant `a_zeppelinantenne`. Sort en `??`,
  côté allemand comme côté français.
- **`$ü = 1:7$`** dans la même section : un caractère accentué nu en mode
  mathématique est composé dans l'italique mathématique, qui n'a pas le glyphe.
  L'umlaut disparaît du PDF, dans les deux langues.

### Connu
- **Discordances texte / figure.** Les indices allemands des formules ont été
  francisés dans le corps du texte, mais tous les dessins TikZ amont ne le sont
  pas encore : **126 dessins francisés sur 403 référencés** par les sections
  traduites (N 81 · E 156 · A 199). Exemple : le dessin 1082 affiche
  « Taktgenerator » là où le texte écrit `f_horloge`.
- **20 dessins à double citation.** Ils sont appelés à la fois par une section
  et par une question d'examen. Les franciser modifierait simultanément une
  illustration officielle de la BNetzA — arbitrage en attente.
- Terminologie en attente de validation : rendu de l'acronyme ERP,
  `\text{Ordnung}` dans une formule, indice `P_\mathrm{S}` non résolu.
- Trois notes de marge de la classe A dépassent la hauteur de colonne et sont
  rétrogradées dans le corps du texte par le garde-fou prévu à cet effet.

---

## Classe A

### v1.2

#### Ajouté
- Traduction française complète : 153 sections, 717 questions.
- 5 encarts « En France ».
- 368 pages, pagination paire garantie pour un dos carré collé.

#### Connu
- Dessins 1096 et 687 : dimensions hors gabarit non résolues. Le clamp de
  `\DARCimage` ne borne que la largeur.

---

## Classe E

### v0.9

#### Ajouté
- Traduction française complète : 103 sections, 462 questions.
- 6 encarts « En France ».
- 202 pages.

#### Corrigé
- Dessin 202 (diagramme d'affaiblissement des câbles) : l'axe pgfplots fixait
  ses propres dimensions, 21 × 29 cm, que l'autoscale amont n'atteint pas.
  Placée en note de marge, la figure devenait inplaçable ; `marginfix` perdait
  cette note et toutes les suivantes, et la classe E ne compilait plus du tout.
  Le dessin est désormais précompilé isolément à 52 mm et substitué par un
  `\includegraphics`.

---

## Classe N

### v0.9

#### Ajouté
- Traduction française complète : 131 sections, 571 questions.
- 55 encarts « En France » — la classe N concentre l'essentiel des
  divergences réglementaires.
- 252 pages.

#### Modifié
- Deux points corrigés par rapport à la documentation radioamateur
  francophone courante :
  - **Seuil d'urbanisme porté de 2 m² à 5 m²**, en application du décret
    n° 2024-1023 du 13 novembre 2024, pour les demandes déposées à compter du
    1<sup>er</sup> décembre 2024.
  - **Attribution des indicatifs fondée sur l'adresse de la station
    déclarée**, et non sur le domicile fiscal, depuis l'arrêté du
    2 mars 2021.
- Mention du droit d'opposition à la publication dans l'annuaire ANFR
  (« liste orange »), instauré par le même arrêté.

---

## Défauts amont préservés

Constatés dans les sources allemandes, **volontairement non corrigés** dans
l'œuvre dérivée, consignés dans `docs/defauts-amont.md` et destinés à être
signalés au DARC :

- 20 libellés dupliqués ;
- 5 légendes cassées par un caractère `:` — le parseur amont impose
  `caption = [^:\]]+` ;
- 5 références orphelines, dont `a_zeppelinantenn` relevée le 14/08/2026 ;
- défauts d'emploi de siunitx et coquilles diverses ;
- syntaxe `\tikzstyle{…};` dépréciée, 22 occurrences sur 21 dessins.

---

## Historique du générateur

Le journal détaillé de `build_book.py` figure dans l'en-tête du script
lui-même, où chaque version documente le défaut qu'elle corrige et sa cause
racine.
