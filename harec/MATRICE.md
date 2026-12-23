# Matrice de l'ouvrage HAREC — A5 noir et blanc, 260 pages

> **Proposition du 22/10/2026, à arbitrer par Pierre.** Elle suit le plan de
> l'annexe I de l'arrêté du 21/09/2000 (version en vigueur,
> [`PROGRAMME.md`](PROGRAMME.md)), et ses **poids** suivent la banque Exam'1
> (§ 1). Les colonnes « disponible » sont **mesurées** sur le corpus traduit,
> chaque section de [`programme.json`](programme.json) n'étant comptée qu'une
> fois. Les colonnes « cible » sont **estimées** : elles seront recalées sur
> le pilote compilé.

## 1. Ce que dit la banque Exam'1

**Source :** `https://exam1.r-e-f.org/assets/questions.json`, version du
30/09/2026, **2 961 questions** en 20 thèmes, lue le 22/10/2026.

**Licence CC BY-NC-SA, incompatible (§ 7 de CLAUDE.md).** On n'en tire que
des **comptes et des natures de questions** pour orienter les priorités.
Aucun énoncé, aucune réponse ni aucun libellé n'est repris, ni ici ni dans
le livre.

La banque mêle des questions reconstituées à partir de comptes rendus de
candidats et des questions « maison ». Elle sert d'**indicateur** de ce qui
tombe à l'examen, pas de mesure exacte.

### Épreuve de réglementation : 1 085 questions

Hors 175 exercices générés (préfixes 50, 60 et 70 : épellation, indicatifs,
code Q) et hors le thème « entraînement » (361 questions mêlées).

| thème Exam'1 | part | réponses chiffrées | → chapitre |
| --- | ---: | ---: | --- |
| indicatifs français et préfixes européens | **19,7 %** | 5 % | I.1 / I.2 |
| sanctions, examen, perturbations, bande passante | 14,7 % | 31 % | I.2 / I.3 |
| définition et autorisation des classes d'émission | 13,7 % | 44 % | I.2 |
| teneur des messages, matériel obligatoire, exposition | 11,8 % | 12 % | I.2 / I.3 |
| gammes d'ondes, décibels, CEM, protection | 10,0 % | 39 % | I.3 |
| adaptation, ROS, affaiblissement linéique | 9,1 % | 74 % | I.4 |
| caractéristiques des antennes, longueur d'onde | 8,1 % | 26 % | I.4 |
| table d'épellation | 6,7 % | 0 % | I.5 |
| code Q | 6,2 % | 1 % | I.5 |

### Épreuve technique : 1 340 questions

| thème Exam'1 | part | réponses chiffrées | schéma cité dans l'énoncé (minimum) | → chapitre |
| --- | ---: | ---: | ---: | --- |
| antennes, couplage, propagation, lignes | **15,4 %** | 55 % | 13 % | II.6 |
| transformateurs, ampli op, filtres RC, LC, RLC | **15,3 %** | 74 % | 31 % | II.2 / II.3 |
| électricité de base | 12,1 % | 75 % | 17 % | II.1 |
| synoptiques d'émetteurs et de récepteurs | 10,6 % | 6 % | 18 % | II.4 / II.5 |
| condensateurs et bobines | 9,7 % | 81 % | 7 % | II.2 |
| diodes et transistors, classes d'amplification | 8,5 % | 49 % | 29 % | II.2 / II.3 |
| rôle des étages HF, haut-parleur, micro | 8,2 % | 22 % | 11 % | II.4 / II.5 |
| courants alternatifs | 8,2 % | 86 % | 16 % | II.1 |
| groupements de résistances | 6,8 % | 96 % | 35 % | II.3 |
| code des couleurs des résistances | 5,1 % | 96 % | 49 % | II.2 |

Chaque question est servie comme une image (« carte » de 770 × 350 pixels,
comme à l'écran de l'examen). La colonne « schéma » ne compte donc que les
énoncés qui **nomment** un schéma : c'est un minimum.

### Ce que cela change pour le livre

1. **La réglementation, c'est d'abord du droit français et des tableaux.**
   Indicatifs, classes d'émission, sanctions et teneur des messages font
   **60 %** de l'épreuve. La première matrice leur donnait 26 pages sur 72 ;
   les brouillages et les antennes, à 17 % des questions, en avaient 42.
   **Rééquilibré ci-dessous.**
2. **La technique, c'est du calcul.** Les trois quarts des questions de
   théorie ont une réponse chiffrée, sur des énoncés très courts (12 à
   22 mots). Chaque chapitre technique porte donc des **encadrés
   « méthode »** (formule, exemple chiffré, ordre de grandeur à retenir),
   pris sur le budget de prose et non en plus.
3. **Les synoptiques pèsent 19 %** (synoptiques et rôle des étages). Il faut
   des schémas-blocs nets, lisibles en gris, et appris étage par étage.
4. **Le corpus ne couvre pas tout.** L'ampli op et le haut-parleur/micro
   sont présents dans la banque mais absents du texte de l'annexe : à
   traiter brièvement (l'ampli op existe dans `integrierte_schaltkreise`). Les
   classes d'émission et les indicatifs français sont **à écrire** sur
   sources officielles (CRT-43 et UIT pour la désignation, arrêtés pour les
   autorisations).
5. **Calculatrice : une calculatrice de type collège est autorisée**
   (information de Pierre, 29/10/2026 ; le texte de l'arrêté n'en dit rien).
   Les encadrés « méthode » s'appuient donc sur elle (racine, sinus en
   degrés, puissances de 10), en gardant les ordres de grandeur de tête
   (décibels ronds, ×2 = 3 dB, doubler la distance = +6 dB) pour vérifier
   le résultat. **Source officielle à citer avant publication** (page
   « examen » de l'ANFR).
6. **Questions d'entraînement** dans le même format que l'examen : énoncé
   court, quatre réponses, majorité chiffrée en technique.

## 2. Hypothèses de densité (estimées)

- Page de prose A5, corps 10 : **≈ 450 mots**.
- Figure : **⅓ de page** en moyenne, en tenant compte de la borne de 0,6 de la largeur pour les
  figures des notes de marge (document réduit du 22/10).
- Photos : très peu, car elles passent mal en gris. Elles sont comptées avec les figures.
- Rappel de la feuille nº 12 : l'estimation peut se tromper de moitié.
  **Le pilote décide.**

## 3. Vue d'ensemble

| bloc | pages | part |
| --- | ---: | ---: |
| liminaires (titre, mentions, avant-propos, l'examen mode d'emploi, sommaire) | 12 | 5 % |
| **Partie I — Réglementation** (épreuve 1 : 20 questions, 15 min) | **72** | 28 % |
| **Partie II — Technique** (épreuve 2 : 20 questions, 30 min) | **138** | 53 % |
| **Partie III — Entraînement** (2 examens blancs et corrigés) | 30 | 12 % |
| annexes (formulaire, bandes) et index | 8 | 3 % |
| **total** | **260** | 260 % 4 = 0 |

## 4. Partie I — Réglementation (annexe I, 1re partie)

| ch. | titre | poids Exam'1 | disponible | pages | figures | mots cibles | à écrire |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| I.1 | Réglementation internationale | ~10 % | 8 100 | 12 | 4 | 3 500 | art. 25 du RR, rés. 640 ; **tableau des préfixes européens** |
| I.2 | Réglementation nationale | **~50 %** | **0** | **26** | 0 | 9 000 + 6 p. de tableaux | **tout** : certificat, examen, sanctions, indicatifs français, classes d'émission et autorisations, bandes et puissances, teneur des messages, matériel obligatoire |
| I.3 | Brouillages et protections | ~13 % | 18 600 | 12 | 8 | 4 000 | exposition du public : textes français à vérifier |
| I.4 | Antennes et lignes | ~17 % | 14 900 | 16 | 14 | 4 600 | boîte d'accord à rassembler |
| I.5 | Code Q et alphabet | ~13 % | 1 700 | 6 | 0 | tableaux et exercices | encarts France de N à reprendre |
| | **total I** | | **43 300** | **72** | **26** | **≈ 21 100** | |

Les poids sont approximatifs, parce que deux thèmes Exam'1 chevauchent deux
chapitres (sanctions et perturbations, teneur des messages et exposition).

## 5. Partie II — Technique (annexe I, 2e partie)

| ch. | titre | poids Exam'1 | disponible | pages | figures | mots cibles | à écrire |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| II.1 | Électricité, électromagnétisme, radioélectricité | ~20 % | 23 400 | 28 | 24 | 8 100 | encadrés « méthode » |
| II.2 | Composants | ~22 % | 16 300 | 28 | 24 | 8 100 | tube électronique ; code des couleurs en exercices |
| II.3 | Circuits | ~20 % | 20 400 | 28 | 30 | 7 700 | Foster-Seeley ; ampli op (bref) |
| II.4 | Récepteurs | ~10 % | 6 400 | 13 | 12 | 3 800 | calibrateur à quartz ; haut-parleur |
| II.5 | Émetteurs | ~9 % | 7 700 | 13 | 12 | 3 800 | microphone |
| II.6 | Propagation et antennes | ~15 % | 11 000 | 20 | 20 | 5 500 | affaiblissement en espace libre, guides d'ondes |
| II.7 | Mesures | ~4 % | 7 300 | 8 | 6 | 2 500 | ondemètre à absorption |
| | **total II** | | **92 400** | **138** | **128** | **≈ 39 500** | |

## 6. Partie III — Entraînement

| | contenu | pages |
| --- | --- | ---: |
| III.1 | Examen blanc nº 1 : 20 questions de réglementation + 20 de technique | 10 |
| III.2 | Examen blanc nº 2 : même composition | 10 |
| III.3 | Grilles de réponses et corrigés commentés, barème en vigueur (+1 / 0) | 10 |

**Questions écrites par nous**, dans le format de l'examen : énoncé court,
quatre réponses mélangées (mécanisme du CIR 2), réponses chiffrées en
majorité pour la technique. La répartition par thème suit les parts du § 1.
Les questions de technique peuvent être adaptées du catalogue allemand
(CC BY 4.0), jamais d'Exam'1.

## 7. Totaux

| | disponible | retenu |
| --- | ---: | ---: |
| mots de prose | 135 700 | **≈ 60 600** (45 %) |
| figures | 402 | **≈ 154** (38 %) |
| pages de cours | — | 210 |

## 8. Points à arbitrer

> **23/12/2026 — partie III, liminaires et formulaire rédigés : le manuel
> est complet et compilé, il reste à le faire relire.**
> Chapitres 13 et 14 (deux examens blancs, 80 questions neuves RE101 à
> TE220), 15 (corrigés commentés), 16 (formulaire) ; `avant-propos.md` et
> `mode-emploi.md`. **Source unique des examens : `harec/examens.py`** ;
> ne jamais retoucher à la main les `harec_blanc*`, `harec_corrige*` ni
> `examens-blancs.json`. `--verifier` rend rc=1 s'ils divergent.
> Bonne réponse en A dans la source, mélange du moteur : 80 lettres de la
> grille = `corrige-HAREC.txt` ; au plus 7 fois la même lettre par épreuve.
> Réponses chiffrées recalculées une seconde fois à part.
> **Document réduit** (42 p., liminaires et chapitres 13 à 16) : 0 erreur,
> 0 débordement, 0 référence indéfinie, 0 question ni figure coupée,
> 0 page en couleur, 3 « Missing character » de nullfont (bénin). Relu
> sur épreuve : `build-HAREC-gen/reduit-III.pdf`. Les 125 sections déjà
> compilées ressortent identiques.
> **Livre complet compilé le 23/12 (4 h 31 → 4 h 43, accord de Pierre) :
> 252 pages** (252 % 4 = 0) pour 260 visées ; partie III p. 215-242,
> formulaire p. 243, index p. 249. 0 erreur, 0 référence indéfinie,
> 0 « ?? », 0 note de marge trop haute, 80 questions et 147 figures dont
> 0 coupée, 0 page en couleur. 20 débordements, aucun dans les pages
> neuves (11 × 0,34 pt à la table des matières, 8,4 pt au plus).
> 22 « Missing character » de nullfont. Compressé : 1,87 Mo.
> `verifier_figures.py` ne connaît pas HAREC (rc=2) : figures mesurées
> dans le `.aux`.
> **À valider par Pierre :** l'avant-propos (non signé) ; la calculatrice,
> dont aucune page de l'ANFR lue ne dit si elle est permise (le mode
> d'emploi renvoie au centre d'examen) ; toujours la charge non rayonnante.
> **À relire par Sylvain F6DBI :** les 40 questions de technique.

> **22/12/2026 — II.7 Mesures rédigé : la partie II est complète.**
> 8 sections, ≈ 2 540 mots (2 500 visés), 6 figures (6 visées : 238,
> 1004, 1005, 576, 499, 1126 ; aucun fork neuf), 2 tableaux.
> Rubriques 7.1 et 7.2. Renvois : ROS (I.4), PEP (I.3), valeurs
> efficaces (II.1), pont de Wheatstone (II.3), essai à deux tons (II.5).
> **Écrit à neuf, absent du corpus — à faire relire par Sylvain F6DBI :**
> galvanomètre, shunt et résistance additionnelle ; classe de précision ;
> mesure d'une résistance (position du voltmètre) ; taux de modulation à
> l'oscilloscope ; ondemètre à absorption ; dip-mètre ; exemples chiffrés.
> **Contradiction relevée entre nos encarts France :** N/`dummy_load_1`
> (et I.2 ici) dit la charge non rayonnante **non obligatoire** ;
> A/`leistungsvertaerker` l'associe à l'indicateur de puissance comme
> imposée par le texte. II.7 suit N et I.2. A non corrigé : à trancher.
> **Document réduit** (11 p.) : 0 erreur, 0 débordement, 0 référence
> indéfinie, 0 pixel coloré, 1 « Missing character ; in nullfont »
> (bénin). `verifier_amont.py` 684 éléments, 0 dérive. Épreuve :
> `build-HAREC/epreuve-II7-reduit.pdf`.
> **Livre complet compilé le 22/12 (18 h 13 → 18 h 24, accord de
> Pierre) : 212 pages** (212 % 4 = 0), II.7 p. 197-208, index p. 209.
> 0 erreur, 0 référence indéfinie, 0 label en double, 0 « ?? », 0 note
> de marge trop haute, 145 figures dont 0 coupée, 0 page en couleur
> (`inkcov`). 16 débordements, **aucun dans II.7** (7 × 0,34 pt à la
> table des matières, le reste connu). Compressé : 1,67 Mo.

> **13/12/2026 — II.5 Émetteurs rédigé** (« le chapitre suivant »).
> 9 sections, ≈ 3 560 mots (3 800 visés), 12 figures (12 visées),
> 1 tableau. Rubriques 5.1 à 5.4, condensées de aufbau_sender (N),
> frequenzvervielfacher_1/2, transverter_1/2, alc, modulatoren, ssb_2/3,
> leistungsvertaerker, parasitaere_schwingungen, oszillator_spannungs-
> stabilitaet, senderausgangsleistung, unerwuenschte_aussendungen_3.
> Renvois plutôt que redites : modulations, excursion, Carson (II.1) ;
> PEP, rendement, émissions non désirées (I.3) ; plafonds (I.2) ; classes
> d'amplification, VCO (II.3) ; boîte d'accord (I.4) ; mélangeur en
> anneau, haut-parleur (II.4). L'encart France de A/leistungsvertaerker
> n'est pas repris (I.2 traite les puissances).
> **Écrit à neuf, absent du corpus — à faire relire par Sylvain F6DBI :**
> BLU par déphasage ; claquements de manipulation (flancs ≈ 5 ms) ;
> types de microphones (dynamique, électret, piézo), égaliseur et
> compresseur ; FM indirecte par la phase ; rayonnement du coffret ;
> méthodes chiffrées (changement de fréquence 9 → 14,2 MHz, ppm,
> transformateur d'adaptation, excursion après multiplication).
> **Dessins** : 914 (E) « NF » → « BF », « Balance-/modulateur » →
> « Modulateur/équilibré » ; 759 (A) et 500 (A, fork neuf) `f_OSZ` →
> `f_OSC`, comme le texte de A/modulatoren ; 155 (A, fork neuf) « NF/BB »
> → « BF ». `verifier_amont.py` 684 éléments, 0 dérive ; sonde rc=0.
> **Document réduit** (16 p.) : 0 erreur, 0 débordement, 0 référence
> indéfinie, 0 « ?? », 0 pixel coloré, 9 « Missing character 0 in
> nullfont » (bénins, connus). Sur épreuve : 914, 843 et 1092 sortis de
> la marge (étiquettes superposées ou illisibles en A5), tableau des
> microphones réduit à deux colonnes. Épreuve :
> `build-HAREC/epreuve-II5-reduit.pdf`.
> **Livre complet compilé le 13/12 (18 h 34 → 18 h 43, accord de
> Pierre) : 200 pages** (200 % 4 = 0), II.5 p. 161-176, II.6 p. 177,
> index p. 197. 0 erreur, 0 référence indéfinie, 0 label en double,
> 0 « ?? », 0 note de marge trop haute, 139 figures dont 0 coupée,
> 0 pixel coloré. 15 débordements, **aucun dans II.5** (valeurs_efficaces
> 8,4 pt, connus, et 6 × 0,34 pt dans la table des matières) ; 18 « Missing
> character 0 in nullfont ». Compressé : `livre-HAREC-v0.1-a5-nb.pdf`,
> 1,55 Mo.

> **12/12/2026 — II.4 Récepteurs rédigé** (« le chapitre suivant »).
> 11 sections, ≈ 4 300 mots (3 800 visés), 15 figures (12 visées),
> 3 tableaux. Rubriques 4.1 à 4.4, condensées de 21 sections N, E et A
> (≈ 6 900 mots). Détecteurs et BFO de la BLU renvoyés à II.3 ;
> intermodulation, blocage et méthode de l'atténuateur à I.3.
> **Écrit à neuf, à faire relire par Sylvain F6DBI :** le calibrateur à
> quartz, le haut-parleur et le casque, le tableau du récepteur par classe
> d'émission (A1A, A3E, J3E, F3E), les montages supradyne et infradyne, la
> première FI au-dessus de 30 MHz, le facteur de forme, le canal adjacent,
> la sensibilité, la stabilité ; les niveaux de S9 en dBm sont calculés
> (−73 et −93 dBm).
> **Dessins :** les synoptiques portaient « ZF » et « NF », y compris dans
> nos forks : **corrigés dans A et E** (décision de Pierre, CHANGELOG),
> livres E et A non recompilés. Copies propres au HAREC 9806 et 9808 en
> $f_\mathrm{FI}$, le livre A gardant $f_\mathrm{ZF}$, cohérent avec son
> texte. Trois synoptiques (913, 810, 1055) **sortis des notes** : bornés à
> 0,45 de la largeur, les étiquettes du 810 se chevauchaient.
> **Document réduit** : 18 pages (13 prévues), 0 erreur, 0 « ?? »,
> 0 pixel coloré, 2 débordements de 0,6 et 1,1 pt ; 6 « caractères
> manquants » dans la *nullfont* (un « 0 », à la sortie des pages du
> mélangeur et du double superhétérodyne ; dessin fautif non identifié,
> rien de visible sur l'épreuve). Corrigés sur épreuve : 23 décimales en mode math passées
> en `\num{}` (« 3, 955 »), formules de la fréquence image en liste,
> 1 faux positif d'unité (« 2 s'écrit » lu en secondes).
> **Compilé le 12/12/2026** (accord de Pierre), v0.40, 6 min 25 :
> **184 pages** (166 avant). I.1 pp. 7-18, I.2 pp. 19-35, I.3 pp. 37-48,
> I.4 pp. 49-70, I.5 pp. 71-77, II.1 pp. 79-101, II.2 pp. 103-121,
> II.3 pp. 123-141, **II.4 pp. 143-160** (18 pages pour 13 prévues),
> II.6 pp. 161-180, index p. 181. 0 erreur, 0 référence indéfinie,
> 0 label en double, 0 « ?? », 127 figures sur 127 sans coupure (`.aux`),
> 0 pixel coloré. Débordements : ceux déjà connus, plus les 0,6 et 1,1 pt
> de II.4 ; 9 caractères manquants dans la *nullfont* (3 connus du dessin
> 45, 6 de II.4). Les dessins corrigés (ZF/NF) sont dans ce PDF.
> PDF compressé : 1,2 Mo. **184 % 4 = 0.**

> **05/12/2026 — II.3 Circuits rédigé et compilé** (demande de Pierre :
> « le prochain chapitre et compile »). 12 sections, ≈ 4 300 mots (7 700
> visés), 22 figures (30 visées), 9 tableaux. Rubriques 3.1 à 3.7,
> condensées de 33 sections E et A (≈ 22 000 mots).
> **Écrit à neuf, à faire relire par Sylvain F6DBI :** l'amplificateur
> opérationnel (inverseur, non inverseur, suiveur), le discriminateur de
> Foster-Seeley et le détecteur de rapport, les filtres en π et en T, le
> filtre à quartz.
> **Dessins écartés pour étiquettes allemandes** (défauts de nos livres A
> et E, au CHANGELOG) : 136, 140, 1091 (« A » pour *Ausgang*), 141
> (« NF », « ZF »), 153 (« NF », pourtant forké en A).
> **Document réduit** : 20 pages (28 prévues), 0 erreur, 0 débordement après
> correction (tableau des classes passé à 4 colonnes courtes, une phrase des
> détecteurs reprise), 22 figures entières, 0 pixel coloré. 3 « caractères
> manquants » dans la *nullfont* : un « 0 » égaré du dessin amont 45 (PLL),
> invisible.
> **Compilé le 05/12/2026**, v0.40, 5 min 10 : **166 pages** (146 avant).
> I.1 pp. 7-18, I.2 pp. 19-35, I.3 pp. 37-48, I.4 pp. 49-70, I.5 pp. 71-77,
> II.1 pp. 79-101, II.2 pp. 103-121, **II.3 pp. 123-141** (19 pages pour
> 28 prévues), II.6 pp. 143-162, index p. 163. 0 erreur, 0 référence
> indéfinie, 0 « ?? », 112 figures sur 112 sans coupure, 0 pixel coloré.
> *Erreur de ma part, corrigée :* une première compilation portait 3 labels
> en double (`harec_passe_bas`, déjà pris en I.3) ; renommé, recompilé :
> 0 doublon. La carte des Régions corrigée (658) est dans ce PDF.
> PDF compressé : 1,1 Mo. **166 % 4 = 2.**

> **05/12/2026 — II.2 Composants rédigé** (« le chapitre suivant »).
> 13 sections, ≈ 4 700 mots (8 100 visés), 19 figures (24 visées),
> 8 tableaux. Rubriques 2.1 à 2.7, condensées de 20 sections N, E et A
> (≈ 16 300 mots). Associations de composants, filtres, redressement et
> montages amplificateurs détaillés laissés à II.3 (tableau de synthèse des
> trois montages seulement). Résistivité déjà en II.1.
> **Écrit à neuf, à faire relire par Sylvain F6DBI :** le tube électronique
> (diode, triode, tétrode, pentode, haute tension), les portes logiques et
> leurs tables de vérité, le montage base commune, la constante de temps
> $RC$, le code R des CMS, le potentiomètre, fil de Litz.
> **Point de doctrine :** le tableau amont (A/`emitterschaltung`) donne une
> impédance d'entrée « élevée » au montage émetteur commun ; j'ai écrit
> « moyenne », valeur des manuels français. À trancher.
> **Défaut amont repéré :** E/`kondensator_1` donne
> $\varepsilon_0 = \num{0,855e-11}$ ; la valeur est $\num{0,885e-11}$
> ($\qty{8,85e-12}{\farad\per\meter}$). Le HAREC dit juste ; entrée à
> ouvrir dans `docs/defauts-amont.md` si Pierre le veut.
> **Document réduit** : 19 pages (28 prévues), 0 erreur, 0 caractère
> manquant, 0 « ?? », 19 figures sur 19 sans coupure, 0 pixel coloré,
> 1 débordement de 0,47 pt. 1 faux positif d'unité corrigé (« fort au début,
> s'annule » lu en secondes). Dessin 1075 (les FET) petit mais lisible.
> **Compilé le 05/12/2026** (accord de Pierre), v0.40, 4 min 43 :
> **146 pages** (126 avant). I.1 pp. 7-18, I.2 pp. 19-35, I.3 pp. 37-48,
> I.4 pp. 49-70, I.5 pp. 71-77, II.1 pp. 79-101, **II.2 pp. 103-121**
> (19 pages pour 28 prévues), II.6 pp. 123-142, index p. 143. 0 erreur,
> 0 caractère manquant, 0 référence indéfinie, 0 « ?? », 0 « Abb. »,
> 90 figures sur 90 sans coupure, 0 pixel coloré. Débordements : ceux déjà
> connus, plus 0,47 pt dans `harec_transistor_fet`. Les dessins 1008, 1056
> (`f_p`, « HS », « EP ») sortent désormais corrigés. **146 % 4 = 2.**
> **Même jour, dessins 868 (A) et 1008 (E) :** « NA » devient « EP »
> (émissions parasites), légendes alignées — CHANGELOG.

> **28/11/2026 — II.1 Électricité, électromagnétisme et radioélectricité
> rédigé** (« le chapitre suivant », ordre du programme). 17 sections,
> ≈ 5 600 mots (8 100 visés), 20 figures (24 visées), 9 tableaux, encadrés
> « méthode » sur chaque calcul d'examen. Rubriques 1.1 à 1.10 de
> l'annexe, condensées des traductions N, E et A (45 sections, ≈ 25 000
> mots). Renvois plutôt que répétitions : adaptation et rendement (I.3),
> PEP (I.3), polarisation (I.4), classes d'émission et plafonds de largeur
> de bande (I.2). Gammes de fréquences reprises du numéro 2.1 du RR 2024.
> **Ajouts de connaissance générale, à faire relire par Sylvain F6DBI :**
> résistivité et résistance d'un fil, blindages électrique et magnétique,
> valeur moyenne d'une alternance ($2\hat{U}/\pi$), indice de modulation
> FM, démodulation numérique (une phrase).
> **Dessins écartés, et pourquoi :** 827 et 910 portent `U_NF`
> (*Niederfrequenz*), 476 et 743 `f_T` (*Träger*) ; 869, **pourtant forké
> en A**, gardait « OW » (*Oberwelle*) — corrigé le même jour dans A
> (CHANGELOG), mais toujours écarté ici ; 847 (spectre) illisible en A5.
> **Erreur de ma part :** le 1056, pris pour la BLU à la place du 743,
> porte lui aussi « $f_\mathrm{T} = \qty{7,100}{\mega\hertz}$ » ; il est
> dans le livre compilé. Le 1008 de I.3 portait « OW ». **Les deux sont
> corrigés à la source le même jour** (`f_p`, « HS », CHANGELOG) ; le PDF
> HAREC du 28/11 les montre encore, jusqu'à la prochaine compilation. Gardés malgré un indice
> d'origine allemande : 1018 (`U_q`, `U_k`, expliqués dans le texte) et 834
> (`U_ss`, « on écrit aussi $U_\mathrm{cc}$ »).
> **Défaut amont repéré :** A/`nicht_sinus_signale` dit que la dent de scie
> contient « principalement des harmoniques de rang pair » ; elle les
> contient tous. Le texte HAREC dit juste ; entrée à ouvrir dans
> `docs/defauts-amont.md` si Pierre le veut.
> **Document réduit** : 24 pages (28 prévues), 0 erreur, 0 caractère
> manquant, 0 « ?? », 21 figures sur 21 sans coupure, 0 pixel coloré. Tableau
> comparatif des modulations ramené de 4 à 3 colonnes (40 pt de
> débordement). Restent 2 débordements de 2 et 8 pt **dans le dessin amont
> 834** (étiquettes plus larges que leur boîte, invisibles). Dessin 847
> retiré ensuite : 20 figures. *Piège vu :* dans un document réduit, les
> légendes des notes de marge sortent en « Abb. » ; le livre complet en a
> 0 (80 « Fig. ») — artefact du préambule réduit, sans effet.
> **Compilé le 28/11/2026** (accord de Pierre), v0.40, 4 min 14 :
> **126 pages** (98 avant). Le sommaire gagne deux pages et décale tout :
> I.1 pp. 7-18, I.2 pp. 19-35, I.3 pp. 37-48, I.4 pp. 49-70, I.5 pp. 71-77,
> **II.1 pp. 79-101** (23 pages pour 28 prévues), II.6 pp. 103-122, index
> p. 123. 0 erreur, 0 caractère manquant, 0 référence indéfinie, 0 « ?? »,
> 0 « Abb. », 71 figures sur 71 sans coupure, 0 pixel coloré. Débordements :
> les deux connus du dessin 834, 0,25 et 0,46 pt dans le texte, et 0,34 pt
> sur deux numéros de page à trois chiffres du sommaire. PDF compressé :
> 916 Ko. **126 % 4 = 2.**

> **21/11/2026 — I.1 Réglementation internationale rédigé** (choix de
> Pierre). 6 sections, ≈ 3 300 mots (3 500 visés), 2 figures (cartes 658
> des Régions et 656 des préfixes, cette dernière non forkée : elle ne porte
> que des préfixes), 7 tableaux. **Sources lues, aucune de mémoire :**
> RR 2024 en français (`R-REG-RR-2024-ZPF-F.zip`, 68 Mo, téléchargé sur
> itu.int avec l'accord de Pierre, extrait dans
> `C:\50ohm-fr-videos\sources\RR-2024\`) — numéros 1.56, 1.57, 1.96, 4.9,
> 5.2-5.9, 5.23-5.31, article 19 (19.5, 19.29, 19.68-19.69), article 25
> entier, 32.9, 32.13BA, 33.10-33.11, 33.33-33.34, appendice 42 (relevé en
> `appendice42.tsv`, 307 séries), résolutions 642 et 646 ; T/R 61-01
> (édition du 18/10/2024), T/R 61-02 (16/02/2024) et ECC/REC/(05)06
> (16/02/2024), lues sur docdb.cept.org et archivées dans
> `C:\50ohm-fr-videos\sources\CEPT\` ; pages de l'IARU (iaru.org).
> Les préfixes européens sont ceux de l'**annexe 2 de la T/R 61-01**
> (préfixe à employer dans le pays visité), les séries françaises celles
> de l'appendice 42. Ce que I.2 traite déjà (trois mois sans formalité,
> suffixes V et W, statuts primaire et secondaire en France) n'est pas
> répété : renvois.
> **À arbitrer par Pierre :**
> - **la résolution 640, citée par le programme de 2000, n'existe plus
>   dans le RR 2024** (le volume 3 passe de la 612 à la 642). Écrit tel
>   quel dans un encadré, avec renvoi à 25.3, 25.9A et à la résolution 646 ;
> - en Région 1, 430-440 MHz est **primaire pour l'amateur et la
>   radiolocalisation** (amateur secondaire en Régions 2 et 3 seulement) :
>   mon premier exemple disait l'inverse, corrigé sur le tableau du RR ;
> - l'association française membre de l'IARU n'est pas nommée (non
>   vérifiée sur la liste de l'IARU) ;
> - Russie et Bélarus absents de la liste de la T/R 61-01 : absents du
>   tableau, sans commentaire.
> **Document réduit** (6 sections, 1 min 27) : 12 pages pour 12 prévues,
> 0 erreur, 0 débordement, 0 caractère manquant, 0 « ?? », 0 pixel coloré.
> Tableau de l'article 25 coupé en deux (insécable, il laissait les trois
> quarts de la p. 4 vides). Reste un blanc d'environ 40 % avant le tableau
> des préfixes. Carte 656 lisible en gris, étiquettes HB9 et 9A amont un peu
> chevauchées.
> **Compilé le 21/11/2026** (accord de Pierre), v0.40, 3 min 38 :
> **98 pages** (86 avant). **I.1 pp. 5-16** (12 pages pour 12 prévues),
> I.2 pp. 17-33, I.3 pp. 35-46, I.4 pp. 47-68, I.5 pp. 69-75, II.6
> pp. 77-96. 0 erreur, 0 caractère manquant, 0 référence indéfinie,
> 0 « ?? », 51 figures sur 51 sans coupure (`.aux`), 0 pixel coloré,
> 1 débordement de 0,25 pt connu (`harec_terre_foudre`). Mise en page de
> I.1 identique au document réduit. PDF compressé : 755 Ko.
> **98 % 4 = 2.**

> **16/11/2026 — I.3 Brouillages et protections et I.5 Code Q et alphabet
> rédigés** (choix de Pierre). **I.3 :** 8 sections, ≈ 2 480 mots, 7
> figures, 2 tableaux, encadrés « méthode » (décibels de tête, puissance
> dans une charge, rendement, produits du 3e ordre, atténuateur).
> Rubriques 3.1 à 3.5 de l'annexe ; transfert maximal de puissance écrit
> à neuf. Aucune règle nouvelle : ANFR, appendice 3 du RR et plafonds en
> PEP renvoient à I.2 ; normes NF C 15-100 et NF EN 62305 reprises de
> l'encart de N/`n_blitzschutz`. Sections de conducteurs de terre de la
> norme VDE **non reprises** (pas de source française vérifiée).
> **I.5 :** 2 sections, ≈ 1 060 mots, 5 tableaux. **Libellés des
> 22 codes et table d'épellation relus sur le fac-similé du JO n° 236**
> (`C:\50ohm-fr-videos\sources\`, p. 16099-16100), table d'épellation
> vérifiée sur l'image (mots, prononciations, syllabes accentuées en
> gras). Seule retouche : « … » dans la réponse de QRG, où le JO écrit
> « est de kHz ». Graphies du JO (Écho, Fox-trot, Hôtel, Québec, Roméo,
> Zoulou) avec la remarque sur l'UIT ; pièges Alfa, Juliett, Uniform,
> Whiskey comme dans N. Le code Q tient en **trois tableaux** : en un
> seul, il dépasserait une page, et un tableau ne se coupe pas (v0.40).
> Arbre généré sans compilation : 7 figures sur 7, 6 tableaux sur 6,
> 0 label en double, 0 accent en math, 0 deux-points en légende,
> 1 faux positif d'unité corrigé (« D, F » lu en farads). **Document
> réduit** : 0 erreur, 0 pixel coloré, 19 pages (I.3 11 p. pour 12
> prévues, I.5 7 p. pour 6), tableau des échelles 1-5 retourné en quatre
> colonnes pour ne plus être réduit ; 1 débordement de 0,25 pt
> (`harec_terre_foudre`), négligeable.
> **Compilé le 16/11/2026** (accord de Pierre), v0.40, 2 min 13 :
> **86 pages** (66 avant). I.2 pp. 5-21, **I.3 pp. 23-34** (12 pages pour
> 12 prévues), I.4 pp. 35-56, **I.5 pp. 57-63** (7 pour 6), II.6
> pp. 65-84. 0 erreur, 0 caractère manquant, 0 « ?? », 49 figures sur 49
> sans coupure (`.aux`), 0 pixel coloré, 1 débordement de 0,25 pt connu.
> La p. 34 ne porte que la fin de I.3 : la resserrer ne ferait rien gagner,
> I.4 ouvrant de toute façon en page impaire. **86 % 4 = 2.**

> **07/11/2026 — I.4 Antennes et lignes rédigé** (choix de Pierre) :
> 14 sections, **≈ 3 570 mots** (24 % des 14 900 du corpus, cible 4 600),
> 21 figures, 4 tableaux, 9 encadrés « méthode » ou « attention ». Arbre
> généré sans compilation : 21 figures sur 21, 0 label en double, 0 faux
> positif d'unité, 0 accent en mode math, 0 deux-points en légende.
> **Non compilé.** À la densité du pilote (≈ 180 mots et une figure par
> page), compter **18 à 20 pages** pour 16 prévues.
>
> **Partage avec II.6 (fait sans arbitrage, à confirmer) :** I.4 garde les
> types d'antennes, leurs caractéristiques et l'usage pratique des lignes
> (coaxial et bifilaire, ROS, quart d'onde, symétriseur, boîte d'accord) ;
> le calcul de $Z_0$, le coefficient de vélocité, l'affaiblissement
> linéique et les lignes accordées restent en II.6, où I.4 renvoie par le
> titre du chapitre. La $\frac{5}{8}\lambda$ n'est que citée.
>
> **Écrit au-delà du corpus** (technique, pas réglementaire) : boîte
> d'accord (rubrique « à écrire » : filtre en pi repris de
> `impedanztransformation`, montage en T, où placer la boîte), formule
> $s = R/Z_0$ et coefficient de réflexion, pertes de polarisation croisée
> (> 20 dB, 3 dB circulaire/linéaire), rotation de polarisation en HF,
> symétriseur 4:1 du dipôle replié, impédance basse des Yagi. **À faire
> relire par Sylvain F6DBI.** Aucune règle nouvelle : PAR et PIRE renvoient
> à I.2.
>
> **Compilé le 07/11/2026** (accord de Pierre), I.2 + I.4 + II.6, A5 noir
> et blanc, v0.38, 2 min 05 : **68 pages** (68 % 4 = 0). **I.4 : pp. 21 à
> 43, soit 23 pages** pour 16 prévues (p. 44, verso blanc). 0 erreur,
> 0 note de marge trop haute, 0 caractère manquant, 0 « ?? », 42 figures
> sur 42 sans coupure (mesuré au `.aux`), 0 pixel coloré (pp. 21-43).
> 1 débordement de 12 pt (`harec_parabole`, « décimètres » non coupé) :
> phrase reformulée dans la source, **non recompilé**.
> **Densité : ≈ 155 mots par page**, moins que le pilote (180). Cause vue
> sur planche : les figures sont composées à pleine largeur et plusieurs
> occupent une demi-page ou plus (669 Marconi p. 26, 1046 p. 27, 326 et
> 51 pp. 33-34, 633 p. 41, 1100 filtre en pi p. 42). C'est le levier
> « borne des figures à 0,45 » déjà noté plus bas, plus pressant ici.
>
> **Réglé le même jour en `build_book.py` v0.39** (demande de Pierre) :
> figures des notes bornées à **0,45 de la largeur et 0,3 de la hauteur
> du bloc** (la largeur seule ne réduisait pas les dessins élancés). Bloc
> injecté en A5 seulement : arbre N régénéré **identique** à la v0.38.
> Document réduit (verticales, parabole, polarisation, adaptation, boîte
> d'accord) : 0 erreur, 0 débordement, 6 figures ramenées, 0 pixel
> coloré, **8 pages contre ≈ 12 dans le livre du 07/11**. Touche aussi
> I.2 et II.6.
>
> **Recompilé en v0.39 le 07/11/2026** (accord de Pierre), 2 min 09 :
> **62 pages** (68 en v0.38). **I.4 : pp. 21 à 40, 20 pages** (23 en
> v0.38, 16 prévues) ; **II.6 : pp. 41 à 59, 19 pages** (21) ; I.2
> inchangé (pp. 5 à 19). 0 erreur, 0 débordement (celui de la parabole a
> disparu), 0 caractère manquant, 0 « ?? », 42 figures sur 42 sans
> coupure, 36 figures ramenées par le clamp, 0 pixel coloré sur tout le
> livre. **62 % 4 = 2** : sans importance tant que le livre est incomplet.
> **Vu sur planche :** le tableau des ROS (p. 37) est séparé de sa légende,
> rejetée en haut de la p. 38. `verifier_figures.py` ne contrôle pas les
> tableaux, et le moteur ne rend pas un tableau insécable avec sa légende.
> Il reste aussi un blanc en bas de la p. 37.
>
> **Corrigé en `build_book.py` v0.40** (07/11/2026), A5 seulement : avant
> de poser un tableau, la place restante sur la page est mesurée ; s'il
> manque tableau + 5 lignes, le tableau passe à la page suivante (logique
> de `\Needspace*`), puis `\nopagebreak` après lui. **Balayage sur document
> réduit** (tableau des ROS à 30 hauteurs de page, labels dans la dernière
> ligne du tableau et dans la légende) : pénalité seule **3 séparés**,
> réserve de 3 lignes **1**, réserve de 5 lignes **0**. Arbre N identique
> à la v0.38, sections HAREC identiques.
>
> **Page de titre refaite le même jour (v0.40, HAREC seulement)** : l'aplat
> d'un tiers de page sortait en noir plein en A5 nb, le pied débordait
> dessus, « HA-REC » se coupait. Trois maquettes composées ; **Pierre
> retient la B** : bandeau étroit (0,15 de la largeur) gris moyen, « HAREC »
> vertical en blanc, sous-titre « Réglementation et technique ». Arbre N
> identique.
>
> **Recompilé en v0.40 le 07/11/2026**, 2 min 04 : **66 pages** (62 en
> v0.39). I.2 pp. 5-21 (15 → 17), I.4 pp. 23-43 (20 → 21), II.6
> pp. 45-64 (inchangé). 0 erreur, 0 débordement, 0 « ?? », 42 figures sur
> 42 sans coupure, 0 pixel coloré. Tableau des ROS et sa légende sur la
> même page (p. 40). **Coût de la règle des tableaux : 3 pages** (I.2 a
> neuf tableaux, dont plusieurs hauts, qui partent à la page suivante avec
> leur réserve de 5 lignes), plus une page blanche d'ouverture de chapitre.
>
> **Défaut repéré :** le dessin 562 (dipôle replié, non forké) porte
> $V_\mathrm{K}$ (*Verkürzungsfaktor*), là où II.6 écrit $k_\mathrm{v}$.
> Il sort ainsi dans le livre E publié. Forker le dessin toucherait E.

> **30/10/2026 — I.2 Réglementation nationale rédigé** (choix de Pierre) :
> 10 sections, **≈ 4 400 mots**, 8 tableaux, 4 encadrés « méthode » (lire un
> indicatif, faut-il déclarer sa station, retenir les puissances, décoder une
> classe d'émission). **Aucune règle nouvelle** : tout est repris des encarts
> « En France » de N, rédigés sur les textes (§ 7 de CLAUDE.md), plus le
> barème de l'art. 2 lu sur Légifrance le 22/10. Arbre généré sans
> compilation : 0 renvoi pendant, 1 faux positif d'unité corrigé.
> **Non compilé.**
>
> **Compilé le 30/10/2026 avec II.6** (accord de Pierre), A5 noir et
> blanc, 1 min 30 : **44 pages** (44 % 4 = 0). **I.2 : pp. 5 à 19, soit
> 15 pages** pour 26 prévues (≈ 4 800 mots et 9 tableaux) ; II.6 : pp. 21
> à 40, inchangé. 0 erreur, 0 débordement, 0 caractère manquant, 0 renvoi
> non résolu, 21 figures sans coupure, 0 pixel coloré, folio à 6,6 mm.
> **Corrigé sur épreuve :** le tableau des textes (§ 2.1) avait une
> première colonne rigide qui écrasait la seconde (un mot par ligne,
> 14 débordements et une page trop haute de 125 pt) — colonnes passées en
> `X` ; trois lignes reformulées ; codes (A1A, J3E, indicatifs) passés de
> `\mathrm` à `\text`, la police mathématique les composant trop petits.
> Les tableaux sont légendés « Fig. » : comportement du moteur amont, commun
> à tous nos livres. PDF : `build-HAREC/livre-HAREC-v0.1-a5-nb.pdf`.
>
> **À valider par Pierre avant publication (réglementaire) :**
> 1. décision ARCEP n° 2012-1241 : aucune modification trouvée après la
>    n° 2019-1412 (recherche du 30/10) — à confirmer sur Légifrance ;
> 2. tableau des bandes et puissances : repris de l'encart de N, à relire
>    contre l'annexe en vigueur ;
> 3. classes d'émission : j'ai ajouté **N** et **H** (1re lettre) et
>    l'exemple $\mathrm{F2A}$ d'après l'appendice 1 du RR, au-delà de ce que
>    portait l'encart — à vérifier sur le RR ou la CRT-43 ;
> 4. indicatifs spéciaux (15 jours sur 6 mois, 20 jours ouvrables), relais
>    (classes admises, dossier) : repris des encarts, source ANFR à citer ;
> 5. calculatrice de type collège : **non écrite** (commentaire `% TODO`
>    dans `harec_certificat_examen`), en attente d'une source ;
> 6. ~~écoute et secret des correspondances : exclus~~ — **rédigé le
>    30/10/2026** (`harec_ecoute_secret`, 389 mots), à la demande de Pierre,
>    **après lecture des textes sur Légifrance le même jour** : code pénal
>    art. 226-15 al. 2 et 226-3 (loi n° 2020-936), R226-7 (décret
>    n° 2019-1139), arrêté du 4 juillet 2012 modifié, annexe II, item 2
>    (arrêté du 11/08/2016). Sources en commentaire en tête du fichier.
>    **Non repris, faute de source retrouvée :** « écoute libre depuis 1990 ».
>    **Défaut trouvé dans le livre N publié** (encart de
>    `fernmeldegeheimnis_abhoerverbot`) : il rattache l'exclusion des bandes
>    d'amateur à l'art. R. 226-3, alors que l'arrêté la place à l'annexe II,
>    qui relève de l'art. R226-7 ; et il affirme l'écoute libre « depuis
>    1990 » sans source. **Corrigé le 30/10/2026** (décision de Pierre), N et
>    NEA non recompilés.

> **29/10/2026 — pilote retenu par Pierre : II.6 Propagation et antennes.**
> Rédigé le même jour dans `harec/sections/` : 14 sections, **3 711 mots**
> (34 % des 11 000 du corpus), 21 figures, 4 tableaux, 6 encadrés
> « méthode ». Deux rubriques écrites à neuf, absentes du corpus :
> affaiblissement en espace libre et guides d'ondes. Arbre généré sans
> compilation : 0 figure perdue, 0 renvoi pendant, 0 faux positif d'unité.
> **Compilé le 29/10/2026** (accord de Pierre), A5 noir et blanc, v0.38,
> 1 min 30 : **28 pages, dont le chapitre aux pp. 5 à 25, soit 21 pages**
> pour 20 prévues. 0 erreur, 0 débordement, 0 caractère manquant, 0 renvoi
> non résolu, 21 figures sur 21 sans coupure (mesuré au `.aux`), 0 pixel
> coloré, folio à 6,6 mm du bord fini sur toutes les pages.
>
> **Densité mesurée : ≈ 180 mots et une figure par page.** La matrice
> supposait 450 mots par page de prose et ⅓ de page par figure : avec ces
> hypothèses, le pilote aurait tenu en 17 à 18 pages. L'écart vient
> d'environ 1,5 page de blancs (pp. 7, 8, 10, 16, 18 : une figure ou un
> tableau insécable qui ne tient plus en bas de page) et de figures de notes
> plus hautes que prévu (borne de 0,6 de la largeur : la fig. 11.18 occupe
> une demi-page à elle seule).
>
> **Conséquence pour le budget, estimée :** les cibles de la matrice
> (≈ 60 600 mots et 154 figures sur 210 pages de cours) demanderaient
> environ **225 à 230 pages** à la densité du pilote, soit 15 à 20 pages
> de trop. Leviers, à arbitrer : borne des figures de notes à 0,45 au lieu
> de 0,6 ; environ 10 % de mots en moins ; ou corps 9,5 (D5).
>
> **Vu sur épreuve, à régler :**
> - formules de mes sources : `0,85` composé « 0, 85 » et `MUF` en italique
>   espacé en mode mathématique — **corrigé** (8 formules, `\num{}` et
>   `\mathrm{MUF}`), recompilé, vérifié sur le texte extrait ;
> - gris trop pâles sur les étiquettes de certains dessins (865, 874 : F₂,
>   F₁, E, D presque illisibles) — palette noir et blanc, déjà connue ;
> - encadrés « méthode » rendus en « Astuce », corps réduit des notes : une
>   boîte « Méthode » dédiée serait plus lisible ;
> - nombres en `\qty` un peu plus petits que le texte : rendu de siunitx
>   en mode mathématique, commun à tous nos livres ;
> - `verifier_figures.py` ne connaît pas l'édition HAREC (mesure faite à la
>   main sur le `.aux`).
>
> PDF de relecture : `build-HAREC/livre-HAREC-pilote-II6-a5-nb.pdf`.
> Le point 4 ci-dessous est réglé.

1. **Le pilote de D9 est à redéfinir.** « Propagation et antennes » est
   coupé en deux par le programme : antennes et lignes en I.4, propagation
   en II.6. Avec les poids Exam'1, deux candidats se dégagent :
   - **I.2 Réglementation nationale** (26 p., poids ~50 %, entièrement à
     écrire) : c'est le chapitre qui décide de l'épreuve 1, mais il ne mesure
     pas la densité des figures ;
   - **II.6** (20 p., 20 figures) : il mesure la densité d'un chapitre
     technique condensé.
2. **Ordre des parties.** Réglementation d'abord (celui de l'annexe) ou
   technique d'abord (les décibels et les antennes de I.3 et I.4 supposent
   l'électricité de II.1) ?
3. **Entraînement.** Deux examens blancs seulement (80 questions,
   30 pages), ou en plus quelques questions en fin de chapitre ?
4. **Calculatrice.** À vérifier auprès de l'ANFR avant d'écrire les
   encadrés « méthode ».
