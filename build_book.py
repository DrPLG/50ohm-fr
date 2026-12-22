#!/usr/bin/env python3
# Docstring en chaîne brute (r"""...) : elle cite abondamment des macros LaTeX
# (\qty, \lambda, \drawings...) que Python interpréterait sinon comme des
# séquences d'échappement — SyntaxWarning à chaque exécution.
r"""
build_book.py — Génère un livre PDF (via LaTeX/LuaLaTeX) à partir des contenus 50ohm.de.

Ce script est le « chef d'orchestre » manquant du dépôt public : il assemble les
sections DARCdown en un document maître LaTeX basé sur la classe FiftyOhm du
dépôt de contenus, puis le compile avec latexmk (LuaLaTeX).

Usage :
    python3 build_book.py --edition N --input /chemin/50ohm-contents-dl \
                          --output build-book [--no-compile] [--limit-chapters 2]

Licence des contenus : CC BY 4.0 — 50ohm.de-Autorenteam / DARC e. V.

Version du script : v0.41
    v0.41 — édition du catalogue de questions (feuille d'arbitrage nº 17,
            décision de Pierre du 22/12/2026). L'amont livre depuis le
            21/12/2026 DEUX catalogues côte à côte, fragenkatalog3b.json et
            fragenkatalog4.json (examens à partir du 01/04/2027). La v0.24
            les aurait chargés tous les deux, la 4e édition écrasant la 3e,
            avec les images de metadata3b.json : 35 questions au nouveau
            texte sous l'ancien dessin, sans aucune erreur.
            *Garde-fou* : plusieurs éditions présentes et aucun choix =
            arrêt (rc=2). *--catalogue 3b|4* choisit ; les métadonnées
            suivent l'édition retenue. Une seule édition présente : elle est
            prise d'office, rien ne change.
            *Réponses de la 4e édition* : elles sont écrites entièrement en
            $\qty{…}{…}$, que le moteur compose en formule hors texte (E 20
            -> 336, A 26 -> 513). Celles qui ne sont qu'une grandeur siunitx
            restent en ligne. Sans objet, donc inactif, pour la 3e édition.
    v0.40 — maquette A5 une colonne seulement (07/11/2026) : un tableau du
            corps ne peut plus être séparé de sa légende par une coupure de
            page (\nopagebreak en fin de DARCtabular). Cas : tableau des ROS
            de I.4, légende rejetée en haut de la page suivante. Autres
            formats inchangés. Même jour, édition HAREC seulement : page de
            titre propre (TITRE_HAREC, maquette B choisie par Pierre sur
            épreuve) — bandeau étroit gris, « HAREC » vertical ; sous-titre
            ramené à « Réglementation et technique ». Arbre N identique.
    v0.39 — maquette A5 une colonne seulement (07/11/2026, demande de
            Pierre) : figures des notes de marge bornées à 0,45 de la
            largeur (au lieu de 0,6) ET à 0,3 \textheight de hauteur (au
            lieu de 0,8). Mesuré sur I.4 compilé : six dessins élancés
            prenaient une demi-page ou plus. Les autres formats n'injectent
            pas ce bloc : leur .cls ne change pas.
    v0.38 — manuel HAREC français, A5 noir et blanc (feuille d'arbitrage
            nº 13, 22/10/2026). Trois ajouts, tous inertes tant qu'on ne les
            demande pas :
            *--format a5* : 148 x 210 mm, UNE colonne (18 + 112 + 18 mm),
            pas de colonne de marge. Toute note de marge est composée dans
            le corps, en boîte sécable — le chemin de la parade v0.13, sans
            son avertissement « Note de marge trop haute », qui garde son
            sens d'alerte ; un compte unique est donné en fin de journal.
            *--nb* : xcolor reçoit l'option « gray » avant tout chargement,
            et convertit en niveaux de gris TOUTES les couleurs composées
            (classe, encadrés, dessins TikZ). Les photos, images
            matricielles, ne sont pas touchées : c'est l'affaire de
            Ghostscript, à la compression.
            *--edition HAREC* : ouvrage français autonome lu dans harec/
            (table AUTONOMES), comme le CIR ; sous-titre propre, pas de
            filigrane. Titre provisoire, à arrêter par Pierre (D8).
            Deux marqueurs de classe de plus (@NB@, @UNE_COLONNE@), retirés
            avec leur saut de ligne quand ils ne servent pas : la .cls des
            autres éditions est identique à l'octet.
    v0.37 — édition CA, le livret « Corrigés de la classe A » (feuille
            d'arbitrage nº 12, 21/10/2026, option D : livret séparé, le
            livre A ne bouge pas). Il compose les « Lösungshinweise » de
            l'amont (contents/solutions/<nº>.md), que le site 50ohm.de
            affiche question par question et que le livre allemand ignore.
            *Ordre* : celui du livre A — mêmes chapitres et sections, aux
            mêmes numéros ; section ou chapitre sans corrigé sautés ; index
            des numéros en fin de livret. *Entrée* : la question complète,
            puis son corrigé. *Étiquettes* : celles des figures et leurs
            [ref:] sont suffixées au numéro de question (« -AF201 ») — deux
            corrigés appellent le même dessin (806, 943), ce qui ne se voit
            pas sur le site, où chaque corrigé est une page.
            *En --lang fr*, seuls les corrigés TRADUITS sont composés
            (<traductions>/solutions/, livret publié par tranches) ; la page
            de titre dit « n corrigés sur m ». Arrêt fatal sur : corrigé
            traduit absent du manifeste solutions-manifest.json, ou absent
            de l'amont, ou dont la question n'est plus appelée par le livre
            A ; aucun corrigé à composer. *En --lang de*, les corrigés amont
            tels quels : c'est le prototype qui donne la pagination réelle.
            Les autres éditions ne changent pas : la page de titre des
            ouvrages autonomes est seulement factorisée avec celle du livret.
    v0.36 — tiret des plages de valeurs (décision de Pierre, 11/10/2026) :
            \sisetup{range-phrase=\text{--}} après \input{settings.tex}.
            Le range-phrase=-- de l'amont compose, en mode mathématique,
            « 28 − −29,7 MHz » (deux signes moins) dans tous les livres.
            Relevé par Pauline F4LDR, feuille d'arbitrage nº 11, C03.
            Même jour : fix_latex() protège le deux-points des rapports
            « 10:1 » écrits hors formule (\hbox{:}, français seulement),
            que l'espace fine de la v0.17 composait « 10 :1 ». 36
            substitutions mesurées (E 5, A 31), A allemand identique.
            Même jour (décision de Pierre) : le CIR devient CIR 1 et le BIR
            devient CIR 2. Éditions --edition CIR1 (répertoire cir/) et
            CIR2 (répertoire bir/), titre « Certificat d'Initiation / à la
            Radio — 1 » (ou 2), filigrane de quatre caractères empilés.
            Les codes BIR et CIR ne sont plus acceptés ; les répertoires et
            les idents bir_*, cir_* ne changent pas.
    v0.35 — dessins PROPRES à un ouvrage autonome (03/10/2026, chantier
            CIR) : un fichier <local>/dessins/<n>.tex dont le numéro
            n'existe pas dans l'amont est copié dans img/ comme les autres.
            Les sections l'appellent par [picture:<n>:…] ; le CIR prend
            ses numéros à partir de 9601 (séance 6). Neutralité prouvée :
            arbres N et BIR identiques à la v0.34.
            *Édition CIR*, même jour (demande de Pierre) : le Certificat
            d'Initiation à la Radio, CM2-6ᵉ-5ᵉ, lu dans cir/ (cir/PLAN.md).
            Elle suit exactement le chemin du BIR, généralisé par la table
            AUTONOMES (répertoire par défaut, nom en titre) : seuls changent
            le titre « Certificat d'Initiation / à la Radio » et le
            filigrane CIR. Arbres BIR et N identiques à la v0.34.
    v0.34 — édition BIR : le manuel du Brevet d'Initiation à la Radio
            (décision de Pierre, 30/09/2026). Ouvrage FRANÇAIS autonome,
            adapté des contenus amont et non traduit.
            *Ce qui est local* (répertoire --local, défaut : bir/ à côté du
            script) : le sommaire toc.json, les sections sections/bir_*.md,
            les catalogues questions/*.json, d'éventuels dessins/.
            *Ce qui reste amont* : les fichiers LaTeX, les dessins et les
            photos, que les sections du BIR appellent par leur numéro. Un
            dessin déjà francisé dans traductions/<CLASSE>/dessins/ est repris
            francisé, sans avoir à le copier.
            *Cinq comportements propres au BIR :* titres et chapeaux lus dans
            toc.json (pas de titles.json : il n'y a rien à traduire) ; un
            chapitre sans section est sauté, et chaque chapitre garde le
            numéro de sa séance ; les réponses des questions locales sont
            MÉLANGÉES — dans le catalogue la bonne est toujours la A — par
            un tirage fixé sur le numéro de la question, donc stable d'une
            compilation à l'autre, et le corrigé est écrit dans
            corrige-BIR.txt ; page de titre propre ; arrêt si une section
            porte un encart <france>, l'ouvrage entier s'adressant déjà à
            des Français.
            *Paragraphes autour d'une figure de marge :* le moteur amont
            rend un bloc <margin> sans saut de ligne, si bien que le
            paragraphe qui le précède et celui qui le suit n'en font qu'un.
            Pour le BIR seul, une ligne vide est rétablie AVANT le bloc : la
            figure ouvre alors le paragraphe qu'elle illustre. Rien n'est
            touché quand le bloc est suivi d'autre chose que du texte.
            *Neutralité :* les sept éditions existantes ne passent par aucune
            de ces branches — arbre N comparé avant et après.
    v0.33 — garde-fou : en --lang fr, une question sans énoncé français
            arrête le script AVANT la compilation (décision de Pierre,
            30/09/2026).
            *Constat :* 60 des 71 questions du SWL sortaient en allemand,
            dans la release a.3 comme dans la a.4 du 27/09. Elles sont
            traduites dans traductions/N/questions.json, mais le SWL n'était
            lancé qu'avec --translations traductions/SWL. Le script annonçait
            « 11 questions traduites » et compilait quand même.
            *Pourquoi fatal et non un avertissement :* l'information était
            déjà à l'écran, et personne ne l'a lue pendant cinq semaines.
            L'arbre est généré en entier ; seul latexmk n'est pas lancé.
            *Même garde-fou pour titles.json :* titre de chapitre, chapeau
            de chapitre ou titre de section sans traduction = arrêt. Les
            chapeaux s'indexent par leur texte allemand, au caractère près ;
            10 sortaient en allemand dans le SWL et 3 dans le NEA.
            *Option --questions-from, répétable :* ne prend d'un répertoire
            que son questions.json. Le SWL en a besoin pour N. Passer N à
            --translations marchait aussi, mais chargeait ses titres — 131
            avertissements « n'est pas un ident connu » — et ses 40 dessins,
            tous sans objet. Les répertoires --translations gardent la
            priorité sur ceux de --questions-from.
            *Neutralité :* rien ne change dans les fichiers produits. Les
            sept éditions françaises sont à zéro question non traduite ;
            l'édition allemande (--lang de) n'est pas concernée.
    v0.32 — la mesure de la v0.31 n'est faite QUE pour les questions qui en
            ont besoin (décision de Pierre, 19/09/2026).
            *Constat :* NEA A4 en v0.31, échec fatal à la 1re passe, p. 655 :
            « TeX capacity exceeded [number of strings=475704] ».
            *Cause, MESURÉE :* la v0.31 compose chaque question deux fois. À la
            1re passe, sans \DARCimageCache, chaque dessin de réponse est
            mesuré deux fois sous deux clés, et crée ses chaînes deux fois.
            Extrait de la partie A du NEA, une passe : v0.30 359 317 chaînes,
            v0.31 418 037 (+58 720). Aux passes suivantes le cache existe et le
            doublon ne coûte rien — d'où A 20 x 24 identique au chiffre près
            (404 908) en fin de compilation, qui avait d'abord fait douter du
            diagnostic. Le NEA v0.30 finissait déjà à 444 360 sur 475 704.
            *Correction :* \DARCq@amesurer{id} ne lève la mesure que si la
            passe précédente a posé les labels debut/fin de la question sur
            deux pages différentes, ou si la question a déjà été réduite (marque
            \DARCqReduite{id}, écrite dans le .aux au moment de la réduction —
            sans elle, la question réduite tiendrait sur une page, ne serait
            plus mesurée à la passe suivante, et oscillerait). \ifcsname ne crée
            aucune chaîne : à la 1re passe, rien n'est mesuré. Un livre sans
            question coupée est composé exactement comme en v0.30.
    v0.31 — une QUESTION À RÉPONSES EN IMAGE trop haute pour la page est
            RÉDUITE pour y tenir (décision de Pierre, 18/09/2026).
            *Constat :* A en 20 x 24 marge, AD406, AD416 et AD502 laissaient
            chacune une page presque blanche — un fragment de cadre vide en
            haut, la question entière à la page suivante. Même trio que le NEA
            20 x 24 du 16/09. En A4, aucun cas.
            *Mécanisme, mesuré sur épreuve :* la question (énoncé + schéma +
            quatre graphiques de réponse) fait un rien plus que \textheight
            (202 mm en 20 x 24). La DARCQuestionBox est « breakable », mais
            son contenu est un bloc insécable : le premier fragment reste vide
            et tout part à la page suivante, où la boîte déborde légèrement.
            *Correction :* \QuestionMD compose d'abord la question dans une
            boîte (sans les labels de contrôle de la v0.18) et la mesure. Si
            elle tient dans \textheight - 24 pt (marge du cadre), la boîte est
            JETÉE et la question composée par le code d'origine, jeton pour
            jeton : rien ne change pour elle. Sinon, la boîte est réduite
            proportionnellement à cette hauteur, et le journal le dit
            (« Question ... trop haute »).
            *Portée :* \QuestionMD seule — les trois cas y sont. \Question et
            \QuestionTwoCol ne sont pas touchées.
    v0.30 — le FILIGRANE EMPILÉ suit aussi la hauteur du papier (décision de
            Pierre, 16/09/2026, sur épreuve).
            *Constat :* NEA compilé en 20 x 24, le A du filigrane tombait sur
            « Cours complet / Classes N, E et A ». Mesuré au pixel dans le
            bandeau : en A4, le A finit à 148,9 mm et le titre commence à
            163,1 mm (14,2 mm d'air) ; en 20 x 24 le A descend jusqu'à
            ~140 mm alors que le titre commence vers 131 mm.
            *Cause, de notre fait et introduite par la v0.29 :* le corps du
            filigrane était une fraction de \paperwidth, la position du titre
            une fraction de \paperheight. Tant que le rapport largeur/hauteur
            est celui de l'A4 (0,707), c'est la même chose ; le 20 x 24 vaut
            0,833, la pile de lettres reste grande pendant que le titre
            remonte. La v0.29 n'avait été vérifiée que sur N et E — UNE lettre,
            posée à l'horizontale, qui n'est pas concernée.
            *Correction :* corps et interligne de la pile = MIN(cote actuelle
            en \paperwidth, cote en \paperheight). La cote en hauteur est prise
            un rien AU-DESSUS de son équivalent A4 (150,02 pt pour 150 ;
            140,007 pt pour 140) : en A4 c'est TOUJOURS la branche largeur qui
            l'emporte, avec les mêmes jetons, donc les mêmes sp.
            *Neutralité PROUVÉE :* page de titre NEA A4 compilée avant et
            après, rendue à 150 dpi — 6 524 950 octets identiques, 0 pixel
            différent. Un premier essai avec le coefficient simplement converti
            en hauteur (0,1775049) donnait 237 pixels différents sur le contour
            des lettres : quelques sp d'écart, invisibles mais non neutres.
            *En 20 x 24 :* lettres de 27,8 mm au lieu de 32,6 ; le A finit à
            120,8 mm, le titre commence à 130,6 mm — 9,8 mm d'air.
            Portée : NE, EA, NEA et SWL. N, E et A (une lettre) ne changent pas.
    v0.29 — la PAGE DE TITRE suit le format du papier (décision de Pierre,
            06/09/2026, en vue du test de la classe E en 20 x 24).
            La v0.23 avait rendu la maquette paramétrable, mais la couverture
            était restée cotée en absolu : cinq décalages verticaux (3,5 cm,
            4,2 cm, 2 cm, 1,6 cm, 1,5 cm) et six corps de police (220, 150,
            140, 56, 58, 10 pt). Sur une page 19 % plus courte, tout remontait.
            *Mesuré sur le PDF N en 20 x 24, pixel par pixel :* le filigrane
            gardait ses 85 mm et passait de 29 % à 35 % de la hauteur, sa
            position glissant de 29,7-58,3 % à 24,7-60,3 %. Le jeu à gauche
            dans le bandeau tombait de 11,6 à 8,5 mm. **Il ne débordait pas** —
            l'impression contraire, tirée d'un simple coup d'œil, était fausse.
            Les décalages passent en fractions de \paperheight, les corps en
            fractions de \paperwidth. Après correction, la classe E en 20 x 24
            place son filigrane à 28,1-58,7 % contre 29,7-58,3 % en A4.
            *Piège de calage :* les coefficients sont calés sur le point TeX
            (1 pt = 1/72,27 in), donc \paperwidth vaut 597,50787 pt en A4 et
            non 595,28 — l'erreur aurait décalé le filigrane de 0,8 pt.
            *Neutralité PROUVÉE, pas supposée :* couverture A4 compilée avant
            et après, rendue à 150 dpi et comparée octet par octet —
            6 524 950 octets identiques.
            *Piège rencontré, et il a d'abord fait conclure à un désastre :*
            une page `remember picture, overlay` exige DEUX passes. À la
            première, le bandeau et le pied de page sortent n'importe où. La
            comparaison de neutralité elle-même en souffrait.
    v0.28 — `\DeclareSIUnit{\dBc}{dBc}` (décision de Pierre, 04/09/2026).
            L'amont emploie `\dBc` six fois dans `unerwuenschte_aussendungen_3`,
            réécrite le 03/09, sans l'avoir jamais déclarée : `\dBm` figure au
            .sty amont, `\dBc` non. L'erreur est FATALE et non silencieuse —
            « Undefined control sequence », latexmk en rc=12 — donc la classe A
            allemande bute sur le même écueil. C'est la répétition exacte de
            `\sample` (v0.24 / défauts-amont §18), quinze jours plus tard :
            deux unités non déclarées en trois semaines, ce n'est plus un
            accident isolé.
            *Une ligne, dans un bloc qui en portait déjà sept* — celui des
            « unités du build interne absentes des fichiers publics ».
            *L'autre voie a été mesurée, pas supposée :* écrire l'unité en
            littéral (`$\qty{-50}{dBc}$`) compile aussi et rend le même texte
            au caractère près. Écartée pour ne pas faire diverger six formules
            du texte amont, là où la déclaration est neutre.
            *Neutralité :* une unité déclarée de plus n'a aucun effet là où
            elle n'est pas employée — `\dBc` n'apparaît nulle part ailleurs
            dans le corpus, ni allemand ni français.
    v0.24 — le tome SWL entre dans le périmètre (décision de Pierre,
            25/08/2026). L'amont a ajouté un cursus « SWL-Kurs » préparant
            l'examen DE du DARC : 10 chapitres, 30 sections, 5 613 mots,
            71 questions dont 60 déjà traduites chez nous.
            Quatre points de code, et quatre seulement : --edition accepte
            SWL ; le sommaire est résolu sans tenir compte de la casse, parce
            que l'amont l'a nommé « swl.json » quand les six autres sont
            « A.json », « NEA.json »... ; le chargement des questions prend
            TOUS les fragenkatalog*.json, les 11 questions propres au cursus
            vivant dans un fichier séparé ; titre français et filigrane.
            *Neutralité :* les six éditions existantes ne voient aucune
            différence — même sommaire résolu, et le catalogue principal reste
            chargé en premier. Vérifié par comparaison des arbres générés.

    v0.23 — option --format a4|20x24 (feuille nº 8, D2 = variante C, D3a).
            La maquette n'était pas paramétrable : papier, cinq cotes, folio et
            largeur du dessin 202 étaient écrits en dur. Ils passent dans un
            tableau FORMATS, et --format les choisit. Défaut « a4 » : sans
            l'option, la classe produite est identique à celle de la v0.22
            pour tout ce qui compose — vérifié par comparaison des .cls. Seul
            un COMMENTAIRE se déplace : les cotes en toutes lettres, jusque-là
            écrites deux fois, ne le sont plus qu'une, au point où le format
            les décide. Les y laisser les aurait rendues fausses en 20 x 24.
            Seuls quatre points de code étaient concernés, le reste de la mise
            en page étant exprimé en unités relatives — y compris les clamps
            v0.17 et v0.18, la page de titre et 907 des 908 dessins amont.
            À savoir avant de compiler en 20 x 24 : le seuil de rétrogradation
            des notes de marge SUIT \textheight et tombe de 711,3 pt à
            574,7 pt. Toute note comprise entre ces deux hauteurs bascule du
            bord dans le corps du texte, en boîte sécable. Ce n'est pas une
            erreur — c'est le garde-fou v0.13 — mais c'est un changement de
            mise en page, et le journal ne dit jamais la hauteur des notes qui
            passent : seule une compilation le mesure.

    v0.22 — francisation typographique conditionnée à --lang fr. Trois réglages
            introduits en v0.17 (arbitrage nº 1) étaient inconditionnels dans
            BOOK_CLASS : \babelprovide{french} en langue PRINCIPALE, les puces
            en tiret cadratin avec le séparateur de légende « -- », et les
            listes resserrées. Conséquence, mesurée en préparant la première
            compilation du livre ALLEMAND de ce dépôt : il aurait été coupé
            selon les règles françaises et aurait porté des espaces fines
            devant « : ; ! ? » — deux fautes en allemand. Sans eux, babel garde
            ngerman, hérité de DARC-ausbildungsmaterialien.sty (l. 7-8), et le
            PDF est fidèle à ce que compose le DARC : c'est la condition pour
            que des captures puissent être jointes au signalement.
            Tout le reste de la classe reste inconditionnel — clamps, garde-fou
            de note de marge, \raggedbottom, gras mathématique : ce sont des
            correctifs techniques, valables dans les deux langues.

    v0.21 — fix_latex() : \qty{5}{8} -> \ensuremath{\frac{5}{8}}.

            Troisième défaut de la même famille que les v0.14 et v0.16 — une
            construction siunitx que l'amont n'écrit pas comme il le pense —
            mais le premier où l'erreur porte sur le NOMBRE ET l'UNITÉ à la
            fois : « 8 » y est passé comme unité de « 5 ». L'auteur voulait
            \frac{5}{8}.

            Cas amont : la légende du dessin 650, appelée par
            elektrische_verlaengerung_verkuerzung depuis le refactor du
            14/08/2026 : [picture:650:a_5_8_lambda:$\qty{5}{8}\lambda$-...].
            Le corps de la MÊME section écrit pourtant \frac{5}{8}\lambda trois
            fois : la coquille est certaine.

            Effet, mesuré sur document réduit puis extraction du PDF le
            16/08/2026 : la compilation RÉUSSIT SANS ERREUR et la légende
            compose « 58λ » — les deux chiffres accolés, barre de fraction
            perdue. Même signature que la v0.16 : aucune alerte, un rendu faux.

            \ensuremath et non \frac nu : \qty s'emploie aussi hors mode
            mathématique dans le corpus DARCdown, où un \frac nu ferait échouer
            la compilation. \ensuremath est sans effet en mode mathématique et
            l'ouvre partout ailleurs.

            PORTÉE MESURÉE AVANT D'ÉCRIRE LA RÈGLE. Les \qty{}{} douteux du
            corpus (amont + traductions) se rangent en quatre familles ; deux
            seulement composent faux, et il ne fallait pas toucher aux autres :

              - unité NUMÉRIQUE  \qty{5}{8}          -> « 58 »      CASSÉ (ici)
              - unité MACRO      \qty{0.625}{\lambda} -> « 0,625 »  CASSÉ (v0.16)
              - unité VIDE       \qty{30}{}          -> « 30 »      sain
              - unité TEXTE NU   \qty{10}{dB}        -> « 10 dB »   sain

            Les 71 occurrences de la quatrième famille (\qty{0,3}{V},
            \qty{-5}{dBm}… dans 25 dessins) rendent exactement comme leur
            équivalent en macro siunitx : les convertir n'aurait rien corrigé
            et aurait touché des dessins déjà livrés. Elles restent en l'état.

            Décision de Pierre du 16/08/2026 : appliquer la règle fix_latex()
            ET corriger la légende côté français, les deux. La source amont
            n'est pas touchée, comme pour les v0.14 et v0.16.

    v0.20 — Page de titre des éditions combinées : filigrane EMPILÉ.

            Le bandeau de droite fait 0,34 de la largeur du papier, soit 71 mm
            en A4. La v0.9 réduisait le corps du filigrane à mesure que le
            nombre de lettres augmentait — 220 pt pour une, 150 pour deux,
            105 pour trois. Mesuré sur épreuve par Pierre : « NEA » à 105 pt
            débordait ENCORE, le N mordant sur la zone blanche à gauche et le A
            se faisant couper au bord droit de la page.

            Dès deux lettres, elles sont désormais empilées une par ligne,
            centrées sur l'axe du bandeau et calées en haut. Chaque lettre
            garde un corps de 150 pt et reste lisible à l'endroit. Une lettre
            seule ne change pas : 220 pt, à sa place d'origine.

            Trois dispositions ont été composées et comparées sur épreuve —
            à plat, pivotée à 90°, empilée — avant la décision.

    v0.19 — Version a.2, feuille d'arbitrage nº 4 (B1). Une seule ligne, mais
            elle répare un défaut qui touchait UN ÉNONCÉ SUR QUATRE.

            L'amont demande déjà le gras mathématique pour les énoncés de
            question (\\newkomafont{questiontext}{\\bfseries\\boldmath}). Mais
            settings.tex charge unicode-math sans déclarer de version
            mathématique grasse : sous unicode-math, \\boldmath est alors sans
            effet, et SANS AUCUN AVERTISSEMENT. Tout nombre composé en mode
            mathématique restait donc maigre au milieu d'un énoncé gras.

            Le parseur amont rendant « 230 V » par « $230$\\,V », le défaut
            touchait 418 énoncés — N 102, E 122, A 194. Relevé par Pierre sur
            trois questions du livre E, puis compté sur les trois classes.

            Correctif : \\setmathfont[version=bold, FakeBold=2]{Libertinus Math}
            après \\input{settings.tex}. Libertinus Math n'ayant pas de fonte
            grasse compagne, le gras est synthétique.

            *Piège rencontré :* le premier diagnostic visait la définition de
            \\Question. Elle était hors de cause — l'amont fait déjà ce qu'il
            faut, et c'est la CONFIGURATION DES POLICES qui rendait sa demande
            inopérante. Vérifié sur document réduit : sans la ligne le nombre
            reste maigre, avec elle il suit l'énoncé.

    v0.18 — Version a.2, feuille d'arbitrage nº 2 (B1, B6). Suite directe de la
            v0.17 : une fois les 950 figures des trois livres ramenées dans leur
            gabarit par le clamp d'images, il restait 180 débordements
            horizontaux. Leur inventaire, cause par cause, donne :

              tableau en marge            123    figure en marge          11
              formule hors texte en marge  25    texte courant (marge)     4
              texte courant (corps)        14    tableau (corps)           3

            B1 — CLAMP DES BLOCS INSÉCABLES. 151 des 180 cas sont du contenu
            qui ne se coupe jamais — un « tabular » est une hbox, une formule
            hors texte aussi — placé dans la colonne de marge, large de 52 mm.
            Pires cas : 168,9 pt (59 mm) pour un tableau de sender_messungen,
            97,2 pt pour une formule de modulatoren. Le clamp mesure le bloc
            composé et ne réduit que ce qui dépasse vraiment. Étendu aux
            formules sur décision de Pierre : sur la classe A, elles sont la
            famille dominante (18 cas sur 33).

            B6 — CONTRÔLE EXACT DES QUESTIONS COUPÉES. La vérification par
            extraction du texte du PDF est bruitée : le contenu des figures de
            marge s'intercale en début de ligne et masque les lettres de
            réponse, ce qui produisait douze faux positifs sur la classe N.
            Chaque question porte désormais deux \label — un à l'énoncé, un
            après le tableau des réponses. Comparer leurs pages est exact, et
            se lit directement dans le .aux, sans code LaTeX de comparaison :
            verifier_questions.py s'en charge.
    v0.17 — Version a.2, feuille d'arbitrage nº 1 (A1 à A4). Quatre corrections
            de CLASSE, décidées après mesure, qui remplacent une quarantaine de
            retouches page à page.

            A1 — TYPOGRAPHIE FRANÇAISE. Le .sty amont fait
            \PassOptionsToPackage{ngerman}{babel} : les trois livres français
            étaient composés avec la césure et les espacements ALLEMANDS.
            Mesuré par \showhyphens : « ali-men-ta-ti-on », « ray-onne-ment »
            (coupures allemandes, fautives en français) contre
            « ali-men-ta-tion », « rayon-ne-ment » sous french.
            Corrigé par \babelprovide[import, main, transforms=punctuation.space],
            c'est-à-dire le mode MODERNE de babel, propre à LuaTeX : les espaces
            fines avant « : ; ! ? » sont insérées par transformation de NŒUDS,
            sans rendre aucun caractère actif — contrairement à french.ldf
            (frenchb), dont les catcodes actifs entrent en conflit avec la
            syntaxe à deux-points de siunitx, tcolorbox, circuitikz et pgfplots,
            tous massivement présents dans le corpus.
            Chaque règle du transform insère « penalty = 10000 » AVANT l'espace :
            la ponctuation haute ne peut plus se retrouver en début de ligne.
            Effet mesuré sur « alpha : beta ; gamma ! delta ? » :
            128,39 pt en allemand contre 124,89 pt en français.
            Le transform est attaché à la locale : le contenu allemand résiduel
            conserve sa typographie correcte.
            Conventions françaises complètes ajoutées explicitement (décision de
            Pierre) : puces en tiret cadratin, listes resserrées, séparateur de
            légende « Fig. 1 -- ». Elles sont écrites ici plutôt qu'héritées de
            frenchb, ce qui évite d'embarquer ses redéfinitions intrusives.

            A2 — CLAMP DE \DARCimage. Le clamp v0.12 ne « bornait pas seulement
            la largeur » comme le disait le CHANGELOG : il ne bornait RIEN, et
            par-dessus il rapetissait.
              (a) Aveugle. Il mesurait \wd d'une boîte contenant déjà le
                  \makebox[\linewidth] final de la macro amont : sa mesure valait
                  donc TOUJOURS \linewidth. Mesuré sur quatre dessins d'essai, du
                  minuscule au démesuré : 147,95 pt en marge et 335,74 pt dans le
                  corps, sans une seule variation. C'est aussi pourquoi la
                  tentative « adjustbox/max size » notée en v0.12 était
                  inopérante : elle s'appliquait par-dessus le makebox.
              (b) Actif à tort. Dès que la cible est inférieure à \linewidth, la
                  condition est vraie par construction et \resizebox réduit une
                  figure qui ne débordait pas — au CARRÉ du facteur : 0.5 donnait
                  25 % au lieu de 50 %. 242 appels concernés (N 27, E 111, A 104).
                  Cause des « colonnes écrasées » et des « figures trop petites »
                  de la relecture.
              (c) Sans plafond de hauteur. Un dessin de 1567 pt (553 mm) passait
                  intact dans une page utile de 711 pt.
            Ampleur réelle, mesurée dessin par dessin sur la classe N et croisée
            avec le placement effectif : 50 des 67 images de NOTE DE MARGE
            débordent, jusqu'à +27,9 mm sur une colonne de 52 mm ; 7 des 89
            images de corps, au plus +4,5 mm.
            Corrigé en mesurant la boîte que produit l'autoscale amont
            (\l_ptxcd_image_box) AVANT tout \makebox, puis en bornant largeur ET
            hauteur.

            A3 — REMPLISSAGE VERTICAL. Le livre composait en \flushbottom
            (mesuré : \@textbottom = \relax), alors que la classe amont
            FiftyOhm.cls fait \raggedbottom — BOOK_CLASS ne l'avait pas repris.
            En \flushbottom, le blanc laissé par un objet insécable renvoyé à la
            page suivante est DISTRIBUÉ entre les paragraphes au lieu d'être
            rassemblé en bas de page : 93 pages « Underfull \vbox » en N (dont 78
            au badness maximal de 10000), 41 en E, 172 en A. Ce sont les « grandes
            zones de vide » de la relecture.

            A4 — QUESTIONS COUPÉES DE LEURS RÉPONSES. Dans le .sty amont,
            l'énoncé est composé en paragraphe et les quatre réponses dans un
            « tabular » — un bloc insécable. La DARCQuestionBox étant
            « breakable », la jointure énoncé/tableau est le SEUL point de
            coupure de toute la boîte : d'où la régularité du défaut (au moins 19
            occurrences relevées en classe N, non recensées au-delà de la p. 100).
            Corrigé par une pénalité infranchissable à cette jointure.
    v0.16 — fix_latex() : \qty{0.05}{\lambda} -> \num{0.05}\,\lambda.
            Symétrique du correctif v0.14, mais la macro est ici dans l'UNITÉ
            et non dans le nombre. \lambda n'étant pas une unité siunitx, elle
            est composée dans la police de texte droite, où le glyphe U+1D706
            manque à Libertinus Serif : le lambda disparaît du PDF SANS erreur
            de compilation (simple « Missing character » dans le journal), et
            le lecteur lit « au moins 0,05 » sans unité. Idiome amont, présent
            dans antennenformen_3 depuis une évolution amont de l'été 2026 ;
            la source n'est pas touchée. \num{} est conservé pour garder la
            virgule décimale française.
    v0.15 — Fork optionnel des dessins côté français. Un dessin amont
            (contents/drawings/<id>.tex) est du TikZ/pgfplots : le texte
            allemand qu'il affiche (légendes d'axes, libellés de nœuds) est
            du texte LaTeX, mais contrairement aux sections, rien ne
            permettait jusqu'ici de lui substituer une version française —
            le script copiait toujours l'amont sans jamais regarder
            --translations. Ajout d'un sous-dossier dessins/ à côté de
            sections/ dans chaque répertoire --translations, avec la MÊME
            priorité que pour les sections (premier répertoire cité
            l'emporte en cas de doublon). Un dessin non forké continue de
            sortir tel quel depuis l'amont, sans avertissement : c'est le
            cas par défaut, aucune traduction de dessin n'existe encore.
            cf. docs/ANALYSE-DESSINS.md pour l'inventaire et la méthode de
            suivi de la dérive amont (hors du périmètre de ce script).
    v0.14 — fix_latex() : \\qty{120\\pi}{\\ohm} -> 120\\pi\\,\\unit{\\ohm}. siunitx v3
            rejette un nombre contenant une macro (« Invalid number '120\\mitpi' »)
            puis part en runaway argument : la compilation de la classe A échouait
            (rc=12) sur nahfeld et naeherungsformel_2. Idiome présent dans la source
            amont ; correction côté script, la source n'est pas touchée.
    v0.13 — BOOK_CLASS : garde-fou sur la hauteur des notes de marge. La classe A
            ne produisait aucun PDF (« Float too large for page », puis
            « Package marginfix Error: lost some margin notes »).
            CAUSE : dans latex.ltx, \\marginpar se termine par \\end@float
            (via \\@xympar) et subit donc \\@largefloatcheck — une note de marge
            EST un flottant pour LaTeX, d'où un message parlant de flottant alors
            qu'aucun n'apparaît dans le contenu rendu. \\@largefloatcheck n'écrête
            qu'une COPIE (\\@currbox) ; la boîte placée (\\@marbox) garde sa
            hauteur, et marginfix ne peut jamais loger une note plus haute que sa
            colonne : il la conserve puis lève l'erreur fatale. Les dessins 1096
            et 687 étaient hors de cause : le coupable est le <indepth> unique et
            volumineux qui les englobe (fehlerkorrektur : 911,49 pt mesurés pour
            \\textheight = 711,32 pt).
            PARADE : \\DARCmarginpar mesure la note à \\marginparwidth, sans effet
            de bord (compteurs restaurés via \\cl@@ckpt, \\protected@write
            neutralisé, \\label et \\index désactivés le temps de la mesure) ;
            au-delà de \\DARCmarginmaxheight (= \\textheight par défaut), la note
            est composée dans le corps du texte en tcolorbox sécable, comptée
            (DARCmargindemoted) et signalée nominativement dans le journal.
            Ce garde-fou couvre aussi, de façon générique, la classe de défauts
            traitée au cas par cas en v0.12 (dessin 202).
    v0.12 — Précompilation des dessins dont l'axe pgfplots fixe ses propres
            dimensions (202 : 21 x 29 cm). L'autoscale DARC ne les atteint pas et
            le clamp de \\DARCimage ne contrôle que la largeur : en note de marge,
            la figure devenait inplaçable, marginfix perdait cette note et toutes
            les suivantes, et la classe E ne compilait plus du tout
            (« lost some margin notes », aucun PDF produit). Le dessin est
            désormais compilé isolément à 52 mm et remplacé par un
            \\includegraphics. Échec de précompilation : avertissement, dessin
            laissé tel quel, chaîne poursuivie.
    v0.11 — Localisation du paquet « renderer », qui vient du dépôt GÉNÉRATEUR
            et non du dépôt de contenus. Le script le cherche désormais dans son
            propre dossier, le dossier courant, leurs parents et leurs
            sous-dossiers immédiats, et place le dossier trouvé en tête de
            sys.path — ce qui neutralise au passage un paquet homonyme installé
            dans site-packages. La variable OHM_RENDERER force l'emplacement.
            À défaut, diagnostic explicite en rc=2 au lieu d'un Traceback :
            distingue paquet absent et paquet incomplet, compte les fichiers,
            nomme les manquants, repère un dossier imbriqué, et signale un
            homonyme servi depuis l'extérieur.
    v0.10 — 1. --translations devient répétable. Les éditions combinées NE, EA
              et NEA tirent leurs sections de plusieurs classes : un seul
              répertoire ne pouvait pas les couvrir. En cas de doublon, le
              premier répertoire cité l'emporte ; titles.json et questions.json
              sont fusionnés selon la même priorité.
           2. Rapport de couverture : une section sans fichier français sortait
              EN ALLEMAND sans un mot. Le script compte désormais les manquantes
              et le signale — défaut invisible autrement sur une édition
              combinée, le livre compilant sans erreur.
           3. Filigrane de la page de titre : corps adapté au nombre de lettres.
              « NEA » à 220 pt débordait de la page.
    v0.9 — 1. --front-matter : pièces liminaires DARCdown rendues en chapitre non
              numéroté et inscrit au sommaire (avant-propos, remerciements,
              avertissement). Option répétable, syntaxe « TITRE=fichier » ;
              l'ordre des options fixe l'ordre des pages. Les intertitres passent
              en variantes étoilées : sous un \\chapter* le compteur de chapitre
              vaut 0 et ils se numéroteraient « 0.0.1 ».
           2. \\cleardoublepage en fin de document : pagination PAIRE garantie,
              exigée par tout imprimeur pour un dos carré collé. La classe N
              tombait sur 253 pages.
           Sans --front-matter, la sortie est identique à celle de la v0.8.
    v0.8 — Liens vers contents/photos : repli Windows. La création d'un lien
           symbolique y est refusée hors mode développeur ou session
           administrateur (OSError WinError 1314). Le script tente désormais,
           dans l'ordre : lien symbolique, jonction de répertoire (mklink /J,
           sans privilège requis), puis copie en dernier recours.
    v0.7 — Contrôle des chemins --input et --translations avant tout traitement.
           Un --input erroné échouait trente lignes plus loin sur un
           FileNotFoundError « settings.tex » qui ne désignait pas la cause : le
           glob sur latex/ renvoyait une liste vide sans rien signaler. Le
           contrôle nomme le fichier attendu manquant et, si la racine du dépôt
           se trouve dans un sous-dossier (décompression ZIP imbriquée de
           GitHub), propose le bon chemin.
    v0.6 — Correctif du parasite « „, » imprimé avant CHAQUE liste à puces.
           Cause : contents/latex/settings.tex fait `\\let\\empty\\relax` juste
           après le chargement de circuitikz (contournement amont d'une double
           définition). Un paquet chargé ensuite teste `\\ifx…\\empty` ; le test
           échoue et trois virgules sont émises, que la ligature TeX transforme
           en « „ » suivi d'une virgule. Le défaut touche toutes les éditions et
           les deux langues, et passe inaperçu car il ressemble à un guillemet
           allemand. Correctif chirurgical par crochets d'environnement
           (itemize/enumerate/description) : `\\empty` retrouve sa valeur LaTeX
           dans le groupe de la liste seulement, circuitikz n'est pas touché.
    v0.5 — Balise DARCdown <france> … </france> : encart « En France » destiné aux
           compléments nationaux français ajoutés AU CONTENU ALLEMAND (aucun retrait,
           aucune réécriture du texte amont ; le complément s'ajoute, il ne remplace
           rien). Trois pièces :
             1. renderer.tag.captures : ajout de « france » à la liste blanche des
                balises reconnues par le parseur amont (sinon la balise ressort en
                texte brut « <france> » dans le PDF). Patch local, côté FR uniquement,
                le dépôt amont n'est pas modifié.
             2. BookLaTeXRenderer.render_tag() : rend la balise en environnement
                \\begin{DARCFranceBox}…\\end{DARCFranceBox}. Si le premier élément du
                bloc est un titre de niveau 1 (« # … »), il devient le sous-titre de
                l'encart.
             3. FiftyOhmBook.cls : définition de l'encart (tcolorbox sécable, bandeau
                de titre bleu, filet gauche, fond clair — lisible en niveaux de gris).
           NB : ne jamais placer de [question:…] dans un encart <france> — le renderer
           produirait une tcolorbox sécable imbriquée, que tcolorbox refuse.
    v0.4 — 1. validate_output() : garde-fou à la génération (marqueurs DARCdown non
              rendus, \\ref orphelines, clés de titles.json["sections"] qui ne sont
              pas des idents). Ces défauts ne se voyaient qu'après compilation.
           2. fix_latex() : les \\ref subissent la même normalisation d'ident que les
              \\label (sinon « figure ?? » sur les idents non-ASCII).
           3. settings.tex : clamp de largeur sur \\DARCimage — une figure plus large
              que la place demandée est réduite (l'autoscale ne pilote pas les
              width/height pgfplots). Supprime la cause racine des pertes de notes
              de marge (img/202include.tex : 21x29 cm, inplaçable).
           4. settings-pre.tex : \\extrafloats{400} ajouté automatiquement.
    v0.3 — render_unit() : prise en compte de token.prefix. En v0.2, le préfixe SI
           était perdu (« 145 MHz » était rendu « $145$\\,Hz », « 1,2 μH » -> « 1,2 H »),
           ce qui faussait les énoncés d'examen. Touchait toutes les éditions (N/E/A)
           et les deux langues.
    v0.2 — version précédente (gelée).
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

import mistletoe

# v0.11 — Localisation du paquet « renderer ».
#
# Ce paquet vient du dépôt GÉNÉRATEUR (DARC-e-V/50ohm) et non du dépôt de
# contenus, confusion fréquente : 50ohm-contents-dl ne contient ni ne peut
# contenir de « renderer ». Plutôt que d'exiger une copie à côté du script, on
# le cherche aux endroits plausibles et on place le dossier trouvé EN TÊTE de
# sys.path — ce qui neutralise au passage un éventuel paquet homonyme installé
# dans site-packages, qui serait sinon servi à sa place.
#
# La variable d'environnement OHM_RENDERER l'emporte sur tout le reste. Elle
# accepte indifféremment le dossier « renderer » lui-même ou son parent.
def _localiser_renderer():
    ici = Path(__file__).resolve().parent
    candidats = []
    env = os.environ.get("OHM_RENDERER")
    if env:
        e = Path(env).expanduser()
        candidats += [e.parent if e.name == "renderer" else e]
    candidats += [ici, Path.cwd()]
    for base in (ici, ici.parent, ici.parent.parent, Path.cwd(), Path.cwd().parent):
        candidats += [base, base / "50ohm-main", base / "50ohm",
                      base / "50ohm-contents-dl-main", base / "50ohm-contents-dl"]
    vus = set()
    def _essai(c):
        try:
            c = c.resolve()
        except OSError:
            return None
        if c in vus or not c.is_dir():
            return None
        vus.add(c)
        return c if (c / "renderer" / "document.py").is_file() else None

    for c in candidats:
        if _essai(c):
            sys.path.insert(0, str(c.resolve()))
            return c.resolve()
    # Second tour, un cran plus bas : les dépôts sont souvent rangés dans un
    # dossier fourre-tout (C:\50ohm\50ohm-main\renderer), et le ZIP GitHub
    # ajoute lui-même un niveau. On explore donc les sous-dossiers immédiats
    # des racines candidates, sans jamais descendre au-delà.
    for c in list(candidats):
        try:
            enfants = sorted(p for p in c.iterdir() if p.is_dir()) if c.is_dir() else []
        except OSError:
            continue
        for enfant in enfants:
            if _essai(enfant):
                sys.path.insert(0, str(enfant.resolve()))
                return enfant.resolve()
    return None

_RENDERER_TROUVE = _localiser_renderer()

try:
    from renderer.document import Document
except ModuleNotFoundError as _e:
    _ici = Path(__file__).resolve().parent
    _pkg = _ici / "renderer"
    print("!! Le paquet Python « renderer » est introuvable ou incomplet.\n"
          f"   Erreur d'origine : {_e}", file=sys.stderr)
    print("   Rappel : « renderer » appartient au dépôt GÉNÉRATEUR\n"
          "   github.com/DARC-e-V/50ohm, et non au dépôt de contenus\n"
          "   50ohm-contents-dl, qui n'en contient pas.", file=sys.stderr)
    if _pkg.is_dir():
        _py = sorted(p.name for p in _pkg.glob("*.py"))
        print(f"   Un dossier « renderer » existe pourtant : {_pkg}\n"
              f"   Il contient {len(_py)} fichier(s) .py, alors que le paquet complet"
              f" en compte 25.", file=sys.stderr)
        for _manquant in ("__init__.py", "document.py", "fifty_ohm_latex_renderer.py"):
            if _manquant not in _py:
                print(f"   absent : renderer/{_manquant}", file=sys.stderr)
        for _sous in _pkg.iterdir():
            if _sous.is_dir() and (_sous / "document.py").exists():
                print(f"   -> le paquet réel semble être : {_sous}\n"
                      f"      (dossier imbriqué : remonter son contenu d'un niveau)",
                      file=sys.stderr)
    else:
        print(f"   Aucun dossier « renderer » ici : {_ici}", file=sys.stderr)
    # Cas le plus déroutant : un paquet HOMONYME, sans rapport avec le projet,
    # installé dans site-packages — typiquement par un « pip install renderer »
    # tenté pour réparer une erreur précédente.
    try:
        import renderer as _r
        _trouve = Path(getattr(_r, "__file__", "") or "").resolve().parent
        if _trouve and _trouve.parent != _ici:
            print(f"\n   ATTENTION : Python a servi un paquet « renderer » situé\n"
                  f"   hors du dossier de travail :\n     {_trouve}\n"
                  f"   Ce n'est pas celui du projet. S'il vient de site-packages,\n"
                  f"   c'est un homonyme sans rapport : le désinstaller\n"
                  f"   (« pip uninstall renderer ») évitera qu'il masque le bon.",
                  file=sys.stderr)
    except Exception:
        pass
    print("\n   Deux remèdes, au choix :\n"
          "     1. copier le dossier « renderer » du dépôt DARC-e-V/50ohm\n"
          "        à côté de ce script ;\n"
          "     2. indiquer son emplacement par la variable d'environnement\n"
          "        OHM_RENDERER, par exemple :\n"
          "        set OHM_RENDERER=C:\\50ohm\\50ohm-main", file=sys.stderr)
    sys.exit(2)

from renderer.fifty_ohm_latex_renderer import FiftyOhmLaTeXRenderer
from renderer.formula import Formula
from renderer.include import Include
from renderer.morse import Morse
from renderer.qso import Qso
from renderer.reference import Reference
from renderer.unit import Unit

# ---------------------------------------------------------------------------
# v0.5 — Balise <france> : liste blanche du parseur amont
# renderer.tag.Tag.start() ne reconnaît que les balises listées dans
# renderer.tag.captures ; une balise inconnue n'est pas tokenisée et ressort
# telle quelle dans le PDF. On étend la liste ICI (patch local côté FR), sans
# toucher au dépôt amont. La liste est relue à chaque appel de Tag.start(),
# l'ajout à l'import suffit donc.
# ---------------------------------------------------------------------------
import renderer.tag as _renderer_tag

if "france" not in _renderer_tag.captures:
    _renderer_tag.captures.append("france")

# ---------------------------------------------------------------------------
# Renderer LaTeX étendu (le renderer public ne couvre pas tous les tokens)
# ---------------------------------------------------------------------------

UNIT_MAP = {"Ohm": "\\textOmega{}"}


UI_LANG = "de"  # habillage : renseigné depuis --lang dans main()


class BookLaTeXRenderer(FiftyOhmLaTeXRenderer):
    """FiftyOhmLaTeXRenderer + tokens manquants (Unit, Morse, Reference, Qso,
    Include, Formula) pour couvrir toute la syntaxe DARCdown des sections."""

    def __init__(self, question_renderer=None):
        # On reproduit la liste de tokens du renderer LaTeX public et on la
        # complète avec ceux du renderer HTML.
        from renderer.comment import BlockComment
        from renderer.dash import Dash
        from renderer.halfwidth_spaces import HalfwidthSpaces
        from renderer.image import Image
        from renderer.index import Index
        from renderer.nonbreaking_spaces import NonbreakingSpaces, NonbreakingSpacesDots
        from renderer.question import Question
        from renderer.quote import Quote
        from renderer.table import Table, TableBody, TableCell, TableHeader, TableRow
        from renderer.tag import Tag
        from renderer.underline import Underline

        # NB : on n'appelle PAS super().__init__ pour contrôler l'ordre des tokens
        from mistletoe.latex_renderer import LaTeXRenderer

        LaTeXRenderer.__init__(
            self,
            Dash,
            BlockComment,
            Quote,
            Unit,
            Underline,
            Morse,
            Tag,
            HalfwidthSpaces,
            NonbreakingSpaces,
            NonbreakingSpacesDots,
            Reference,
            Question,
            Image,
            Table,
            TableBody,
            TableRow,
            TableHeader,
            TableCell,
            Qso,
            Include,
            Formula,
            Index,
        )
        self.question_renderer = question_renderer

    # Images dont l'encre TikZ excède la boîte que \DARCimage leur alloue
    # (ex. 713 : cadre débordant ~6 mm à gauche dans la gouttière). Pour
    # celles-ci, on court-circuite l'autoscale : \resizebox produit une boîte
    # exactement ajustée à l'encre, ramenée à la largeur de colonne et calée
    # à gauche — placement déterministe.
    RESIZEBOX_IMAGES = {"713"}

    def render_image(self, token):
        """v0.26 — le couple {image + légende} est rendu insécable.

        Une figure et sa légende étaient composées comme deux paragraphes
        successifs : rien n'empêchait LaTeX de couper entre les deux. Mesuré
        sur les PDF de la a.3, **8 légendes** ouvraient une page sans leur
        figure — le relecteur n'en avait vu qu'une.

        `\\DARCfigbloc` (défini dans la classe) enveloppe le tout dans une
        minipage. C'est ici qu'il faut agir, et non dans `\\WebMargin` : les
        huit cas se répartissent sur trois contextes différents, et seul
        `render_image` les produit tous.

        Les **tableaux** ne sont pas concernés — décision de Pierre du
        26/08/2026 : un grand tableau doit rester sécable, sous peine de
        déborder sous le bas de page.
        """
        if getattr(token, "kind", None) == "picture" and token.id in self.RESIZEBOX_IMAGES:
            corps = (
                f"\\resizebox{{\\linewidth}}{{!}}{{\\input{{img/{token.id}include}}}}\n"
                f"\\captionof{{figure}}{{{token.text}}}\n"
                f"\\label{{{token.marker}}}"
            )
        else:
            corps = super().render_image(token)
        # Un token sans rendu (kind inconnu) ne doit pas produire de bloc vide.
        if not corps.strip():
            return corps
        # Deux \label de mesure, sur le patron de la v0.18 pour les questions :
        # LaTeX résout leur page au shipout, ce qu'aucune lecture du PDF ne sait
        # faire de façon fiable. Une PHOTO ne contient aucun texte extractible :
        # sa légende ouvre alors la page pour un extracteur, et un contrôle fondé
        # sur le texte la déclare orpheline à tort. C'est la même erreur que
        # celle décrite dans la docstring de verifier_questions.py.
        reperes = self._figure_reperes(token.marker)
        return f"\\DARCfigbloc{{%\n{reperes[0]}{corps}\n{reperes[1]}}}\n"

    @staticmethod
    def _figure_reperes(marker):
        """Rend le couple de \\label encadrant une figure, relu par verifier_figures.

        Le séparateur est « : » et non « @ » comme pour les questions : celles-ci
        sont écrites côté LaTeX, dans la classe, alors que ceux-ci passent par
        `fix_latex()`, dont la sanitisation des `\\label` remplace tout caractère
        hors `[A-Za-z0-9_:.-]` par un tiret. Un « @ » y deviendrait « - ».

        Le marqueur lui-même subit cette sanitisation — un ident à umlaut voit son
        « ä » remplacé. C'est sans conséquence ici : les deux repères d'une même
        figure la subissent à l'identique, et le vérificateur les apparie sur la
        forme trouvée dans le `.aux`, sans jamais la reconstruire.
        """
        return (
            f"\\label{{DARCfig:debut:{marker}}}%\n",
            f"\\label{{DARCfig:fin:{marker}}}",
        )

    def render_question(self, token):
        # Chaque question d'examen est placée dans une boîte à fond clair.
        inner = self.question_renderer(token.question_number)
        return f"\\begin{{DARCQuestionBox}}\n{inner}\\end{{DARCQuestionBox}}\n"

    # --- v0.5 : encart « En France » --------------------------------------

    def render_tag(self, token):
        if getattr(token, "tagtype", None) != "france":
            return super().render_tag(token)
        children = list(token.children)
        subtitle = ""
        # Un « # Titre » en tête de bloc devient le sous-titre de l'encart
        # (sinon render_heading en ferait un \subsection à l'intérieur de la boîte).
        if children and type(children[0]).__name__ == "Heading" and children[0].level == 1:
            subtitle = self.render_inner(children.pop(0)).strip()
        inner = "".join(
            x for x in (self.render(child) for child in children) if x is not None
        )
        opt = f"[{subtitle}]" if subtitle else ""
        return f"\\begin{{DARCFranceBox}}{opt}\n{inner}\n\\end{{DARCFranceBox}}\n"

    # --- tokens supplémentaires ------------------------------------------

    def render_unit(self, token):
        unit = UNIT_MAP.get(token.unit, token.unit)
        value = token.value.replace(",", "{,}")  # virgule décimale allemande
        # v0.3 — renderer.unit.Unit sépare « 145 MHz » en value=145, prefix='M',
        # unit='Hz'. Sans reprise de token.prefix, le préfixe SI disparaissait
        # silencieusement (« 2 kHz » rendu « 2 Hz ») et faussait les énoncés.
        prefix = getattr(token, "prefix", "") or ""
        if token.unit in ("°", "%"):  # jamais de préfixe SI sur ° et %
            unit = unit.replace("%", "\\%")
            return f"${value}${unit}"
        return f"${value}$\\,{prefix}{unit}"

    def render_morse(self, token):
        chars = Morse.convert_to_morse_code(token.content)
        out = []
        for char in chars:
            sym = ""
            for c in char:
                if c == 1:
                    sym += "\\MorseDit{}"
                elif c == 2:
                    sym += "\\MorseDah{}"
                else:
                    sym += "\\MorseWordSep{}"
            out.append(sym)
        return "\\mbox{" + "\\MorseCharSep{}".join(out) + "}"

    def render_reference(self, token):
        return f"\\ref{{{token.marker}}}"

    def render_index(self, token):
        """v0.25 — donne à chaque entrée d'index une clé de tri désaccentuée.

        `makeindex` trie sur le **code** des caractères, pas selon l'ordre
        alphabétique français. « É » (U+00C9) passe donc après « Z », et
        « é » (U+00E9) après « z » — deux anomalies mesurées dans l'index de
        la classe N :

        - « Émetteur-récepteur » rejeté **en toute fin d'index**, après
          « Zone de silence », au lieu de figurer dans les E ;
        - « Diagramme en chute d'eau » classé **avant** « Déroulement du
          trafic », l'accent étant cette fois au milieu du mot.

        La syntaxe `clé@libellé` de makeindex sépare ce qui trie de ce qui
        s'affiche. On ne l'ajoute que lorsque la clé diffère du libellé : une
        entrée sans accent est laissée telle quelle, ce qui garde le `.idx`
        lisible et limite la surface du correctif.

        Le `@` et le `!` sont significatifs pour makeindex — le premier
        introduit la clé, le second un niveau. Aucun terme du corpus n'en
        contient aujourd'hui, mais on les échappe pour que ce ne soit pas au
        prochain terme de le découvrir.
        """
        return "\\index{" + "!".join(
            self._index_cle(part)
            for part in ([token.first, token.second] if token.second else [token.first])
        ) + "}"

    @staticmethod
    def _index_cle(terme):
        """Rend `clé@terme`, ou `terme` seul si la désaccentuation ne change rien."""

        def echappe(s):
            # Ordre imposé : le guillemet est le caractère d'échappement de
            # makeindex, il doit être doublé AVANT qu'on s'en serve.
            return s.replace('"', '""').replace("@", '"@').replace("!", '"!')

        decompose = unicodedata.normalize("NFD", terme)
        sans_accent = "".join(c for c in decompose if unicodedata.category(c) != "Mn")
        if sans_accent == terme:
            return echappe(terme)
        return f"{echappe(sans_accent)}@{echappe(terme)}"

    def render_qso(self, token):
        qso = ""
        for child in token.children:
            macro = "QSOother" if child.received else "QSOown"
            qso += f"\\{macro}{{{self.render_inner(child)}}}\n"
        return qso

    def render_qso_line(self, token):
        return self.render_inner(token)

    def render_include(self, token):
        # Applets interactifs web : remplacés par un renvoi vers le site.
        if UI_LANG == "fr":
            return (
                "\\WebTip{Un élément interactif accompagne cette section "
                "sur \\mbox{50ohm.de}.}\n"
            )
        return (
            "\\WebTip{Zu diesem Abschnitt gibt es ein interaktives "
            "Element auf \\mbox{50ohm.de}.}\n"
        )

    def render_formula(self, token):
        f = token.formula.strip()
        # Certaines formules du contenu sont déjà des environnements
        # d'affichage complets (align*, equation*...) : ne pas les emballer.
        if f.startswith(("\\begin{split}", "\\begin{aligned}", "\\begin{gathered}")):
            return f"\\begin{{equation*}}{f}\\end{{equation*}}\n"
        if f.startswith("\\begin{"):
            return f + "\n"
        return f"\\begin{{displaymath}}{f}\\end{{displaymath}}\n"

    def render_table_header(self, token):
        # La syntaxe DARCdown autorise des colonnes sans préfixe d'alignement
        # (None) ; le renderer public plante dessus. Par défaut : gauche.
        align = "".join(a if a else "l" for a in token.alignment)
        return f"{{{align}}}\n{self.render_table_row(token)}"

    # --- ajustements ------------------------------------------------------

    def render_heading(self, token):
        # Les titres internes des sections descendent d'un niveau sous \section
        inner = self.render_inner(token)
        level = {1: "subsection", 2: "subsubsection"}.get(token.level, "paragraph")
        return f"\n\\{level}{{{inner}}}\n"

    def render_link(self, token):
        """v0.27 — l'adresse est imprimée à côté du libellé.

        Un lien hypertexte est muet sur papier : le lecteur voit « ici » sans
        savoir où cela mène. Mesuré sur le corpus, **aucune** des 111 adresses
        n'apparaissait dans le PDF. Décision de Pierre du 26/08/2026, prise en
        vue de l'impression (format 20 × 24).

        Le coût est modeste : les URL sont courtes — médiane **20 caractères**,
        81 sur 111 de la forme « 50ohm.de/xx » — et l'on retire encore le
        protocole et le « www. », qui n'apprennent rien au lecteur.

        L'adresse n'est PAS répétée quand le libellé la contient déjà : sans
        cette garde, « darc.de » deviendrait « darc.de (darc.de) ».
        """
        inner = self.render_inner(token)
        cible = self.escape_url(token.target)
        lisible = self._url_lisible(token.target, inner)
        if lisible is None:
            return f"\\href{{{cible}}}{{{inner}}}"
        return f"\\href{{{cible}}}{{{inner}}}\\DARClienurl{{{self.escape_url(lisible)}}}"

    @staticmethod
    def _url_lisible(cible, libelle):
        """Rend l'adresse à imprimer, ou None s'il ne faut rien imprimer."""
        court = re.sub(r"^https?://(www\.)?", "", cible).rstrip("/")
        if not court:
            return None
        # Le libellé dit déjà l'adresse : ne pas la doubler.
        nu = re.sub(r"\\[A-Za-z]+|[{}$]", "", libelle)
        if court.lower() in nu.lower() or nu.strip().lower() in court.lower():
            return None
        return court

    def render_document(self, token):
        # Pas de préambule ni de \begin{document} : fragment inclus via \input
        self.footnotes.update(token.footnotes)
        return self.render_inner(token)


# ---------------------------------------------------------------------------
# Rendu des questions d'examen
# ---------------------------------------------------------------------------


class QuestionBuilder:
    """Produit le code \\Question* pour un numéro de question BNetzA."""

    LAYOUT_FALLBACK = {
        # Macros absentes des fichiers LaTeX publics -> alias raisonnables
        "QuestionPictureLeft": "QuestionMD",
        "QuestionPictureTwo": "QuestionTwoCol",
        "QuestionFourCol": "QuestionTwoCol",
        "QuestionPictureSmall": "QuestionMD",
    }

    def __init__(self, contents: Path, renderer_factory, translations: dict | None = None,
                 catalogues_locaux=(), edition_catalogue="3b"):
        # v0.24 — TOUS les catalogues du dossier, pas seulement le 3b.
        #
        # Les 11 questions propres au cursus SWL vivent dans un fichier
        # separe, fragenkatalog_swl.json : citer fragenkatalog3b.json en dur
        # les rendait inatteignables. Les 60 autres questions appelees par SWL
        # viennent, elles, du catalogue principal — d'ou la fusion plutot que
        # le choix de l'un ou de l'autre.
        #
        # Le glob est trie pour que l'ordre de chargement soit deterministe.
        dossier_q = contents / "contents/questions"
        #
        # v0.41 — une seule ÉDITION du catalogue officiel, celle que
        # choisir_catalogue() a retenue, et les métadonnées de la même.
        catalogues = [p for p in sorted(dossier_q.glob("fragenkatalog*.json"))
                      if not (m := MOTIF_CATALOGUE.fullmatch(p.name))
                      or m[1] == edition_catalogue]
        if not catalogues:
            raise SystemExit(
                f"!! aucun fragenkatalog*.json dans {dossier_q}")
        katalog = {"sections": []}
        for fichier in catalogues:
            katalog["sections"].extend(
                json.loads(fichier.read_text(encoding="utf-8"))["sections"])
        # v0.34 — catalogues de l'édition BIR : même format que l'amont,
        # rédigés en français. Leurs questions n'ont pas à être « traduites »
        # et leurs réponses sont mélangées à la composition (cf. build()).
        locaux = {"sections": []}
        for fichier in catalogues_locaux:
            locaux["sections"].extend(
                json.loads(Path(fichier).read_text(encoding="utf-8"))["sections"])
        katalog["sections"].extend(locaux["sections"])
        self.locales = set()
        self.corrige = {}
        self.metadata = json.loads(
            (contents / f"contents/questions/metadata{edition_catalogue}.json"
             ).read_text(encoding="utf-8")
        )
        self.grandeurs_en_ligne = edition_catalogue != "3b"
        layout_file = contents / "contents/metadata/question_layout.json"
        self.layouts = json.loads(layout_file.read_text(encoding="utf-8")) if layout_file.exists() else {}
        self.renderer_factory = renderer_factory
        self.translations = translations or {}  # {numéro: {question, answer_a..d}}
        self.missing = set()
        # Questions chargées mais dépourvues de métadonnées : distinctes
        # des introuvables, et sans conséquence quand elles n'ont pas
        # d'image (cf. build()).
        self.sans_metadata = set()
        self.n_translated_q = 0
        # v0.33 — questions rendues sans énoncé français (cf. main()).
        self.non_traduites = set()

        self.questions = {}
        for exampart in katalog["sections"]:
            est_locale = any(exampart is s for s in locaux["sections"])
            for chapter in exampart["sections"]:
                for q in chapter.get("questions", []):
                    self.questions[q["number"]] = q
                    if est_locale:
                        self.locales.add(q["number"])
                for section in chapter.get("sections", []):
                    for q in section.get("questions", []):
                        self.questions[q["number"]] = q
                        if est_locale:
                            self.locales.add(q["number"])

    def _inline(self, text: str) -> str:
        """Markdown -> LaTeX pour un fragment (texte de question/réponse)."""
        # Math display \[...\] du catalogue officiel : mistletoe le prendrait
        # pour des échappements ; on le convertit en math inline protégé.
        text = text.replace("\\[", "$").replace("\\]", "$").replace("30 Ohm\\cdot", "\\qty{30}{\\ohm}\\cdot")
        with self.renderer_factory() as renderer:
            out = renderer.render(Document([text]))
        # \newline casse les cellules de questiontabular ; \par y est sûr.
        return fix_latex(out.strip().replace("\\newline", "\\par "))

    def _answer(self, question, metadata, letter, ascale):
        pic = metadata.get(f"picture_{letter}", "")
        if pic:
            return f"\\DARCimage{{{ascale}\\linewidth}}{{{pic}include}}"
        rendu = self._inline(question.get(f"answer_{letter}", ""))
        if self.grandeurs_en_ligne:
            # v0.41 — « $\qty{26}{\decibel}$ » seul : le moteur en fait une
            # formule hors texte. Une grandeur reste en ligne, une vraie
            # formule (\frac, \sqrt…) garde sa ligne.
            rendu = re.sub(
                r"\\begin\{displaymath\}(\\(?:qty|num|unit|qtyrange|numrange)\b.*)"
                r"\\end\{displaymath\}", r"$\1$", rendu.strip(), flags=re.S)
        return rendu

    def build(self, number: str) -> str:
        question = self.questions.get(number)
        if question is None:
            self.missing.add(number)
            return f"% Frage {number} nicht gefunden\n"
        # v0.24 — les métadonnées peuvent manquer sans que la question soit
        # perdue. Elles ne portent QUE les images associées à un énoncé ou à
        # une réponse (picture_question, picture_a..d) et un layout : pour une
        # question sans image, l'entrée de metadata3b.json est un dictionnaire
        # de chaînes vides.
        #
        # L'amont livre fragenkatalog_swl.json SANS metadata_swl.json. Les
        # onze questions du cursus SWL étaient donc déclarées « introuvables »
        # alors qu'elles étaient bien chargées — le test les exigeait toutes
        # deux. Aucune n'a d'image, vérifié : elles ne portent que number,
        # class, question et answer_a..d.
        metadata = self.metadata.get(number)
        if metadata is None:
            metadata = {}
            self.sans_metadata.add(number)

        # Traduction française : remplace le texte allemand quand disponible.
        tr = self.translations.get(number)
        if tr:
            question = {**question, **{k: v for k, v in tr.items() if v}}
            self.n_translated_q += 1
        if not (tr and tr.get("question")) and number not in self.locales:
            self.non_traduites.add(number)

        layout = self.layouts.get(number, {})
        macro = layout.get("type") or ("QuestionMD" if metadata.get("picture_a") else "Question")
        macro = self.LAYOUT_FALLBACK.get(macro, macro)
        qscale = layout.get("qscale", 0.5)
        ascale = layout.get("ascale", 0.5)

        qtext = self._inline(question["question"])
        qpic = ""
        if metadata.get("picture_question"):
            qpic = (
                f"\\par\\DARCimage{{{qscale}\\linewidth}}"
                f"{{{metadata['picture_question']}include}}"
            )

        answers = [self._answer(question, metadata, letter, ascale) for letter in "abcd"]
        if number in self.locales:
            # v0.34 — la bonne réponse est la A dans le catalogue : on mélange.
            # Le tirage est fixé par le numéro de la question, pour que le
            # livre et son corrigé ne changent pas d'une compilation à l'autre.
            import hashlib
            import random
            ordre = [0, 1, 2, 3]
            random.Random(hashlib.sha256(number.encode("utf-8")).hexdigest()).shuffle(ordre)
            answers = [answers[i] for i in ordre]
            self.corrige[number] = "ABCD"[ordre.index(0)]

        return (
            f"\\{macro}{{{number}}}{{{qtext}}}{{{qpic}}}"
            f"{{{answers[0]}}}{{{answers[1]}}}{{{answers[2]}}}{{{answers[3]}}}\n"
        )


# v0.41 — édition du catalogue officiel. Seuls les fragenkatalog<nombre>… sont
# des ÉDITIONS, exclusives l'une de l'autre ; fragenkatalog_swl.json s'ajoute à
# celle qu'on retient.
MOTIF_CATALOGUE = re.compile(r"fragenkatalog(\d\w*)\.json")


def editions_catalogue(contents: Path) -> list:
    """Éditions du catalogue officiel présentes dans l'instantané amont."""
    return sorted(m[1] for m in (MOTIF_CATALOGUE.fullmatch(p.name) for p in
                                 (contents / "contents/questions").glob("*.json")) if m)


def choisir_catalogue(contents: Path, demande: str | None) -> str:
    """Rend l'édition à composer, ou arrête le script : jamais deux à la fois."""
    presentes = editions_catalogue(contents)
    if demande is not None:
        if demande not in presentes:
            print(f"!! --catalogue {demande} : édition absente de l'instantané "
                  f"(présentes : {', '.join(presentes) or 'aucune'}).", file=sys.stderr)
            sys.exit(2)
        return demande
    if len(presentes) != 1:
        print(f"!! {len(presentes)} éditions du catalogue de questions dans l'instantané "
              f"({', '.join(presentes)}) : choisir avec --catalogue.\n"
              "   Sans choix, le livre mêlerait les textes de l'une et les dessins "
              "de l'autre.", file=sys.stderr)
        sys.exit(2)
    return presentes[0]


# ---------------------------------------------------------------------------
# LaTeX auxiliaire : classe livre + compatibilité
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# v0.22 — Francisation typographique, injectée dans BOOK_CLASS en --lang fr
# SEULEMENT.
#
# Ces trois réglages sont des choix éditoriaux français (v0.17, arbitrage nº 1),
# pas des correctifs techniques. Laissés inconditionnels, ils composaient le
# livre ALLEMAND en césure française, avec des espaces fines devant « : ; ! ? »
# et un séparateur de légende « Abb. 1 -- » là où l'allemand veut « Abb. 1: ».
#
# En --lang de, les deux marqueurs sont remplacés par du vide : babel reste
# chargé avec ngerman par DARC-ausbildungsmaterialien.sty (l. 7-8), soit
# exactement ce que compose le DARC. \DARCnotransform survit sans dommage —
# sa garde \@ifundefined ne trouve pas le transform et ne fait rien.
# ---------------------------------------------------------------------------
BABEL_FRANCAIS = r"""\babelprovide[import, main, transforms = punctuation.space]{french}"""

CONVENTIONS_FRANCAISES = r"""% Conventions françaises complètes (décision de Pierre, arbitrage nº 1).
% Écrites ici plutôt qu'héritées de frenchb : on obtient l'aspect voulu sans
% embarquer ses redéfinitions de notes, de \@ et de captions.
\AddToHook{begindocument}{%
	% Puces en tiret cadratin, à tous les niveaux.
	\renewcommand{\labelitemi}{\textemdash}%
	\renewcommand{\labelitemii}{\textemdash}%
	\renewcommand{\labelitemiii}{\textemdash}%
	\renewcommand{\labelitemiv}{\textemdash}%
	% Séparateur de légende : « Fig. 1 -- légende » au lieu de « Fig. 1: ».
	\renewcommand*{\captionformat}{~\textendash~}%
}
% Listes resserrées, à la française. Réglé par crochet d'environnement plutôt
% qu'avec enumitem : le corpus place beaucoup de listes DANS des tcolorbox,
% où un paquet de listes supplémentaire ajouterait un facteur de risque.
\AddToHook{env/itemize/begin}{\setlength{\itemsep}{0pt}\setlength{\parsep}{0pt}}
\AddToHook{env/enumerate/begin}{\setlength{\itemsep}{0pt}\setlength{\parsep}{0pt}}
\AddToHook{env/description/begin}{\setlength{\itemsep}{0pt}\setlength{\parsep}{0pt}}"""

# ---------------------------------------------------------------------------
# v0.23 — Formats de page (feuille d'arbitrage nº 8, D2 = variante C, D3a).
#
# Un PARAMÈTRE plutôt qu'une classe jumelle : une seule classe à maintenir, et
# tout correctif de mise en page profite aux deux formats. C'est aussi ce qui
# rend possible D1(a) — le NEA restant en A4 pendant que N, E et A passent en
# 20 x 24.
#
# « marge » est la largeur de la colonne de marge ; elle sert AUSSI à la
# précompilation du dessin 202, seul dessin du corpus coté en absolu.
#
# « folio » n'est pas une valeur devinée mais le résultat de
#     2 x ( paperwidth/2 - (inner + textwidth/2) )
# le bloc texte n'étant pas centré sur le papier. Un espace ajouté à gauche ne
# déplaçant le centre que de sa moitié, le facteur 2 est nécessaire.
# ---------------------------------------------------------------------------
FORMATS = {
    "a4": {
        "papier": "a4paper",
        "inner": "18mm", "textwidth": "118mm",
        "top": "25mm", "bottom": "22mm",
        "sep": "7mm", "marge": "52mm",
        "folio": "56mm",
        "commentaire": "Maquette A4 : 18 + 118 (texte) + 7 (sép.) + 52 (marge) + 15 = 210 mm",
    },
    "20x24": {
        "papier": "paperwidth=200mm,paperheight=240mm",
        "inner": "15mm", "textwidth": "125mm",
        "top": "20mm", "bottom": "18mm",
        "sep": "6mm", "marge": "42mm",
        "folio": "45mm",
        "commentaire": "Maquette 20 x 24 (variante C) : 15 + 125 + 6 + 42 + 12 = 200 mm",
    },
    # v0.23 — maquette demandée par Pierre le 20/08/2026, après lecture du N
    # composé en variante C : le 20 x 24, mais SANS toucher à la colonne de
    # marge, qui reste à ses 52 mm d'A4.
    #
    # Le motif est mesurable. En variante C, la marge tombe à 33,6 % de la
    # colonne de texte, contre 44,1 % en A4 : la maquette 2/3-1/3 se défait, et
    # toute figure de marge est composée 19 % plus petite — or ces schémas
    # portent du texte. Ici le rapport remonte à 45,6 %, soit au-dessus de
    # l'A4, et les figures de marge retrouvent EXACTEMENT leur taille A4, le
    # dessin 202 compris, qui se précompile à nouveau à 52 mm.
    #
    # Le prix est en pages : la colonne de texte tombe de 125 à 114 mm. Estimé
    # à 331 pages contre 302 en variante C, par un modèle en 1/surface calibré
    # sur l'A4 et vérifié à 0,2 % sur la variante C réellement compilée.
    #
    # Le folio retombe sur 56 mm, la valeur de l'A4 : 2 x (100 - (15 + 57)).
    # C'est une coïncidence arithmétique, pas un choix.
    "20x24-marge": {
        "papier": "paperwidth=200mm,paperheight=240mm",
        "inner": "15mm", "textwidth": "114mm",
        "top": "20mm", "bottom": "18mm",
        "sep": "7mm", "marge": "52mm",
        "folio": "56mm",
        "commentaire": "Maquette 20 x 24, colonne de marge d'A4 conservee : "
                       "15 + 114 + 7 + 52 + 12 = 200 mm",
    },
    # v0.38 — A5 hoch de WIRmachenDRUCK (feuille nº 13) : UNE colonne, bloc
    # centré, donc folio sur l'axe : 2 x (74 - (18 + 56)) = 0. Zone de
    # sécurité de l'imprimeur : 5 mm du bord fini, à vérifier sur épreuve
    # pour le folio. « precompile » remplace la largeur de marge, nulle ici,
    # pour la précompilation du dessin 202.
    "a5": {
        "papier": "paperwidth=148mm,paperheight=210mm",
        "inner": "18mm", "textwidth": "112mm",
        "top": "18mm", "bottom": "20mm",
        "sep": "0mm", "marge": "0mm",
        "folio": "0mm",
        "une_colonne": True, "precompile": "80mm",
        "commentaire": "Maquette A5 sur une colonne : 18 + 112 + 18 = 148 mm",
    },
}


def geometrie_de(fmt):
    """Rend le \\geometry et le \\cfoot correspondant au format demandé."""
    f = FORMATS[fmt]
    geom = (
        "% " + f["commentaire"] + "\n"
        "\\geometry{" + f["papier"] + ",twoside,"
        "inner=" + f["inner"] + ",textwidth=" + f["textwidth"] + ","
        "top=" + f["top"] + ",bottom=" + f["bottom"] + ",%\n"
        "\tmarginparsep=" + f["sep"] + ",marginparwidth=" + f["marge"] + "}"
    )
    folio = ("\\cfoot*{\\Ifthispageodd{\\hspace*{" + f["folio"] + "}}"
             "{\\hspace*{-" + f["folio"] + "}}\\pagemark}")
    return geom, folio


BOOK_CLASS = r"""\ProvidesClass{FiftyOhmBook}
@NB@
% Classe « livre » dérivée de FiftyOhm.cls (une colonne, marges identiques).
\disable@package@load{physics}{}
\LoadClass[ngerman,10pt,twoside,open=right,twocolumn=false,fontsize=10pt,parskip=half-,listof=leveldown,bibliography=leveldown]{scrreprt}

\input{settings-pre.tex}

\RequirePackage{DARC-ausbildungsmaterialien}
\RequirePackage{csquotes}
\providecolor{DARClightgray}{cmyk}{0,0,0,.1}

% ---------------------------------------------------------------------------
% v0.17 (A1) — Typographie française.
%
% Le .sty ci-dessus fait \PassOptionsToPackage{ngerman}{babel} : sans ce qui
% suit, tout le livre français est coupé selon les règles ALLEMANDES.
% Mesuré : « ali-men-ta-ti-on » et « ray-onne-ment » au lieu de
% « ali-men-ta-tion » et « rayon-ne-ment ».
%
% On emploie le mode MODERNE de babel plutôt que french.ldf (frenchb) : sous
% LuaTeX, les espaces fines avant « : ; ! ? » sont insérées par transformation
% de NŒUDS, et non en rendant ces caractères actifs. Le corpus est saturé de
% siunitx, tcolorbox, circuitikz et pgfplots, dont la syntaxe de clés repose
% sur le deux-points : un « : » actif y serait une source de conflits.
%
% Chaque règle du transform insère « penalty = 10000 » avant l'espace : la
% ponctuation haute ne peut plus basculer en début de ligne.
% Le transform est attaché à la LOCALE : le contenu allemand résiduel garde
% ses espacements corrects.
% ---------------------------------------------------------------------------
@BABEL_FRANCAIS@

% ---------------------------------------------------------------------------
% v0.17 (A1) — Le transform et les dessins TikZ ne s'entendent pas.
%
% Sur un nœud pgf sans police résolue, le moteur de transforms casse :
%   babel-transforms.lua:462: attempt to index a nil value (local 'base_font')
% La compilation de la classe N s'arrêtait au dessin 587 (circuitikz), sans
% produire de PDF. Reproduit isolément sur ce seul dessin ; 579 dessins du
% corpus emploient circuitikz, l'exposition est donc générale.
%
% \disablelocaletransform agit par ATTRIBUT, donc localement au groupe de
% l'environnement : le texte courant garde ses espaces fines. Vérifié par
% mesure — hors dessin, « alpha : beta ; gamma ! delta ? » fait toujours
% 124,89 pt (contre 128,39 pt sans transform).
%
% La garde \@ifundefined est indispensable : babel lève une erreur
% « transform-not-available » si le transform n'est pas défini pour la langue
% courante, et un dessin peut être composé sous ngerman.
% ---------------------------------------------------------------------------
\makeatletter
\newcommand{\DARCnotransform}{%
	\@ifundefined{bbl@ATR@punctuation.space@\languagename @}%
		{}{\disablelocaletransform{punctuation.space}}%
}
\makeatother
\AddToHook{env/tikzpicture/begin}{\DARCnotransform}
\AddToHook{env/circuitikz/begin}{\DARCnotransform}

@CONVENTIONS_FRANCAISES@

% v0.17 (A2) — requis par le clamp de \DARCimage, ajouté en queue de
% settings.tex ; chargé ici pour être disponible avant l'\input.
\RequirePackage{adjustbox}

\input{settings.tex}

% ---------------------------------------------------------------------------
% v0.19 (B1) — Nombres gras dans les énoncés de question.
%
% L'amont demande DÉJÀ le gras mathématique pour la police des énoncés :
%     \newkomafont{questiontext}{\bfseries\boldmath}
% (DARC-ausbildungsmaterialien.sty, l. 42). Mais settings.tex charge
% unicode-math avec \setmathfont{Libertinus Math} et ne déclare AUCUNE version
% mathématique grasse. Sous unicode-math, \boldmath est alors sans effet, et
% sans le moindre avertissement.
%
% Conséquence mesurée : tout nombre composé en mode mathématique restait maigre
% au milieu d'un énoncé gras. Le parseur amont produit « $230$\,V » pour
% « 230 V », si bien que 418 énoncés étaient concernés — N 102, E 122, A 194,
% soit un sur quatre. Relevé par Pierre sur les questions EJ109, EJ116 et
% EJ119 du livre E, puis compté sur les trois classes.
%
% Libertinus Math n'a pas de fonte grasse compagne : le gras est donc
% SYNTHÉTIQUE (FakeBold). Vérifié sur document réduit avant application — sans
% cette ligne le nombre reste maigre, avec elle il suit le gras de l'énoncé.
%
% Placé après \input{settings.tex} : unicode-math doit être chargé et la police
% mathématique normale déjà fixée.
% ---------------------------------------------------------------------------
\setmathfont[version=bold, FakeBold=2]{Libertinus Math}

% ---------------------------------------------------------------------------
% v0.36 — Tiret des plages de valeurs (décision de Pierre, 11/10/2026).
%
% settings.tex (l. 53) règle range-phrase=-- : en mode texte, « -- » donne bien
% un tiret demi-cadratin, mais le corpus écrit ses plages en mode
% MATHÉMATIQUE ($\qtyrange{28}{29.7}{\mega\hertz}$), où « -- » compose DEUX
% signes moins : « 28 − −29,7 MHz ». Aucune erreur, aucun avertissement.
% Relevé par Pauline F4LDR (N p. 178, « 1240 – – 1300 MHz ») ; 12 occurrences
% au texte extrait de N a.4, ~95 dans nos sources des cinq livres. Le livre
% allemand a le même défaut (defauts-amont.md).
%
% \text{} rend le tiret en police de texte dans les deux modes.
% ---------------------------------------------------------------------------
\sisetup{range-phrase=\text{--}}

% ---------------------------------------------------------------------------
% v0.17 (A3) — Remplissage vertical.
%
% La classe amont FiftyOhm.cls fait \raggedbottom ; cette classe-ci ne l'avait
% pas repris et composait donc en \flushbottom (mesuré : \@textbottom = \relax).
% Conséquence : le blanc laissé par un objet insécable renvoyé à la page
% suivante était DISTRIBUÉ entre les paragraphes au lieu d'être rassemblé en
% bas de page — 93 pages « Underfull \vbox » en N, 41 en E, 172 en A.
% ---------------------------------------------------------------------------
\raggedbottom

% Maquette 2/3 texte, 1/3 marge (notes, photos, encadrés). Les cotes exactes
% sont posées juste en dessous, d'après le format demandé (v0.23) : les écrire
% ici aussi les rendrait fausses dès qu'on quitte l'A4.
\usepackage{geometry}
% twoside : « inner » = côté reliure ; la colonne de marge (marginpar) bascule
% automatiquement côté extérieur (droite sur page impaire, gauche sur page paire).
@GEOMETRIE@
\setlength{\marginparpush}{6pt}
% Comme dans kaobook : marginfix réordonne les \marginpar de chaque page
% pour qu'aucune note/figure de marge ne déborde sous le bas de page ;
% les notes trop basses sont remontées ou reportées à la page suivante.
\RequirePackage{marginfix}
% Folio centré sur le PAPIER (et non sur le bloc texte, décentré de 28 mm) :
% \cfoot centre sur le bloc texte ; l'espace fantôme de 56 mm déplace le centre
% optique de +28 mm (page impaire) ou -28 mm (page paire) vers le milieu du papier.
\RequirePackage[automark]{scrlayer-scrpage}
\clearpairofpagestyles
@FOLIO@
\pagestyle{scrheadings}
% Les grands schémas/tableaux peuvent déborder dans la colonne de marge,
% toujours côté EXTÉRIEUR (droite sur page impaire, gauche sur page paire) :
\AddToHook{begindocument}{%
	\renewcommand{\FullWidth}[1]{%
		\par\noindent
		\Ifthispageodd{}{\hspace*{-\dimexpr\marginparsep+\marginparwidth\relax}}%
		\begin{minipage}{\dimexpr\textwidth+\marginparsep+\marginparwidth\relax}
			#1%
		\end{minipage}\par
	}%
}

\RequirePackage{imakeidx}
\makeindex[intoc]

% ---------------------------------------------------------------------------
% Boîte des questions d'examen : fond clair, lisible aussi en niveaux de gris.
% Les couleurs sont définies pour bien contraster une fois converties en gris
% (impression N&B) : fond très clair, filet et bandeau nettement plus foncés.
% ---------------------------------------------------------------------------
\definecolor{QuestionBack}{gray}{0.955}   % fond de la boîte (gris très clair)
\definecolor{QuestionFrame}{cmyk}{.8,.15,0,.35} % filet (bleu foncé -> gris moyen)
\definecolor{QuestionRule}{gray}{0.75}    % filet séparateur question/réponses

\tcbuselibrary{skins,breakable}
\tcbset{
	questionboxstyle/.style={
		enhanced, breakable,
		colback=QuestionBack, colframe=QuestionFrame,
		boxrule=0.4pt, leftrule=2.2pt,
		arc=1.2pt, outer arc=1.2pt,
		left=6pt, right=6pt, top=5pt, bottom=5pt,
		boxsep=2pt,
		before skip=8pt, after skip=8pt,
	},
}

% Étiquette du numéro de question, en gras, contrastée en gris aussi.
\definecolor{QuestionLabel}{cmyk}{.8,.15,0,.4}
\addtokomafont{questionlabel}{\color{QuestionLabel}}

% Enveloppe de boîte pour les questions : le renderer Python entoure chaque
% bloc question de \begin{DARCQuestionBox} ... \end{DARCQuestionBox}.
% ---------------------------------------------------------------------------
% v0.6 — Parasite « „, » avant chaque liste à puces.
% settings.tex (dépôt de contenus) fait \let\empty\relax juste après circuitikz.
% Un paquet chargé ensuite compare \ifx…\empty ; le test échoue et émet trois
% virgules, que la ligature TeX rend « „ » + « , ». Résultat : un faux guillemet
% allemand devant CHAQUE itemize, dans les deux langues et toutes les éditions.
% On rend à \empty sa valeur LaTeX dans le seul groupe de la liste : circuitikz
% conserve le contournement dont il a besoin partout ailleurs.
% ---------------------------------------------------------------------------
\makeatletter
\AddToHook{env/itemize/before}{\let\empty\@empty}
\AddToHook{env/enumerate/before}{\let\empty\@empty}
\AddToHook{env/description/before}{\let\empty\@empty}
\makeatother

\newtcolorbox{DARCQuestionBox}{questionboxstyle}

% ---------------------------------------------------------------------------
% v0.5 — Encart « En France » : compléments nationaux français ajoutés au
% contenu allemand. Le repère visuel doit être IMMÉDIAT (le lecteur doit savoir
% en un coup d'œil qu'il quitte le droit allemand) et rester lisible en niveaux
% de gris : bandeau de titre foncé à texte blanc, filet gauche épais, fond clair
% distinct de celui des boîtes de questions (0,955).
% ---------------------------------------------------------------------------
\RequirePackage{etoolbox}
\definecolor{FranceBlue}{cmyk}{1,.72,0,.28}   % bleu -> gris foncé en N&B
\definecolor{FranceRed}{cmyk}{0,.85,.8,.12}   % rouge -> gris moyen en N&B
\definecolor{FranceBack}{gray}{0.985}         % fond très clair
\newcommand{\DARCFranceTitle}{En France}
\newcommand{\DARCFranceSub}[1]{\ifstrempty{#1}{}{\space\textbar\space #1}}
\newtcolorbox{DARCFranceBox}[1][]{%
	enhanced, breakable,
	colback=FranceBack, colframe=FranceBlue,
	boxrule=0.4pt, leftrule=2.6pt,
	arc=1.2pt, outer arc=1.2pt,
	left=6pt, right=6pt, top=5pt, bottom=5pt,
	boxsep=2pt,
	before skip=9pt, after skip=9pt,
	fonttitle=\sffamily\bfseries\small,
	coltitle=white, colbacktitle=FranceBlue,
	toptitle=2pt, bottomtitle=2pt,
	titlerule=1.2pt, titlerule style=FranceRed,
	title={\DARCFranceTitle\DARCFranceSub{#1}},
}
\RequirePackage{collcell}
% Décalage vertical constant entre la lettre de réponse (sans-serif gras) et le
% texte de réponse (serif), dû à la différence de métrique des polices.
\newcommand{\ptxcdLetterRaise}{8.3pt}

% Alignement des lettres de réponse (A/B/C/D) avec les réponses. La colonne
% « q » reste en fer à droite (comme d'origine) ; le décalage vertical vient
% de ce que la cellule-lettre et la cellule-réponse ne partagent pas la même
% ligne de base. On force les deux à s'aligner par le haut avec un même
% réglage \p[t] et une origine de ligne de base commune.
\AddToHook{begindocument}{%
	\expandafter\let\csname NC@find@q\endcsname\relax
	\expandafter\let\csname NC@rewrite@q\endcsname\relax
	\newcolumntype{q}{>{\raggedleft\usekomafont{questionlabel}\vspace*{-\ptxcdLetterRaise}}p{0.15\linewidth}<{\hspace*{1ex}}}%
	\expandafter\let\csname NC@find@t\endcsname\relax
	\expandafter\let\csname NC@rewrite@t\endcsname\relax
	\newcolumntype{t}{>{\RaggedRight\let\newline\\\arraybackslash\hspace{0pt}}p{0.85\linewidth}}%
}

% Unités du build interne absentes des fichiers publics :
\AddToHook{package/siunitx/after}{%
	\DeclareSIUnit{\dBd}{dBd}%
	\DeclareSIUnit{\oszidiv}{DIV}%
	\DeclareSIUnit{\milliOhm}{\milli\ohm}%
	\DeclareSIUnit{\mOhm}{\milli\ohm}%
	\DeclareSIUnit{\kiloOhm}{\kilo\ohm}%
	\DeclareSIUnit{\dBuV}{dBµV}%
	\DeclareSIUnit{\sps}{Sps}%
	\DeclareSIUnit{\dBc}{dBc}%
	% v0.37 — trois unités des corrigés amont (defauts-amont.md § 27).
	\DeclareSIUnit{\Ohm}{\ohm}%
	\DeclareSIUnit{\decibelmilliwatt}{dBm}%
	\DeclareSIUnit{\dezibel}{dB}%
}
% Le contenu utilise parfois siunitx de façon non stricte (préfixe seul,
% nombres comme 10^3...) : on dégrade ces erreurs en avertissements.
\ExplSyntaxOn
\msg_redirect_module:nnn {siunitx} {error} {warning}
\ExplSyntaxOff

% Robustesse : image manquante -> encadré au lieu d'une erreur fatale.
\RequirePackage{cancel}
\RequirePackage{letltxmacro}
\AddToHook{begindocument}{%
	\providecommand{\MarginWarning}[1]{\MarginAttention{#1}}%
	\LetLtxMacro\ptxcdRealIncludegraphics\includegraphics
	\RenewDocumentCommand{\includegraphics}{O{}m}{%
		\IfFileExists{#2}{\ptxcdRealIncludegraphics[#1]{#2}}{%
		\IfFileExists{#2.png}{\ptxcdRealIncludegraphics[#1]{#2}}{%
		\IfFileExists{#2.jpg}{\ptxcdRealIncludegraphics[#1]{#2}}{%
		\IfFileExists{#2.jpeg}{\ptxcdRealIncludegraphics[#1]{#2}}{%
			\fbox{\ttfamily fehlendes~Bild:~\detokenize{#2}}}}}}%
	}%
}

% ---------------------------------------------------------------------------
% v0.18 (B1) — Clamp des BLOCS INSÉCABLES : tableaux et formules hors texte.
%
% CONSTAT, mesuré sur les trois livres a.2 après réparation du clamp d'images :
% 180 débordements horizontaux subsistent, dont 151 sont du contenu insécable
% placé dans la COLONNE DE MARGE, large de 52 mm seulement :
%
%   tableau en marge            123     tableau dans le corps         3
%   formule hors texte en marge  25     figure en marge              11
%
% Un « tabular » est une hbox : il prend sa largeur naturelle et ne se coupe
% jamais. Une formule hors texte non plus. Dans 52 mm, les plus larges sortent
% du gabarit — jusqu'à 168,9 pt (59 mm) pour un tableau de sender_messungen,
% 97,2 pt pour une formule de modulatoren.
%
% Le clamp mesure le bloc composé et ne le réduit QUE s'il dépasse réellement
% la largeur disponible. Un tableau conforme n'est pas touché. Comme pour les
% images (A2), la réduction est proportionnelle : elle diminue la taille
% apparente de la police, ce qui est le compromis accepté — un tableau lisible
% en petit vaut mieux qu'un tableau qui sort de la page.
%
% LIMITE CONNUE, mesurée : les tableaux à colonne « X » échappent au clamp.
% tabularx fixe la largeur du tableau à \linewidth par construction ; \wd vaut
% donc exactement \linewidth même quand le contenu déborde, et la comparaison
% est toujours fausse. C'est le même aveuglement que celui de l'ancien clamp
% d'images, dont la mesure était constante — ici il ne concerne qu'une forme de
% tableau.
% Un tel tableau se corrige à la SOURCE, pas ici : c'est sa colonne rigide qui
% est trop large. Cas rencontré et résolu (B2, 14/08/2026) —
% widerstand_materialien (classe E) débordait de 28 pt avec un {lX}, parce que
% « Résistances à couche d'oxyde métallique » (39 caractères) ne tient pas dans
% une colonne « l » de la marge, là où l'allemand « Metalloxidschicht-
% widerstände » (28) passait. Passer la première colonne en « X » a suffi, sans
% toucher au texte.
% ---------------------------------------------------------------------------
\newsavebox{\DARCblocbox}
\newcounter{DARCtabreduit}
\newcounter{DARCmathreduit}

% Environnement tabulaire émis par le renderer LaTeX (grab du corps avec +b
% pour rester compatible avec le scan de tabularx) :
\ExplSyntaxOn
\NewDocumentEnvironment{DARCtabular}{m +b}{
	\par\medskip\noindent
	\sbox\DARCblocbox{
		\str_if_in:nnTF {#1} {X}
			{\begin{tabularx}{\linewidth}{#1}#2\end{tabularx}}
			{\begin{tabular}{#1}#2\end{tabular}}
	}
	\ifdim\wd\DARCblocbox>\linewidth
		\stepcounter{DARCtabreduit}
		\resizebox{\linewidth}{!}{\usebox\DARCblocbox}
	\else
		\usebox\DARCblocbox
	\fi
	\par\medskip
}{}
\ExplSyntaxOff

% Formules hors texte. Le contenu est composé en \displaystyle dans une hbox,
% mesuré, puis réduit s'il déborde. displaymath n'étant pas numéroté, rien
% n'est perdu au passage. Les formules conformes sont simplement centrées,
% comme avant.
% La redéfinition est posée dans « begindocument » et NON ici : amsmath est
% chargé plus loin dans la chaîne et redéfinit displaymath, écrasant
% silencieusement toute redéfinition antérieure. Vérifié par mesure — placée
% dans le corps de la classe, elle ne se déclenchait jamais (compteur à zéro
% alors qu'une formule mesurée à 188,6 pt pour 142,3 pt disponibles aurait dû
% être réduite) ; posée dans le hook, elle agit.
\AddToHook{begindocument}{%
	\renewenvironment{displaymath}
		{\par\addvspace{\abovedisplayskip}%
		 \setbox\DARCblocbox\hbox\bgroup$\displaystyle}
		{$\egroup
		 \noindent
		 \ifdim\wd\DARCblocbox>\linewidth
			 \stepcounter{DARCmathreduit}%
			 \makebox[\linewidth][c]{\resizebox{\linewidth}{!}{\usebox\DARCblocbox}}%
		 \else
			 \makebox[\linewidth][c]{\usebox\DARCblocbox}%
		 \fi
		 \par\addvspace{\belowdisplayskip}}%
}

\makeatletter
\AddToHook{enddocument/afterlastpage}{%
	\ifnum\value{DARCtabreduit}>\z@
		\@latex@warning@no@line{\arabic{DARCtabreduit} tableau(x) reduit(s)
			pour tenir dans la largeur disponible}%
	\fi
	\ifnum\value{DARCmathreduit}>\z@
		\@latex@warning@no@line{\arabic{DARCmathreduit} formule(s) reduite(s)
			pour tenir dans la largeur disponible}%
	\fi}
\makeatother

\AddToHook{begindocument/end}{%
	% Macros du build interne absentes des fichiers publics :
	\providecommand{\MarginWebInDepth}[1]{\WebInDepth{#1}}%
	\providecommand{\QuestionPictureLeft}{\QuestionMD}%
	\providecommand{\QuestionPictureTwo}{\QuestionTwoCol}%
	\providecommand{\QuestionFourCol}{\QuestionTwoCol}%
	\providecommand{\QuestionPictureSmall}{\QuestionMD}%
}

% ---------------------------------------------------------------------------
% v0.26 (build_book.py) — Une figure ne se sépare plus de sa légende.
%
% CAUSE, et elle est de notre fait. L'amont protégeait déjà le couple :
% \WebMargin valait \noindent\parbox{\linewidth}{#1}, et un \parbox ne se
% coupe pas. Le patch du .sty (§ « \WebMargin compose dans le corps ») l'a
% rendu sécable pour qu'un grand tableau cesse de déborder sous le bas de
% page — et a du même coup retiré la protection des FIGURES.
%
% MESURÉ sur les PDF de la a.3, avant correction : 8 légendes ouvrent une
% page sans leur figure — N 5, A 1, SWL 2, E 0. Le relecteur n'en avait
% signalé qu'une (figure 2.29, p. 57-58 de la a.2).
%
% POURQUOI ICI plutôt que dans \WebMargin. Les huit cas se répartissent sur
% TROIS contextes : \WebMargin (corps), \Margin (note de marge) et le corps
% sans enveloppe. Restaurer le \parbox de \WebMargin n'en couvrirait qu'une
% partie. \DARCfigbloc s'applique là où l'image et sa légende sont émises
% ensemble, donc partout.
%
% LIMITE ASSUMÉE, décidée par Pierre le 26/08/2026 : les TABLEAUX restent
% sécables. Un tableau plus haut qu'une page doit pouvoir se couper, sous
% peine de déborder — c'est précisément le défaut que le patch du .sty
% corrigeait. Si le contrôle signale un jour une légende de tableau
% orpheline, elle se traitera à part.
%
% Le \par de tête et de queue est nécessaire : sans lui, la minipage
% s'accolerait au paragraphe voisin au lieu de former un bloc.
\newcommand{\DARCfigbloc}[1]{%
	\par\noindent\begin{minipage}{\linewidth}#1\end{minipage}\par
}

% ---------------------------------------------------------------------------
% v0.27 (build_book.py) — L'adresse d'un lien, imprimée à côté du libellé.
%
% Un lien hypertexte ne vaut qu'à l'écran. Sur papier, « ici » ne mène nulle
% part : mesuré sur le PDF de la classe N, AUCUNE des 111 adresses du corpus
% n'y était visible. Décision de Pierre du 26/08/2026, en vue de l'impression.
%
% \nolinkurl plutôt que \url : le libellé porte déjà le lien cliquable, en
% faire un second sur l'adresse serait redondant. La police à chasse fixe et
% le corps réduit distinguent l'adresse du texte courant sans l'imposer.
\newcommand{\DARClienurl}[1]{\,\textup{({\small\nolinkurl{#1}})}}

% ---------------------------------------------------------------------------
% v0.13 (build_book.py) — Notes de marge plus hautes que la page.
%
% CAUSE. Dans latex.ltx, \marginpar se termine par \@xympar, qui appelle
% \end@float — donc \@largefloatcheck. Une note de marge est, pour LaTeX, un
% flottant : d'où le message « Float too large for page by ... » alors
% qu'aucun environnement flottant n'apparaît dans le contenu rendu.
% \@largefloatcheck ne fait qu'écrêter \ht\@currbox (une COPIE) ; la boîte
% réellement placée, \@marbox, garde sa hauteur. marginfix, qui gère une
% colonne de marge de \textheight, ne peut alors jamais la placer : il la
% conserve, puis lève « lost some margin notes » à \end{document}.
%
% PARADE. Mesurer la note à \marginparwidth ; si elle dépasse la hauteur
% disponible, la composer dans le CORPS du texte, en boîte sécable, au lieu de
% la marge. La mesure est faite sans effet de bord : compteurs restaurés,
% écritures .aux/.lof/.idx neutralisées, \label et \index désactivés.
% ---------------------------------------------------------------------------
\newsavebox{\DARCmarginfitbox}
\newlength{\DARCmarginmaxheight}
\newcounter{DARCmargindemoted}
\AddToHook{begindocument}{\setlength{\DARCmarginmaxheight}{\textheight}}
\makeatletter
\def\DARC@gobbleopt[#1]#2{}
\newcommand*{\DARC@ctrsave}{%
	\begingroup
		\def\@elt##1{\noexpand\setcounter{##1}{\the\value{##1}}}%
		\xdef\DARC@ctrrestore{\cl@@ckpt}%
	\endgroup}
\renewcommand{\DARCmarginpar}[1]{%
	\DARC@ctrsave
	\begingroup
		\let\label\@gobble
		\renewcommand{\index}{\@ifnextchar[\DARC@gobbleopt\@gobble}%
		\let\protected@write\@gobblethree
		\global\setbox\DARCmarginfitbox\vbox{%
			\hsize\marginparwidth \@parboxrestore \@marginparreset
			\setupDARCmargin #1\par}%
	\endgroup
	\DARC@ctrrestore
	\ifdim\dimexpr\ht\DARCmarginfitbox+\dp\DARCmarginfitbox\relax>\DARCmarginmaxheight
		\stepcounter{DARCmargindemoted}%
		\@latex@warning{Note de marge trop haute pour la colonne
			(\the\dimexpr\ht\DARCmarginfitbox+\dp\DARCmarginfitbox\relax\space>\space
			\the\DARCmarginmaxheight) -- composee dans le corps du texte}%
		\par\addvspace{\medskipamount}%
		\begingroup
			\tcbset{marginboxstyle/.append style={breakable}}%
			\setupDARCmargin #1\par
		\endgroup
		\addvspace{\medskipamount}%
	\else
		\marginpar{\setupDARCmargin #1}%
	\fi}
\AddToHook{enddocument/afterlastpage}{%
	\ifnum\value{DARCmargindemoted}>\z@
		\@latex@warning@no@line{\arabic{DARCmargindemoted} note(s) de marge
			composee(s) dans le corps du texte (trop hautes)}%
	\fi}
\makeatother
@UNE_COLONNE@
"""

# v0.38 — injectés à la place des marqueurs de BOOK_CLASS, sur demande seulement.
NB = r"""% v0.38 (--nb) — impression en noir et blanc : xcolor convertit TOUTES les
% couleurs en niveaux de gris dès leur définition (classe, encadrés, dessins
% TikZ). Doit précéder tout chargement de xcolor. Photos non touchées.
\PassOptionsToPackage{gray}{xcolor}"""

UNE_COLONNE = r"""% ---------------------------------------------------------------------------
% v0.38 — maquette sur UNE colonne (A5) : il n'y a plus de colonne de marge.
% Toute note de marge est composée dans le corps, en boîte sécable, par le
% chemin de la parade v0.13 ci-dessus — mais sans son avertissement « trop
% haute », qui garde son sens d'alerte : ici, c'est la règle.
%
% Les FIGURES de ces notes sont bornées à \DARCfigmargefacteur de la largeur.
% Elles sont appelées à 1.0\linewidth, pensées pour une colonne de 52 mm :
% composées telles quelles, elles prennent 112 mm. Mesuré sur le document
% réduit du 22/10/2026 : la fig. 1.3 (dessin 1050) occupait une page A5
% entière. Seul \DARCfigbloc est redéfini, le texte garde toute la largeur.
%
% v0.39 (07/11/2026, demande de Pierre) — borne de largeur 0,6 -> 0,45, et
% borne de HAUTEUR \DARCfighauteurmarge \textheight (au lieu de 0,8) : la
% largeur seule laissait les dessins élancés (669, 1046, 326, 51) occuper
% une demi-page ou plus dans le chapitre I.4 compilé le même jour.
% ---------------------------------------------------------------------------
\newcommand{\DARCfigmargefacteur}{0.45}
\newcommand{\DARCfighauteurmarge}{0.3}
\newcounter{DARCmargecorps}
\makeatletter
\renewcommand{\DARCmarginpar}[1]{%
	\stepcounter{DARCmargecorps}%
	\par\addvspace{\medskipamount}%
	\begingroup
		\setlength{\DARCimagemaxheight}{\DARCfighauteurmarge\textheight}%
		\renewcommand{\DARCfigbloc}[1]{%
			\par\noindent\hfil\begin{minipage}{\DARCfigmargefacteur\linewidth}##1%
			\end{minipage}\hfil\par}%
		\tcbset{marginboxstyle/.append style={breakable}}%
		\setupDARCmargin #1\par
	\endgroup
	\addvspace{\medskipamount}}
\AddToHook{enddocument/afterlastpage}{%
	\ifnum\value{DARCmargecorps}>\z@
		\@latex@warning@no@line{Maquette une colonne : \arabic{DARCmargecorps}
			note(s) de marge composee(s) dans le corps}%
	\fi}
\makeatother
% v0.40 — tableau du corps INSÉPARABLE de ce qui le suit (sa légende, ou la
% première ligne du paragraphe suivant). Le moteur émet la légende après
% \end{DARCtabular}, en paragraphe distinct : en A5, la légende du tableau des
% ROS (I.4) est partie seule en haut de la page suivante. Un \nopagebreak
% après le tableau NE SUFFIT PAS (mesuré : 3 légendes séparées sur 30
% positions). On mesure donc la place restante AVANT de poser le tableau :
% s'il ne reste pas de quoi loger tableau + 5 lignes, on passe à la page
% suivante — logique de \Needspace*. Mesuré au balayage : une légende d'une
% ligne demande 38 à 50 pt après le tableau (3 lignes = 36 pt laissaient
% encore 1 cas sur 30) ; 5 lignes couvrent une légende sur deux lignes.
% A5 seulement, pour ne pas changer la pagination des autres livres.
\newlength{\DARCtabbesoin}
\makeatletter
\ExplSyntaxOn
\RenewDocumentEnvironment{DARCtabular}{m +b}{
	\par\medskip
	\sbox\DARCblocbox{
		\str_if_in:nnTF {#1} {X}
			{\begin{tabularx}{\linewidth}{#1}#2\end{tabularx}}
			{\begin{tabular}{#1}#2\end{tabular}}
	}
	\ifdim\wd\DARCblocbox>\linewidth
		\stepcounter{DARCtabreduit}
		\sbox\DARCblocbox{\resizebox{\linewidth}{!}{\usebox\DARCblocbox}}
	\fi
	\setlength{\DARCtabbesoin}{\dimexpr\ht\DARCblocbox+\dp\DARCblocbox+5\baselineskip\relax}
	\penalty-100
	\begingroup
		\dimen@ii\pagegoal \advance\dimen@ii-\pagetotal
		\ifdim\DARCtabbesoin>\dimen@ii
			\ifdim\dimen@ii>\z@ \vfil \fi
			\penalty-\@M
		\fi
	\endgroup
	\noindent\usebox\DARCblocbox
	\par\nopagebreak\medskip
}{}
\ExplSyntaxOff
\makeatother"""

MASTER_HEADER_DE = r"""\documentclass{FiftyOhmBook}
\begin{document}
\begin{titlepage}
	\centering
	{\Huge\bfseries 50ohm.de\par}
	\vspace{1cm}
	{\LARGE @TITLE@\par}
	\vspace{2cm}
	{\large Erstellt aus den Inhalten von 50ohm.de\par}
	{\large 50ohm.de-Autorenteam, koordiniert durch das AJW-Referat des DARC e.\,V.\par}
	\vfill
	{\small Lizenz: CC BY 4.0 --- \url{https://github.com/DARC-e-V/50ohm-contents-dl}\par}
	{\small Kompiliert am \today\par}
\end{titlepage}
\tableofcontents
"""

MASTER_HEADER_FR = r"""\documentclass{FiftyOhmBook}
% Habillage du document en français (le contenu pédagogique et les questions
% officielles BNetzA restent en allemand) :
% v0.17 (A1) — la langue principale est désormais « french » (cf. BOOK_CLASS) :
% ces redéfinitions doivent viser french, faute de quoi elles n'ont plus AUCUN
% effet. babel fournit déjà « Table des matières » et « Chapitre » ; on les
% laisse par sécurité, mais « Fig. » et « Tab. » sont de vrais choix éditoriaux
% (babel donnerait « Figure » et « Table »), tout comme l'index.
\renewcaptionname{french}{\contentsname}{Table des matières}
\renewcaptionname{french}{\chaptername}{Chapitre}
\renewcaptionname{french}{\figurename}{Fig.}
\renewcaptionname{french}{\tablename}{Tab.}
\renewcaptionname{french}{\indexname}{Index alphabétique}
\AddToHook{begindocument}{\patchcmd{\setupDARCmargin}{Abb.}{Fig.}{}{}}
% Titres des encadrés : traduits par substitution directe dans le .sty copié.
\usepackage{tikz}
\usetikzlibrary{calc}
% Couleurs de la page de titre, choisies pour rester lisibles en niveaux de gris
% (le bandeau foncé passe en gris soutenu, le texte blanc reste contrasté).
\definecolor{TitleBand}{cmyk}{.9,.55,.1,.35}   % bleu profond
\definecolor{TitleAccent}{cmyk}{.05,.8,1,0}    % rouge DARC (accent fin)
\begin{document}
\begin{titlepage}
\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
	% Grand aplat vertical à droite : occupe ~1/3 de la largeur (rappel de la
	% maquette 2/3-1/3), avec la lettre de classe en filigrane.
	\fill[TitleBand] ($(current page.north east)+(0,0)$)
		rectangle ($(current page.south east)+(-0.34\paperwidth,0)$);
	% Filet d'accent à la jonction des deux zones
	\fill[TitleAccent] ($(current page.north east)+(-0.34\paperwidth,0)$)
		rectangle ($(current page.south east)+(-0.345\paperwidth,0)$);
	% Lettre(s) de classe, énorme(s), en réserve claire dans le bandeau.
	% Le nœud entier est construit côté Python : une lettre seule se pose à
	% l'horizontale, plusieurs s'empilent (cf. v0.20).
	@WATERMARK@
	% Bloc-titre dans la zone claire (2/3 gauche)
	% v0.29 — cotes verticales en fractions de \paperheight et corps de police
	% en fractions de \paperwidth. En A4 les coefficients redonnent EXACTEMENT
	% les valeurs d'origine (4,2 cm, 56 pt, 58 pt, 10 pt) : ils sont calés sur
	% le point TeX (1 pt = 1/72,27 in), donc \paperwidth = 597,50787 pt et non
	% 595,28 — l'erreur aurait décalé le filigrane de 0,8 pt.
	\node[anchor=west, align=left, text width=0.55\paperwidth]
		at ($(current page.west)+(0.09\paperwidth,0.1414141\paperheight)$)
		{{\fontsize{0.0937226\paperwidth}{0.0970699\paperwidth}\selectfont\bfseries 50\,Ohm}\\[0.0167362\paperwidth]
		 {\Large\color{TitleBand}\bfseries Préparation à l'examen radioamateur}};
	% Titre de l'ouvrage, sur le bandeau foncé, texte blanc
	\node[anchor=east, align=right, text=white, text width=0.30\paperwidth,
		font=\Large\bfseries]
		at ($(current page.east)+(-0.02\paperwidth,-0.0673401\paperheight)$)
		{@TITLE@};
	% Pied de page : source, licence, date (zone claire, bas de page)
	\node[anchor=south west, align=left, font=\small, text=black!70]
		at ($(current page.south west)+(0.09\paperwidth,0.0538721\paperheight)$)
		{Réalisé à partir des contenus de 50ohm.de (en allemand)\\
		 50ohm.de-Autorenteam, coordonné par le référat AJW du DARC e.\,V.\\
		 Traduit avec l'aide d'une IA par Pierre F4JWI\\[2pt]
		 Licence CC BY 4.0 --- \texttt{github.com/DARC-e-V/50ohm-contents-dl}\\
		 Version @VERSION@ --- compilée le \today};
\end{tikzpicture}
\end{titlepage}
\tableofcontents
"""

# v0.40 — page de titre du HAREC, maquette B (décision de Pierre sur épreuve,
# 07/11/2026). Remplace le contenu de la tikzpicture du gabarit commun : la
# fin « \end{tikzpicture} » reste celle du gabarit. Cotes en fractions du
# papier ; corps fixes, le HAREC n'existant qu'en A5.
TITRE_HAREC = r"""\begin{tikzpicture}[remember picture,overlay]
	% Bandeau étroit à droite, gris moyen (lisible en noir et blanc)
	\fill[black!55] (current page.north east)
		rectangle ($(current page.south east)+(-0.15\paperwidth,0)$);
	\node[rotate=90, anchor=south east, text=white,
		font=\fontsize{58}{58}\selectfont\bfseries]
		at ($(current page.north east)+(-0.035\paperwidth,-0.05\paperheight)$) {HAREC};
	% Titre et sous-titre dans la zone claire
	\node[anchor=west, align=left, text width=0.70\paperwidth]
		at ($(current page.west)+(0.09\paperwidth,0.14\paperheight)$)
		{{\fontsize{30}{34}\selectfont\bfseries\spaceskip=\fontdimen2\font\relax
		  @TITRE1@\\@TITRE2@\par}
		 \vspace{10pt}{\Large\bfseries\color{black!65} @SOUSTITRE@}};
	% Pied : source, licence, version, tenu dans la zone claire
	\node[anchor=south west, align=left, font=\footnotesize, text=black!70,
		text width=0.72\paperwidth]
		at ($(current page.south west)+(0.09\paperwidth,0.06\paperheight)$)
		{D'après les contenus de 50ohm.de\\
		 50ohm.de-Autorenteam, coordonné par le référat AJW du DARC e.\,V.\\
		 Adapté avec l'aide d'une IA par Pierre F4JWI\\[2pt]
		 Licence CC BY 4.0 --- \texttt{github.com/DARC-e-V/50ohm-contents-dl}\\
		 Version @VERSION@ --- compilée le \today};
"""

FR_TITLES = {
	"N": "Cours complet\\\\Classe N",
	"E": "Cours complet\\\\Classe E",
	"A": "Cours complet\\\\Classe A",
	"NE": "Cours complet\\\\Classes N et E",
	"EA": "Cours complet\\\\Classes E et A",
	"NEA": "Cours complet\\\\Classes N, E et A",
	# Le cursus SWL prepare l'examen DE du DARC — un insigne d'ecouteur,
	# pas une licence d'emission. Le titre le dit, pour qu'on ne le prenne
	# pas pour une quatrieme classe d'examen.
	"SWL": "Cours complet\\\\\u00c9coute des bandes",
	# v0.34 — le BIR n'est pas un « cours complet » de classe d'examen.
	# Rien sur le bandeau : « Manuel de l'élève » est le sous-titre, à gauche.
	# 11/10/2026 — décision de Pierre : le CIR devient CIR 1 et le BIR
	# devient CIR 2. Les répertoires restent cir/ et bir/.
	"CIR1": "",
	"CIR2": "",
	# v0.38 — rien sur le bandeau, comme le CIR.
	"HAREC": "",
	# v0.37 — le décompte est substitué une fois le livret composé.
	"CA": "Classe A\\\\@NCORRIGES@ corrigés sur @MCORRIGES@",
}
FR_CLASS_LETTER = {
	"N": "N", "E": "E", "A": "A", "NE": "NE", "EA": "EA", "NEA": "NEA",
	# Trois lettres : le filigrane les empile, comme pour NEA (v0.20).
	"SWL": "SWL",
	# v0.34 — lettres empilées dans le bandeau, comme NEA et SWL
	# (décision de Pierre sur épreuve, 30/09/2026). Quatre caractères depuis
	# le 11/10/2026 (C / I / R / 1) : pile à vérifier sur épreuve.
	"CIR1": "CIR1",
	"CIR2": "CIR2",
	# v0.38 — pas de filigrane : cinq lettres empilées ne tiennent pas dans
	# la hauteur d'un A5. À revoir sur épreuve si Pierre en veut un (D8).
	"HAREC": "",
	# v0.37 — le livret de corrigés porte la lettre de sa classe.
	"CA": "A",
}
# v0.35 — ouvrages FRANÇAIS autonomes : répertoire par défaut (à côté de ce
# script) et titre sur deux lignes, en tête de la page de titre.
# Mesuré le 03/10/2026 en Libertinus Serif gras au corps du BIR :
# « Certificat d'Initiation » fait 297 pt pour un bloc de 313 pt en 20 x 24,
# 312 pt pour 329 pt en A4 — il tient sur une ligne.
AUTONOMES = {
	"CIR1": ("cir", "Certificat d'Initiation", "à la Radio\\,—\\,1"),
	"CIR2": ("bir", "Certificat d'Initiation", "à la Radio\\,—\\,2"),
	# v0.38 — quatrième élément : le sous-titre (« Manuel de l'élève » si
	# absent). Titre et sous-titre PROVISOIRES, à arrêter par Pierre (D8).
	"HAREC": ("harec", "Préparer le certificat", "de radioamateur",
	          "Réglementation et technique"),
}

# v0.37 — livrets de corrigés (feuille d'arbitrage nº 12) : classe dont le
# livret suit le sommaire, puis titre sur deux lignes, comme AUTONOMES.
CORRIGES = {
	"CA": ("A", "Corrigés", "de la classe A"),
}
MOTIF_QUESTION = re.compile(r"\[question:([A-Z]{2}\d{3})\]")
_MOTIF_FIGURE = re.compile(r"\[(picture|photo):(\d+):([^:\]]+):")
_MOTIF_RENVOI = re.compile(r"\[ref:([^\]\s]+)\]")


def suffixer_etiquettes(texte: str, num: str) -> str:
    r"""v0.37 — rend uniques, dans le livret, les étiquettes d'un corrigé.

    Sur le site, chaque corrigé est une page : deux corrigés peuvent appeler
    le même dessin sous la même étiquette (806 dans AF106 et AF201, 943 deux
    fois). Réunis dans un livret, ils donneraient deux \label identiques, et
    le second [ref:] pointerait vers la figure de l'autre corrigé. Seuls les
    renvois à une étiquette DU MÊME corrigé sont suffixés : un renvoi vers
    l'extérieur reste tel quel, et validate_output() le signale orphelin.
    """
    propres = {m.group(3) for m in _MOTIF_FIGURE.finditer(texte)}
    texte = _MOTIF_FIGURE.sub(
        lambda m: f"[{m.group(1)}:{m.group(2)}:{m.group(3)}-{num}:", texte)
    return _MOTIF_RENVOI.sub(
        lambda m: (f"[ref:{m.group(1)}-{num}]" if m.group(1) in propres
                   else m.group(0)), texte)


def questions_appelees(md_file: Path) -> list:
    """Numéros des [question:…] d'une section, dans l'ordre, hors commentaires."""
    nums = []
    for ligne in md_file.read_text(encoding="utf-8").splitlines():
        if not ligne.lstrip().startswith("%"):
            nums += MOTIF_QUESTION.findall(ligne)
    return nums


def composer_corriges(chapters, contents, tr_dirs, tr_titles, lang, out,
                      question_renderer):
    """v0.37 — corps du livret de corrigés : rend (pièces, n, m, sections, index).

    n = corrigés composés ; m = corrigés amont des questions du livre.
    """
    amont_sol = contents / "contents" / "solutions"
    if lang == "fr":
        sources = [d / "solutions" for d in tr_dirs if (d / "solutions").is_dir()]
        if not sources:
            raise SystemExit("!! livret de corrigés : aucun répertoire solutions/ dans "
                             "les --translations (passer --translations traductions/A)")
        for d in tr_dirs:
            if not (d / "solutions").is_dir():
                continue
            man = d / "solutions-manifest.json"
            suivis = json.loads(man.read_text(encoding="utf-8")) if man.exists() else {}
            presents = sorted(f.stem for f in (d / "solutions").glob("*.md"))
            sans = [n for n in presents if n not in suivis]
            if sans:
                raise SystemExit(f"!! corrigé(s) traduit(s) absent(s) de {man.name} — "
                                 f"jamais signalé(s) en dérive : {' '.join(sans)}\n"
                                 f"   verifier_amont.py enregistrer --type corriges …")
            absents = [n for n in presents if not (amont_sol / f"{n}.md").exists()]
            if absents:
                raise SystemExit(f"!! corrigé(s) traduit(s) sans original amont "
                                 f"(renommé ou retiré ?) : {' '.join(absents)}")
    else:
        sources = [amont_sol]
    # Premier répertoire cité l'emporte, comme pour les sections.
    dispo = {}
    for s in reversed(sources):
        for f in s.glob("*.md"):
            dispo[f.stem] = f

    titre_corrige = "Corrigé" if lang == "fr" else "Lösungshinweis"
    pieces, vus, appelees, n_sections = [], [], set(), 0
    for ci, chapter in enumerate(chapters, 1):
        bloc = []
        for si, section in enumerate(chapter["sections"], 1):
            ident = section["ident"]
            md_file = contents / "contents/sections" / f"{ident}.md"
            for d in tr_dirs:
                if (d / "sections" / f"{ident}.md").exists():
                    md_file = d / "sections" / f"{ident}.md"
                    break
            if not md_file.exists():
                print(f"!! section manquante : {ident}", file=sys.stderr)
                continue
            entrees = []
            for num in questions_appelees(md_file):
                appelees.add(num)
                if num in dispo and num not in vus:
                    vus.append(num)
                    entrees.append(num)
            if not entrees:
                continue
            tex = []
            for num in entrees:
                with BookLaTeXRenderer(question_renderer=question_renderer) as renderer:
                    q = renderer.render(Document([f"[question:{num}]\n"]))
                texte = suffixer_etiquettes(dispo[num].read_text(encoding="utf-8"), num)
                with BookLaTeXRenderer(question_renderer=question_renderer) as renderer:
                    c = renderer.render(Document(texte.splitlines(keepends=True)))
                # Les intertitres d'un corrigé (« # Gegeben », « # Lösungsweg »)
                # sortent en \subsection : numérotés, au sommaire (47 entrées
                # sur le prototype), et décalant la numérotation. Même remède
                # que pour les pièces liminaires, en plus discret.
                c = re.sub(r"\\(?:sub)*section\*?\{", r"\\minisec{", c)
                tex.append(f"{q}\\minisec{{{titre_corrige}}}\n{c}\n\\bigskip\n")
            fichier = f"corriges_{ident}"
            (out / "sections" / f"{fichier}.tex").write_text(
                fix_latex("".join(tex)), encoding="utf-8")
            sec_title = tr_titles["sections"].get(ident, section["title"])
            # Même numéro que dans le livre, sections sautées comprises.
            bloc.append(f"\\setcounter{{section}}{{{si - 1}}}\n"
                        f"\\section{{{escape_latex(sec_title)}}}\n"
                        f"\\input{{sections/{fichier}.tex}}\n")
            n_sections += 1
        if bloc:
            ch_title = tr_titles["chapters"].get(chapter["title"], chapter["title"])
            pieces.append(f"\n\\setcounter{{chapter}}{{{ci - 1}}}\n"
                          f"\\chapter{{{escape_latex(ch_title)}}}\n" + "".join(bloc))

    orphelins = sorted(set(dispo) - appelees)
    if lang == "fr" and orphelins:
        raise SystemExit(f"!! corrigé(s) traduit(s) dont la question n'est plus appelée "
                         f"par le livre : {' '.join(orphelins)}")
    if not vus:
        raise SystemExit("!! livret de corrigés : aucun corrigé à composer")
    m = sum(1 for n in appelees if (amont_sol / f"{n}.md").exists())

    titre_index = "Index des questions" if lang == "fr" else "Fragenverzeichnis"
    index = [f"\n\\chapter*{{{titre_index}}}\n"
             f"\\addcontentsline{{toc}}{{chapter}}{{{titre_index}}}\n"
             "\\begin{multicols}{4}\\small\\raggedright\n"]
    # Page de l'ÉNONCÉ : le \label que la v0.18 pose dans la question même. Une
    # étiquette posée avant la boîte restait en bas de page quand la boîte
    # passait à la suivante (AF201, document réduit du 21/10/2026).
    index += [f"\\noindent {n}\\dotfill\\pageref{{DARCq@debut@{n}}}\\par\n"
              for n in sorted(vus)]
    index.append("\\end{multicols}\n")
    return pieces, len(vus), m, n_sections, "".join(index)

MASTER_FOOTER = r"""
\printindex
% v0.9 — Tout imprimeur exige un nombre de pages PAIR pour un dos carré collé.
% \cleardoublepage ajoute une page blanche si le corps finit sur une page impaire.
\cleardoublepage
\end{document}
"""

LATEXMKRC = r"""ensure_path('TEXINPUTS', '.:./img//:');
$pdf_mode = 4;
$MSWin_back_slash = 0;
$makeindex = 'makeindex %O -o %D %S';
"""


CLAMP_DARCIMAGE = r"""

% ---------------------------------------------------------------------------
% Clamp de \DARCimage — v0.17 (A2). Réécriture complète.
%
% CE QUI N'ALLAIT PAS. Le clamp v0.12 mesurait \wd d'une boîte obtenue en
% appelant la macro amont, laquelle se termine par \makebox[\linewidth][r/c].
% Cette mesure valait donc TOUJOURS \linewidth, jamais la taille de la figure.
% Vérifié par compilation sur quatre dessins d'essai, du minuscule au
% démesuré : 147,95 pt en colonne de marge et 335,74 pt dans le corps, sans
% une seule variation. Trois conséquences :
%
%   (a) aucun débordement n'était jamais détecté — le clamp n'a jamais rien
%       clampé, et la tentative « adjustbox/max size » de la v0.12 échouait
%       pour la même raison : elle s'appliquait PAR-DESSUS le makebox ;
%   (b) dès que la cible était inférieure à \linewidth, la comparaison était
%       vraie par construction et \resizebox réduisait une figure qui ne
%       débordait pas — au CARRÉ du facteur demandé. Une figure appelée à
%       0.5\linewidth sortait à 0.25\linewidth. 242 appels concernés
%       (N 27, E 111, A 104) : ce sont les « colonnes écrasées », les « notes
%       de marge illisibles » et les « figures trop petites » de la relecture ;
%   (c) la hauteur n'était comparée à rien. Un dessin de 1567 pt (553 mm)
%       traversait intact une page utile de 711 pt.
%
% CE QUE FAIT CELUI-CI. Il mesure \l_ptxcd_image_box — la boîte que l'autoscale
% amont vient de produire, AVANT tout \makebox — et ne réduit que si elle
% dépasse réellement la largeur demandée ou le plafond de hauteur. adjustbox
% conserve les proportions et n'agrandit jamais. Une figure conforme n'est
% plus touchée du tout.
%
% AMPLEUR MESURÉE (classe N, croisée avec le placement réel de chaque image) :
% 50 des 67 images de note de marge débordaient, jusqu'à +27,9 mm sur une
% colonne de 52 mm ; 7 des 89 images de corps, au plus +4,5 mm.
% ---------------------------------------------------------------------------
\newlength{\DARCimagemaxheight}
\AddToHook{begindocument}{\setlength{\DARCimagemaxheight}{0.8\textheight}}
\newcounter{DARCimagereduite}
\ExplSyntaxOn
\dim_new:N \l__DARCfr_target_dim
\RenewDocumentCommand{\DARCimage}{sO{Bild~zur~Prüfungsfrage~\l_ptxcd_question_tl}mm}{
	\par\smallskip
	\group_begin:
		\ptxcd_image_autoscale_setup:nnn {#1} {#3} {#4}
		\dim_set:Nn \l__DARCfr_target_dim {#3}
		\bool_lazy_or:nnTF
			{ \dim_compare_p:nNn {\box_wd:N \l_ptxcd_image_box} > {\l__DARCfr_target_dim} }
			{ \dim_compare_p:nNn {\box_ht_plus_dp:N \l_ptxcd_image_box} > {\DARCimagemaxheight} }
			{
				\stepcounter{DARCimagereduite}
				\makebox[\linewidth][c]{
					\adjustbox{max~width=\l__DARCfr_target_dim,
						max~totalheight=\DARCimagemaxheight}
						{\box_use:N \l_ptxcd_image_box}
				}
			}
			{
				\dim_compare:nNnTF {\box_wd:N \l_ptxcd_image_box} > {\linewidth}
					{ \makebox[\linewidth][r]{\box_use:N \l_ptxcd_image_box} }
					{ \makebox[\linewidth][c]{\box_use:N \l_ptxcd_image_box} }
			}
	\group_end:
}
\ExplSyntaxOff
\makeatletter
\AddToHook{enddocument/afterlastpage}{%
	\ifnum\value{DARCimagereduite}>\z@
		\@latex@warning@no@line{\arabic{DARCimagereduite} figure(s) ramenee(s)
			dans leur gabarit par le clamp \string\DARCimage}%
	\fi}
\makeatother

% Note : le clamp v0.12 (\DARCfitbox + \DARCimageUnclamped) est SUPPRIMÉ, et non
% commenté. Laissé en place il redéfinissait \DARCimage après celui-ci et
% l'aurait écrasé. Son analyse complète figure ci-dessus et dans la docstring.
"""

def chemin_toc(contents, edition):
    """Rend le chemin du sommaire, quelle que soit la casse de son nom.

    Les six sommaires historiques s'appellent A.json, E.json, N.json, NE.json,
    EA.json et NEA.json. Celui du cursus SWL, ajoute par l'amont en aout 2026,
    s'appelle « swl.json » — en minuscules. Plutot que d'ecrire cette
    exception en dur, on cherche d'abord le nom exact, puis on se rabat sur
    une comparaison insensible a la casse : une future edition nommee
    autrement passera sans nouvelle retouche.
    """
    exact = contents / "toc" / f"{edition}.json"
    if exact.is_file():
        return exact
    dossier = contents / "toc"
    if dossier.is_dir():
        for p in dossier.glob("*.json"):
            if p.stem.lower() == edition.lower():
                return p
    return exact          # inexistant : l'appelant produira l'erreur utile


# v0.34 — BIR : un bloc de figure en marge pris entre deux lignes de texte.
# Groupe 1 : la ligne de texte qui précède ; groupe 2 : le bloc entier.
# Le bloc doit être suivi d'une ligne de texte (ni vide, ni \begin, ni
# \Margin…) : sinon il formerait un paragraphe à lui seul.
# Le saut de ligne d'avant est un regard en arrière : consommé, il
# manquerait au bloc suivant quand deux figures se succèdent.
_BIR_FIGURE_DE_MARGE = re.compile(
    r"(?<=\n)((?!\\begin|\\end|\}|%)[^\n]+\n)"
    r"(\\Margin\{\\DARCfigbloc\{%\n(?:[^\n]*\n)*?\\label\{DARCfig:fin:[^}]*\}\}\n\}\n)"
    r"(?=(?!\\begin|\\end|\\Margin|\\Question)[^\n])")


def separer_paragraphes_bir(tex: str) -> str:
    """Rétablit la ligne vide avant une figure de marge (édition BIR)."""
    return _BIR_FIGURE_DE_MARGE.sub(lambda m: m.group(1) + "\n" + m.group(2), tex)


# v0.37 — \qty dont le nombre est un calcul : \cdot, \cancel, \frac, une
# parenthèse ou un exposant (deux niveaux d'accolades : \cancel{10^6},
# \frac{100}{100}). PAS toute macro : \qty{\pm 5}{\percent} est valide pour
# siunitx, et une première version trop large touchait 4 sections de N, E et A.
_QTY_NOMBRE = r"(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*"
_QTY_CALCUL = re.compile(
    r"\\qty\{(" + _QTY_NOMBRE + r"(?:\\cdot|\\cancel|\\frac|\(|\^)" + _QTY_NOMBRE + r")\}"
    r"\{((?:\\[A-Za-z]+)+)\}")


def fix_latex(text: str) -> str:
    """Corrige des idiomes du contenu que siunitx v3 rejette."""
    text = text.replace("\\qty{\\infty}", "\\infty\\,\\unit")
    # \qty{10^5} -> \qty{e5} (notation exigée par siunitx v3)
    # v0.37 — exposants négatifs aussi : \qty{10^{-6}}{\farad} est FATAL
    # (siunitx lit jusqu'à la fin du document). Huit occurrences, toutes dans
    # les corrigés amont ; aucune dans les sections.
    text = re.sub(r"\\qty\{10\^\{?(-?\d+)\}?\}", r"\\qty{e\1}", text)
    # v0.14 — \qty{120\pi}{\ohm} : siunitx v3 refuse un « nombre » contenant une
    # macro (« Invalid number '120\mitpi' »), puis part en runaway argument et fait
    # échouer toute la compilation. Idiome amont (nahfeld, naeherungsformel_2).
    text = re.sub(r"\\qty\{(\d*)\\pi\}\{(\\?\w+)\}", r"\1\\pi\\,\\unit{\2}", text)
    # v0.16 — \qty{0.05}{\lambda} : symétrique du cas ci-dessus, la macro est
    # cette fois dans l'UNITÉ. \lambda n'est pas une unité siunitx : passée
    # comme telle, elle est composée dans la police de texte droite, où le
    # glyphe U+1D706 est absent de Libertinus Serif. Le lambda DISPARAÎT du PDF
    # sans la moindre erreur — seulement un « Missing character » dans le
    # journal — et le lecteur lit « au moins 0,05 », sans unité.
    # Idiome amont (antennenformen_3). \num{} est conservé plutôt que le nombre
    # brut : c'est lui qui rend la virgule décimale française.
    text = re.sub(r"\\qty\{([0-9.,]+)\}\{\\lambda\}", r"\\num{\1}\\,\\lambda", text)
    # v0.21 — \qty{5}{8} : cette fois l'erreur porte sur les DEUX arguments.
    # « 8 » est passé comme unité de « 5 » là où l'auteur voulait \frac{5}{8}.
    # siunitx ne s'en plaint pas et compose « 58 » : barre de fraction perdue,
    # aucune erreur. Idiome amont (légende du dessin 650, appelée par
    # elektrische_verlaengerung_verkuerzung) ; le corps de la même section
    # écrit \frac{5}{8}\lambda trois fois, la coquille est certaine.
    # \ensuremath : \qty s'emploie aussi hors mode mathématique, où un \frac nu
    # ferait échouer la compilation. Une unité n'est jamais un nombre nu, donc
    # la règle ne peut pas mordre sur un \qty légitime.
    text = re.sub(r"\\qty\{([0-9.,]+)\}\{([0-9.,]+)\}",
                  r"\\ensuremath{\\frac{\1}{\2}}", text)
    # Coquilles du contenu source (à remonter upstream) :
    text = text.replace("1000 {\\mega\\hertz}", "1000\\,\\unit{\\mega\\hertz}")
    text = re.sub(r"\\qty\{([A-Za-z])\}\{", r"\1\\,\\unit{", text)
    text = text.replace("\\qty{+}{", "+\\,\\unit{")
    text = text.replace("${32}{\\milli\\watt}$", "$\\qty{32}{\\milli\\watt}$")
    # Macros d'unités utilisées brutes dans le texte (hors \unit/\qty) :
    text = re.sub(r" \\(milliOhm|mOhm|kiloOhm|dBuV|dBd)(?![A-Za-z])", r"\\,\\unit{\\\1}", text)
    # Marqueurs de labels contenant maths/espaces : assainir pour l'.aux
    _sanitize_ident = lambda s: re.sub(r"[^A-Za-z0-9_:.-]", "-", s)
    text = re.sub(r"\\label\{((?:[^{}]|\{[^{}]*\})*)\}",
                  lambda m: "\\label{" + _sanitize_ident(m.group(1)) + "}",
                  text)
    # v0.4 — Les \ref doivent subir EXACTEMENT la même normalisation, sinon un
    # ident non-ASCII produit un \label{a_st-rspektrum} orphelin face à un
    # \ref{a_störspektrum} -> « figure ?? » dans le PDF.
    text = re.sub(r"\\ref\{((?:[^{}]|\{[^{}]*\})*)\}",
                  lambda m: "\\ref{" + _sanitize_ident(m.group(1)) + "}",
                  text)
    text = text.replace("pla^it", "pla\\^{\\i}t")
    # Expression complète dans \qty : la sortir de siunitx
    text = re.sub(r"\\qty\{(\\d?frac\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})\}\{(\\?\w+)\}",
                  r"\1\\,\\unit{\2}", text)
    # v0.37 — même chose pour tout « nombre » qui est en fait un calcul :
    # macro (\cdot, \cancel, \frac devant une unité composée), parenthèse ou
    # exposant. siunitx v3 le refuse (« Invalid number ») et la compilation
    # meurt. Mesuré le 21/10/2026 sur les 685 expressions distinctes des
    # corrigés amont, composées une à une : 14 fatales, dont 6 de cette
    # famille (frequenzgenauigkeit, ladung_energie, spule_2). Les sections
    # n'en portent aucune — neutralité prouvée par génération.
    text = _QTY_CALCUL.sub(r"\\ensuremath{\1}\\,\\unit{\2}", text)
    # v0.37 — \num{10{:}1} : un rapport n'est pas un nombre. siunitx ne
    # s'arrête pas (simple avertissement « Invalid number ») mais n'imprime
    # RIEN : le corrigé AI306 sortait « mit einem -Tastkopf ». Le rapport est
    # rendu tel quel, deux-points ordinaire grâce aux accolades.
    text = re.sub(r"\\num\{(\d+)\{:\}(\d+)\}", r"\\ensuremath{\1{:}\2}", text)
    if UI_LANG == "fr":
        text = _proteger_rapports(text)
    return text


# v0.36 — Rapports « 10:1 », « 1:49 » écrits hors mode mathématique (sondes,
# baluns, transformateurs : 36 occurrences dans A et E, mesurées le
# 11/10/2026). Le transform punctuation.space de babel (v0.17) insère son
# espace fine devant TOUT deux-points — règle punctuation.space.3 de
# babel-fr.ini, qui ne regarde pas ce qui suit — et composait « 10 :1 ».
# Un deux-points mis en boîte lui échappe : babel ne descend pas dans les
# \hbox. Vérifié sur document réduit, corps du texte et \Question : « 1:49 »
# collé, le deux-points ordinaire garde son espace.
# Le mode mathématique n'est pas touché ($1:49$ y reste une relation
# espacée), ni les arguments de \label et \ref. Français seulement : en
# allemand le transform n'existe pas et le texte sort déjà correctement.
_SEGMENTS_INTACTS = re.compile(
    r"(?<!\\)\$\$.*?(?<!\\)\$\$|(?<!\\)\$.*?(?<!\\)\$|\\\[.*?\\\]"
    r"|\\(?:label|ref)\{[^{}]*\}", re.DOTALL)


def _proteger_rapports(text: str) -> str:
    morceaux, fin = [], 0
    for m in _SEGMENTS_INTACTS.finditer(text):
        morceaux.append(re.sub(r"(?<=\d):(?=\d)", r"\\hbox{:}", text[fin:m.start()]))
        morceaux.append(m.group())
        fin = m.end()
    morceaux.append(re.sub(r"(?<=\d):(?=\d)", r"\\hbox{:}", text[fin:]))
    return "".join(morceaux)


def escape_latex(text: str) -> str:
    for a, b in [("&", "\\&"), ("%", "\\%"), ("#", "\\#"), ("_", "\\_")]:
        text = text.replace(a, b)
    return text


# ---------------------------------------------------------------------------
# Assemblage
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Précompilation des dessins hors gabarit (v0.12)
# ---------------------------------------------------------------------------

# ident du dessin -> largeur cible. La largeur de la colonne de marge est de
# 52 mm (cf. \geometry dans FiftyOhmBook.cls).
PRECOMPILE_DRAWINGS = {
    # v0.23 — la largeur suit désormais la colonne de marge du format retenu
    # (52 mm en A4, 42 mm en 20 x 24). C'est le SEUL dessin du corpus coté en
    # absolu : les 907 autres sont exprimés en \linewidth et suivent d'eux-mêmes.
    "202": None,     # classe E : diagramme d'affaiblissement, axe de 21 x 29 cm
}

PRECOMPILE_WRAPPER = r"""\documentclass[border=2pt,varwidth=false]{standalone}
\usepackage{fontspec}
\usepackage{tikz}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepackage{siunitx}
\begin{document}
\resizebox{@WIDTH@}{!}{\input{@SOURCE@}}
\end{document}
"""


def precompile_drawing(img_dir: Path, ident: str, largeur: str) -> bool:
    """Compile img/{ident}include.tex isolément et lui substitue le PDF obtenu.

    Renvoie True si la substitution a eu lieu. En cas d'échec — lualatex absent,
    dessin refusant de compiler seul —, le dessin d'origine est laissé en place
    et un avertissement est émis : mieux vaut une figure mal placée qu'une
    chaîne cassée sans explication.
    """
    source = f"{ident}include.tex"
    cible = f"{ident}include-fig"
    wrapper = img_dir / f"{cible}.tex"
    wrapper.write_text(
        PRECOMPILE_WRAPPER.replace("@WIDTH@", largeur).replace("@SOURCE@", source),
        encoding="utf-8")
    try:
        r = subprocess.run(
            ["lualatex", "-interaction=nonstopmode", "-halt-on-error", f"{cible}.tex"],
            cwd=img_dir, capture_output=True, text=True, timeout=600)
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        print(f"!! précompilation du dessin {ident} impossible ({e}) : dessin laissé "
              f"tel quel, la mise en page peut en souffrir.", file=sys.stderr)
        return False
    if r.returncode != 0 or not (img_dir / f"{cible}.pdf").exists():
        print(f"!! précompilation du dessin {ident} en échec (rc={r.returncode}) : "
              f"dessin laissé tel quel. Voir {img_dir / (cible + '.log')}",
              file=sys.stderr)
        return False
    # Substitution : \DARCimage fait \input{img/{ident}include}, qui charge
    # désormais un simple \includegraphics à la largeur allouée.
    (img_dir / source).write_text(
        f"% Dessin précompilé par build_book.py (v0.12) : l'axe pgfplots d'origine\n"
        f"% fixait des dimensions hors gabarit, inplaçables en note de marge.\n"
        f"\\includegraphics[width=\\linewidth]{{{cible}.pdf}}\n",
        encoding="utf-8")
    print(f"   dessin {ident} précompilé à {largeur} -> {cible}.pdf")
    return True


def validate_output(out, toc, tr_titles, tr_dirs):
    """v0.4 — Garde-fou : détecte à la GÉNÉRATION les défauts qui, sinon, ne se
    voient qu'après une compilation complète (voire pas du tout).

    Trois contrôles, tous en avertissement (jamais bloquants) :
      1. Marqueurs DARCdown non rendus, restés en texte brut dans le .tex.
         Cause typique : un « : » dans une légende — le parseur amont impose
         [picture:ID:ident:légende] avec légende = [^:\\]]+ — ou un champ
         surnuméraire dans la source. Sans ce contrôle, le marqueur s'imprime
         tel quel dans le PDF.
      2. \\ref sans \\label correspondant -> « figure ?? » dans le PDF.
      3. Clés de titles.json["sections"] qui ne sont pas des idents valides.
         Piège : les chapitres sont indexés par TITRE allemand et les abstracts
         par TEXTE d'abstract, mais les sections par IDENT. Une clé « titre »
         est ignorée EN SILENCE et la section reste titrée en allemand.
    """
    n_warn = 0
    sec_files = sorted((out / "sections").glob("*.tex"))

    # 1. marqueurs non rendus (on ignore ce qui suit un % non échappé : commentaire)
    marker = re.compile(r"\[(picture|photo|question|include|ref):")
    uncommented = re.compile(r"(?<!\\)%.*$")
    for f in sec_files:
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            code = uncommented.sub("", line)
            m = marker.search(code)
            if m:
                n_warn += 1
                print(f"!! marqueur non rendu : {f.name}:{i} -> {code.strip()[:90]}",
                      file=sys.stderr)

    # 2. références orphelines
    labels, refs = set(), {}
    for f in sec_files:
        txt = f.read_text(encoding="utf-8")
        labels |= set(re.findall(r"\\label\{([^{}]*)\}", txt))
        for r in re.findall(r"\\ref\{([^{}]*)\}", txt):
            refs.setdefault(r, f.name)
    for r, fname in sorted(refs.items()):
        if r not in labels:
            n_warn += 1
            print(f"!! référence orpheline (\\ref sans \\label) : {r} ({fname})",
                  file=sys.stderr)

    # 3. clés de titles.json["sections"] : doivent être des idents du sommaire
    if tr_dirs:
        idents = {s["ident"] for c in toc["chapters"] for s in c["sections"]}
        for key in sorted(tr_titles.get("sections", {})):
            if key not in idents:
                n_warn += 1
                print(f"!! titles.json[\"sections\"] : clé « {key} » n'est pas un "
                      f"ident connu -> titre IGNORÉ (les sections s'indexent par "
                      f"ident, pas par titre allemand)", file=sys.stderr)

    # 4. v0.5 — décompte des encarts « En France » (repère de suivi) et contrôle
    #    qu'aucune question d'examen n'y a été placée (tcolorbox sécable imbriquée).
    n_fr = 0
    for f in sec_files:
        txt = f.read_text(encoding="utf-8")
        n_fr += txt.count("\\begin{DARCFranceBox}")
        for bloc in re.findall(r"\\begin\{DARCFranceBox\}.*?\\end\{DARCFranceBox\}",
                               txt, re.S):
            if "\\begin{DARCQuestionBox}" in bloc:
                n_warn += 1
                print(f"!! encart France contenant une question : {f.name} — "
                      f"tcolorbox sécable imbriquée, la compilation échouera",
                      file=sys.stderr)
    if n_fr:
        print(f"   {n_fr} encart(s) « En France » rendu(s).")

    if n_warn:
        print(f"!! {n_warn} avertissement(s) de validation.", file=sys.stderr)
    return n_warn


def link_dir(link: Path, target: Path):
    """Fait pointer `link` vers le répertoire `target`, sans le copier si possible.

    v0.8 — Windows refuse les liens symboliques aux comptes non administrateurs
    tant que le « mode développeur » n'est pas activé (OSError WinError 1314).
    On se rabat alors sur une *jonction de répertoire* (`mklink /J`), qui ne
    demande aucun privilège et convient parfaitement ici, puis, en tout dernier
    recours, sur une copie — coûteuse : contents/photos pèse près de 500 Mo et
    trois liens sont nécessaires.
    """
    if link.exists() or link.is_symlink():
        return
    link.parent.mkdir(parents=True, exist_ok=True)
    try:
        link.symlink_to(target, target_is_directory=True)
        return
    except OSError as err:
        if sys.platform != "win32":
            raise
        premiere = err

    jonction = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)],
                              capture_output=True, text=True)
    if jonction.returncode == 0 and link.exists():
        return

    print(f"!! lien symbolique refusé ({premiere}) et jonction impossible "
          f"({jonction.stderr.strip() or jonction.stdout.strip()}).\n"
          f"   Copie de {target}\n   vers {link} — patientez.", file=sys.stderr)
    shutil.copytree(target, link)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--edition", default="N",
                    choices=["N", "E", "A", "NE", "EA", "NEA", "SWL", "CIR1", "CIR2", "CA",
                             "HAREC"])
    ap.add_argument("--local", default=None,
                    help="Éditions CIR1 et CIR2 (v0.34, v0.35) : répertoire de l'ouvrage — "
                         "toc.json, sections/, questions/, dessins/. Défaut : cir/ "
                         "(CIR 1) ou bir/ (CIR 2) à côté de ce script.")
    ap.add_argument("--lang", default="de", choices=["de", "fr"], help="Langue de l'habillage du document")
    ap.add_argument("--format", default="a4", choices=sorted(FORMATS),
                    help="Format de page (défaut : a4)")
    ap.add_argument("--nb", action="store_true",
                    help="v0.38 — noir et blanc : toutes les couleurs composées passent en gris")
    ap.add_argument("--translations", action="append", default=[],
                    help="Répertoire de traductions : sections/{ident}.md + titles.json. "
                         "Répétable — indispensable pour les éditions combinées NE, EA et "
                         "NEA, dont les sections proviennent de plusieurs classes. En cas "
                         "de doublon, le premier répertoire cité l'emporte.")
    ap.add_argument("--questions-from", action="append", default=[],
                    help="Répertoire dont seul questions.json est repris (v0.33) : "
                         "ni sections, ni titres, ni dessins. Répétable. Le SWL en a "
                         "besoin pour les questions de la classe N. Les répertoires "
                         "--translations l'emportent en cas de doublon.")
    ap.add_argument("--input", "-i", required=True, help="Chemin du dépôt 50ohm-contents-dl")
    ap.add_argument("--catalogue", default=None, metavar="ÉDITION",
                    help="Édition du catalogue de questions (v0.41) : 3b ou 4. "
                         "Obligatoire si l'instantané en contient plusieurs.")
    ap.add_argument("--output", "-o", default="build-book")
    ap.add_argument("--version-label", default="0.1",
                    help="numéro de version affiché sur la page de titre (fr)")
    ap.add_argument("--front-matter", action="append", default=[],
                    metavar="TITRE=FICHIER",
                    help="Pièce liminaire DARCdown rendue en chapitre non numéroté. "
                         "Répétable : l'ordre des options fixe l'ordre des pages. "
                         "Sans « TITRE= », le titre est celui de --front-matter-title.")
    ap.add_argument("--front-matter-title", default="Remerciements",
                    help="Titre par défaut d'une pièce liminaire donnée sans « TITRE= »")
    ap.add_argument("--no-compile", action="store_true", help="Générer les .tex sans compiler")
    ap.add_argument("--limit-chapters", type=int, default=0, help="Ne traiter que n chapitres (debug)")
    args = ap.parse_args()
    global UI_LANG
    UI_LANG = args.lang

    contents = Path(args.input).resolve()
    out = Path(args.output).resolve()

    # v0.7 — Contrôle des chemins AVANT tout traitement.
    # Sans ce garde-fou, un --input erroné ne produit aucune erreur à l'étape 1
    # (le glob sur latex/ renvoie simplement une liste vide) et le script échoue
    # trente lignes plus loin sur un FileNotFoundError « settings.tex », message
    # qui ne désigne pas la cause. Piège classique : les archives ZIP de GitHub
    # se décompressent en un dossier imbriqué de même nom
    # (50ohm-contents-dl-main\50ohm-contents-dl-main\).
    # v0.34 — l'édition BIR lit son sommaire, ses sections et ses questions
    # dans un répertoire LOCAL ; le reste (LaTeX, dessins, photos) vient
    # toujours de l'amont.
    # v0.35 — le CIR suit exactement le même chemin (AUTONOMES).
    est_autonome = args.edition in AUTONOMES
    local = None
    if est_autonome:
        if args.lang != "fr":
            raise SystemExit(f"!! l'édition {args.edition} n'existe qu'en français : ajouter --lang fr")
        local = (Path(args.local) if args.local
                 else Path(__file__).resolve().parent / AUTONOMES[args.edition][0]).resolve()
        for quoi in ("toc.json", "sections", "questions"):
            if not (local / quoi).exists():
                raise SystemExit(f"!! édition {args.edition} : {quoi} absent de {local}")
        args.translations = [str(local)] + list(args.translations)
    # v0.37 — le livret de corrigés suit le sommaire de sa classe.
    est_corriges = args.edition in CORRIGES
    toc_path = ((local / "toc.json") if est_autonome
                else chemin_toc(contents, CORRIGES[args.edition][0] if est_corriges
                                else args.edition))
    attendus = [
        (contents / "latex" / "settings.tex", "fichiers LaTeX du dépôt de contenus"),
        (toc_path, f"sommaire de l'édition {args.edition}"),
        (contents / "contents" / "sections", "sections DARCdown"),
        (contents / "contents" / "questions", "catalogue de questions"),
    ]
    manquants = [(p, quoi) for p, quoi in attendus if not p.exists()]
    if manquants:
        print(f"!! --input ne désigne pas la racine de 50ohm-contents-dl :\n   {contents}",
              file=sys.stderr)
        for p, quoi in manquants:
            print(f"   absent : {p}  ({quoi})", file=sys.stderr)
        if contents.is_dir():
            enfants = sorted(c.name for c in contents.iterdir() if c.is_dir())[:8]
            print(f"   sous-dossiers présents : {', '.join(enfants) or 'aucun'}",
                  file=sys.stderr)
            for c in contents.iterdir():
                if (c / "latex" / "settings.tex").exists():
                    print(f"   -> le bon chemin est probablement : {c}", file=sys.stderr)
        else:
            print("   ce chemin n'existe pas ou n'est pas un répertoire.", file=sys.stderr)
        sys.exit(2)
    catalogue = choisir_catalogue(contents, args.catalogue)

    for _tr in args.translations:
        tr_root = Path(_tr).resolve()
        if not (tr_root / "sections").is_dir():
            print(f"!! --translations doit désigner le répertoire contenant sections/ "
                  f"et titles.json :\n   {tr_root}", file=sys.stderr)
            if (tr_root / "N" / "sections").is_dir() or (tr_root / "E" / "sections").is_dir() \
                    or (tr_root / "A" / "sections").is_dir():
                print("   -> il manque le sous-dossier de classe à la fin du chemin "
                      f"(…\\{args.edition}).", file=sys.stderr)
            sys.exit(2)
    (out / "sections").mkdir(parents=True, exist_ok=True)
    (out / "img").mkdir(exist_ok=True)

    # tr_dirs sert dès l'étape 2 (fork des dessins) ; calculé ici plutôt qu'à
    # l'étape 4 (Renderers) où il vivait jusqu'en v0.14.
    tr_dirs = [Path(x).resolve() for x in args.translations]

    # 1. Fichiers LaTeX du dépôt de contenus
    for f in (contents / "latex").glob("*"):
        shutil.copy(f, out / f.name)

    # v0.17 (A4) — Question séparée de ses réponses.
    #
    # CONSTAT, relevé dans le PDF a.1 de la classe N : page 12, la page s'achève
    # sur l'énoncé de NA103 ; les réponses A/B/C/D sont page 13. Au moins 19 cas
    # en classe N, non recensés au-delà de la p. 100.
    #
    # MÉCANISME. \__ptxcd_question_table_head:nnn compose l'énoncé en paragraphe,
    # puis les quatre réponses arrivent dans un « tabular » — une hbox insécable,
    # donc une « ligne » de plus dans le MÊME paragraphe. La DARCQuestionBox étant
    # « breakable », la jointure entre ces deux lignes est le seul endroit où la
    # boîte puisse se rompre. Le « \\* » que pose l'amont à cette jointure ne
    # suffit pas en pratique.
    #
    # PARADE. \samepage porte \interlinepenalty (et ses variantes) à 10000 pour
    # toute la question : la coupure devient impossible entre l'énoncé et le
    # tableau. Une question qui ne tient pas dans le bas de page est reportée
    # ENTIÈRE à la page suivante — c'est A3 (\raggedbottom) qui rend le blanc
    # ainsi laissé acceptable, en le rassemblant en bas de page au lieu de le
    # distribuer entre les paragraphes. Les deux corrections se soutiennent.
    sty_q = out / "DARC-ausbildungsmaterialien.sty"
    txt_q = sty_q.read_text(encoding="utf-8")
    #
    # v0.18 (B6) — Contrôle exact des questions coupées.
    # Deux \label par question : l'un dans l'énoncé, l'autre après le tableau
    # des réponses. Si leurs pages diffèrent, la question est coupée. Cette
    # mesure est EXACTE, là où la lecture du PDF est bruitée : le texte des
    # figures de marge s'y intercale en début de ligne et masque les lettres de
    # réponse (douze faux positifs constatés sur la classe N). Les pages
    # atterrissent dans le .aux, que verifier_questions.py relit ensuite ;
    # aucun code LaTeX de comparaison n'est nécessaire.
    # Les labels ne sont jamais référencés : pas d'avertissement, et rien de
    # visible dans le PDF.
    AVANT = "\t\t\\par\n\t\t\\__ptxcd_question_table_head:nnn"
    APRES = ("\t\t\\par\\samepage\n"
             "\t\t\\label{DARCq@debut@#1}%\n"
             "\t\t\\__ptxcd_question_table_head:nnn")
    n_q = txt_q.count(AVANT)
    # Principe fondamental du projet : échec fatal sur substitution à zéro
    # correspondance. Zéro signifie que l'amont a changé sous la règle.
    if n_q != 3:
        print(f"!! A4 : {n_q} occurrence(s) de la jointure énoncé/réponses au lieu "
              f"de 3 (\\Question, \\QuestionMD, \\QuestionTwoCol).\n"
              f"   L'amont a changé sous la règle — vérifier "
              f"DARC-ausbildungsmaterialien.sty avant de compiler.", file=sys.stderr)
        sys.exit(3)
    txt_q = txt_q.replace(AVANT, APRES)

    # v0.18 (B6) — second \label, après le tableau des réponses. Une occurrence
    # par macro de question (\Question, \QuestionMD, \QuestionTwoCol).
    FIN_AVANT = "\\end{questiontabular}"
    FIN_APRES = "\\end{questiontabular}\\label{DARCq@fin@#1}"
    n_fin = txt_q.count(FIN_AVANT)
    if n_fin != 3:
        print(f"!! B6 : {n_fin} occurrence(s) de \\end{{questiontabular}} au lieu de 3.\n"
              f"   L'amont a changé sous la règle — vérifier "
              f"DARC-ausbildungsmaterialien.sty avant de compiler.", file=sys.stderr)
        sys.exit(3)
    txt_q = txt_q.replace(FIN_AVANT, FIN_APRES)

    # v0.31 — Question à réponses en image trop haute pour la page.
    # On reprend le corps EXACT de \QuestionMD (énoncé + tableau des réponses,
    # tel que A4 et B6 l'ont laissé) et on le compose deux fois au plus : une
    # fois dans une boîte, pour le mesurer ; puis, s'il tient, une seconde fois
    # par le même texte — la boîte est jetée. Les labels de contrôle restent
    # hors de la boîte de mesure : ils ne sont écrits qu'une fois.
    # Le bloc est dans une zone \ExplSyntaxOn de l'amont : espaces ignorés,
    # d'où les ~ dans le message du journal.
    motif_md = re.compile(
        r"(\\NewDocumentCommand\{\\QuestionMD\}\{\+m\+m\+m\+m\+m\+m\+m\}\s*\{%\s*"
        r"\\par\\samepage\s*\\label\{DARCq@debut@#1\}%\s*)"
        r"(\\__ptxcd_question_table_head:nnn\{#1\}\{#2\}\{#3\}.*?\\end\{questiontabular\})"
        r"(\\label\{DARCq@fin@#1\}%\s*\\par\s*\})", re.S)
    trouves_md = motif_md.findall(txt_q)
    if len(trouves_md) != 1:
        print(f"!! v0.31 : {len(trouves_md)} définition(s) de \\QuestionMD reconnue(s) "
              f"au lieu d'une.\n   L'amont a changé sous la règle — vérifier "
              f"DARC-ausbildungsmaterialien.sty avant de compiler.", file=sys.stderr)
        sys.exit(3)

    # v0.32 — la mesure n'est plus faite pour TOUTES les questions, mais
    # seulement pour celles que la passe précédente a trouvées coupées (labels
    # debut/fin sur deux pages) ou déjà réduites (marque \DARCqReduite écrite
    # dans le .aux). Composer chaque question deux fois épuisait la table des
    # chaînes de LuaTeX à la 1re passe du NEA (voir la docstring).
    def _question_md(m):
        corps = m.group(2)
        return (m.group(1)
                + "\t\t\\DARCq@amesurer{#1}%\n"
                + "\t\t\\ifDARCq@mesurer\n"
                + "\t\t\\setbox\\DARCqBoite=\\vbox{" + corps + "\\par}%\n"
                + "\t\t\\ifdim\\dimexpr\\ht\\DARCqBoite+\\dp\\DARCqBoite\\relax>\\DARCqHauteurMax\n"
                + "\t\t\t\\typeout{Question~#1~trop~haute~pour~la~page~--~reduite~"
                  "a~la~hauteur~du~bloc~de~texte}%\n"
                + "\t\t\t\\immediate\\write\\@mainaux{\\string\\DARCqReduite{#1}}%\n"
                + "\t\t\t\\noindent\\resizebox*{!}{\\DARCqHauteurMax}{\\box\\DARCqBoite}"
                  "\\label{DARCq@fin@#1}%\n"
                + "\t\t\\else\n"
                + "\t\t\t" + corps + "\\label{DARCq@fin@#1}%\n"
                + "\t\t\\fi\n"
                + "\t\t\\else\n"
                + "\t\t\t" + corps + "\\label{DARCq@fin@#1}%\n"
                + "\t\t\\fi\n"
                + "\t\t\\par\n\t}")

    txt_q = motif_md.sub(_question_md, txt_q)
    # Registre et hauteur maximale, déclarés avant le hook qui définit les
    # questions. 24 pt : filets, marges intérieures et boxsep de la
    # DARCQuestionBox (≈ 15 pt), plus une réserve.
    ANCRE_Q = "\\AddToHook{begindocument}[DARC-ausbildungsmaterialien-question]{"
    if txt_q.count(ANCRE_Q) != 1:
        print(f"!! v0.31 : {txt_q.count(ANCRE_Q)} hook(s) de questions au lieu d'un.",
              file=sys.stderr)
        sys.exit(3)
    # v0.32 — \DARCq@amesurer{id} lève \ifDARCq@mesurer si la question a été
    # réduite (marque du .aux) ou coupée à la passe précédente. \ifcsname ne
    # crée AUCUNE chaîne quand le nom n'existe pas — c'est tout l'objet : à la
    # 1re passe, rien n'est mesuré et la question est composée par le code
    # d'origine. \DARCq@page prend le 2e groupe d'un \r@ : la page, avec ou
    # sans hyperref.
    txt_q = txt_q.replace(
        ANCRE_Q,
        "\\newsavebox\\DARCqBoite\n"
        "\\newcommand\\DARCqHauteurMax{\\dimexpr\\textheight-24pt\\relax}\n"
        "\\newif\\ifDARCq@mesurer\n"
        "\\newcommand\\DARCqReduite[1]{\\expandafter\\gdef\\csname DARCq@reduite@#1\\endcsname{}}\n"
        "\\def\\DARCq@page#1#2#3\\@nil{#2}\n"
        "\\newcommand\\DARCq@amesurer[1]{%\n"
        "\t\\DARCq@mesurerfalse\n"
        "\t\\ifcsname DARCq@reduite@#1\\endcsname\n"
        "\t\t\\DARCq@mesurertrue\n"
        "\t\\else\\ifcsname r@DARCq@debut@#1\\endcsname\\ifcsname r@DARCq@fin@#1\\endcsname\n"
        "\t\t\\edef\\DARCq@pa{\\expandafter\\expandafter\\expandafter\\DARCq@page"
        "\\csname r@DARCq@debut@#1\\endcsname\\@nil}%\n"
        "\t\t\\edef\\DARCq@pb{\\expandafter\\expandafter\\expandafter\\DARCq@page"
        "\\csname r@DARCq@fin@#1\\endcsname\\@nil}%\n"
        "\t\t\\ifx\\DARCq@pa\\DARCq@pb\\else\\DARCq@mesurertrue\\fi\n"
        "\t\\fi\\fi\\fi\n"
        "}\n" + ANCRE_Q)

    sty_q.write_text(txt_q, encoding="utf-8")

    # v0.4 — (a) Clamp de largeur des figures.
    # L'autoscale DARC ne pilote que les unités tikz (\tikzset{x=..cm,y=..cm}) et
    # n'a AUCUN effet sur width/height d'un « axis » pgfplots : de telles figures
    # gardent leurs dimensions propres. Placées en marge (52 mm), les plus larges
    # débordent, et une figure franchement hors gabarit (img/202include.tex :
    # 21x29 cm) devient INPLAÇABLE -> marginfix perd la note ET toutes les
    # suivantes. On ceinture donc \DARCimage : si la boîte produite dépasse la
    # largeur demandée, on la réduit ; sinon on ne touche à rien (aucun changement
    # visuel pour les figures conformes, aucun agrandissement).
    settings = out / "settings.tex"
    settings.write_text(
        settings.read_text(encoding="utf-8") + CLAMP_DARCIMAGE, encoding="utf-8")

    # v0.4 — (b) \extrafloats : les livres dépassent le quota de floats par défaut.
    pre = out / "settings-pre.tex"
    pre.write_text(pre.read_text(encoding="utf-8") + "\n\\extrafloats{400}\n",
                   encoding="utf-8")

    if args.lang == "fr":
        # Titres des encadrés tcolorbox : substitution directe dans la copie
        # du .sty (les \patchcmd échouaient silencieusement).
        sty = out / "DARC-ausbildungsmaterialien.sty"
        txt = sty.read_text(encoding="utf-8")
        for de, fr in [
            ("\\space Gefahr]", "\\space Danger]"),
            ("\\space Achtung]", "\\space Attention]"),
            ("\\space Tipp]", "\\space Astuce]"),
            ("\\space Neue Einheit]", "\\space Nouvelle unité]"),
            ("\\space Vertiefung}", "\\space Approfondissement}"),
        ]:
            txt = txt.replace(de, fr)
        # \WebMargin compose dans le corps du texte via \parbox (insécable) :
        # un grand tableau y débordait sous le bas de page. On le rend sécable.
        txt = txt.replace(
            "\t\\noindent\\parbox{\\linewidth}{#1}\n",
            "\t\\noindent #1\\par\n",
        )
        sty.write_text(txt, encoding="utf-8")
    # v0.22 — la francisation typographique n'est injectée qu'en --lang fr.
    # v0.23 — les quatre marqueurs doivent apparaître EXACTEMENT une fois.
    #
    # Contrôler l'absence après coup ne suffit pas : un marqueur écrit deux
    # fois est substitué deux fois, et le contrôle passe au vert. C'est
    # exactement ce qui est arrivé en écrivant cette version — le mot
    # « @GEOMETRIE@ » cité dans un COMMENTAIRE voisin a fait injecter un second
    # \geometry au milieu de ce commentaire, dont la deuxième ligne, elle,
    # n'était pas commentée. Attrapé par la comparaison des .cls, pas par le
    # garde-fou d'alors.
    for marqueur in ("@GEOMETRIE@", "@FOLIO@",
                     "@BABEL_FRANCAIS@", "@CONVENTIONS_FRANCAISES@",
                     "@NB@", "@UNE_COLONNE@"):
        n = BOOK_CLASS.count(marqueur)
        if n != 1:
            raise SystemExit(
                "ECHEC FATAL : le marqueur %s apparait %d fois dans BOOK_CLASS, "
                "une seule attendue. Ne jamais citer un marqueur dans un "
                "commentaire de la classe." % (marqueur, n))
    geom, folio = geometrie_de(args.format)
    classe = BOOK_CLASS.replace("@GEOMETRIE@", geom).replace("@FOLIO@", folio)
    # v0.38 — retirés AVEC leur saut de ligne quand ils ne servent pas : la
    # classe des éditions existantes reste identique à l'octet.
    classe = classe.replace("@NB@", NB) if args.nb else classe.replace("@NB@\n", "")
    classe = (classe.replace("@UNE_COLONNE@", UNE_COLONNE)
              if FORMATS[args.format].get("une_colonne")
              else classe.replace("@UNE_COLONNE@\n", ""))
    if any(m in classe for m in ("@GEOMETRIE@", "@FOLIO@", "@NB@", "@UNE_COLONNE@")):
        raise SystemExit("ECHEC FATAL : marqueur de format non substitue "
                         "dans FiftyOhmBook.cls")
    if args.lang == "fr":
        classe = classe.replace("@BABEL_FRANCAIS@", BABEL_FRANCAIS)
        classe = classe.replace("@CONVENTIONS_FRANCAISES@", CONVENTIONS_FRANCAISES)
    else:
        classe = classe.replace("@BABEL_FRANCAIS@\n", "")
        classe = classe.replace("@CONVENTIONS_FRANCAISES@\n", "")
    if "@BABEL_FRANCAIS@" in classe or "@CONVENTIONS_FRANCAISES@" in classe:
        raise SystemExit("ECHEC FATAL : marqueur de francisation non substitue "
                         "dans FiftyOhmBook.cls")
    (out / "FiftyOhmBook.cls").write_text(classe, encoding="utf-8")
    (out / "latexmkrc").write_text(LATEXMKRC, encoding="utf-8")

    # 2. Dessins TikZ -> img/{id}include.tex (convention \DARCimage)
    #
    # v0.15 — fork optionnel : traductions/<CLASSE>/dessins/<id>.tex prime sur
    # l'amont s'il existe, même priorité que pour sections/ (premier
    # répertoire --translations cité qui contient le fichier l'emporte).
    n_dessins_forkes = 0
    # v0.34 — le BIR réemploie les dessins déjà francisés des livres de
    # classe : ses sections appellent les dessins amont par leur numéro.
    dessins_dirs = list(tr_dirs)
    if est_autonome:
        dessins_dirs += sorted(
            d for d in (Path(__file__).resolve().parent / "traductions").glob("*")
            if (d / "dessins").is_dir())
    for f in (contents / "contents/drawings").glob("*.tex"):
        src = f
        for d in dessins_dirs:
            candidat = d / "dessins" / f.name
            if candidat.exists():
                src = candidat
                n_dessins_forkes += 1
                break
        shutil.copy(src, out / "img" / f"{f.stem}include.tex")
    # v0.35 — un ouvrage autonome (BIR, CIR) peut porter des dessins
    # PROPRES, sous un numéro absent de l'amont (9601…) : ils sont copiés à
    # leur tour. Un numéro qui existe dans l'amont reste un fork, traité
    # ci-dessus ; le décompte des dessins propres est affiché à part.
    n_dessins_propres = 0
    if est_autonome:
        for f in sorted((local / "dessins").glob("*.tex")):
            if not (contents / "contents/drawings" / f.name).exists():
                shutil.copy(f, out / "img" / f"{f.stem}include.tex")
                n_dessins_propres += 1
        if n_dessins_propres:
            print(f"   {n_dessins_propres} dessin(s) propre(s) à l'ouvrage, "
                  f"absent(s) de l'amont")

    # v0.12 — Précompilation des dessins hors gabarit.
    #
    # Certains dessins fixent leurs dimensions DANS l'axe pgfplots
    # (« width=21cm, height=29cm » pour le 202, diagramme d'affaiblissement des
    # câbles de la classe E). L'autoscale DARC ne pilote que les unités tikz et
    # n'a aucune prise sur ces clés ; le clamp de \DARCimage, lui, ne compare que
    # la LARGEUR et laisse passer une hauteur de 29 cm. Placée en note de marge,
    # une telle figure est INPLAÇABLE : « Float too large for page », puis
    # marginfix perd cette note ET toutes les suivantes — dont les encadrés
    # « danger de mort » — et la compilation échoue sur « lost some margin notes ».
    #
    # Remède : compiler le dessin isolément, à la largeur de la colonne de marge,
    # et substituer un \includegraphics du PDF obtenu. Les proportions sont
    # conservées, la hauteur devient compatible, et le reste de la chaîne
    # n'y voit que du feu.
    for ident, largeur in PRECOMPILE_DRAWINGS.items():
        if largeur is None:          # v0.23 — largeur pilotée par le format
            largeur = FORMATS[args.format].get("precompile",
                                               FORMATS[args.format]["marge"])
        src = out / "img" / f"{ident}include.tex"
        if not src.exists():
            continue
        precompile_drawing(out / "img", ident, largeur)

    # 3. Photos (répertoires foto/ et img/foto/ attendus par les macros)
    for link in [out / "foto", out / "img" / "foto", out / "photo"]:
        link_dir(link, contents / "contents/photos")

    # 4. Renderers
    q_translations = {}
    # Fusion en ordre INVERSE : le premier répertoire cité écrase les suivants,
    # ce qui rend la priorité conforme à celle de la recherche des sections.
    # v0.33 — les répertoires --questions-from passent APRÈS ceux de
    # --translations dans l'ordre de priorité, donc avant eux dans la fusion.
    q_dirs = [Path(d) for d in args.questions_from]
    for d in q_dirs:
        if not (d / "questions.json").exists():
            raise SystemExit(f"!! --questions-from : pas de questions.json dans {d}")
    for d in list(reversed(q_dirs)) + list(reversed(tr_dirs)):
        if (d / "questions.json").exists():
            q_translations.update(json.loads((d / "questions.json").read_text(encoding="utf-8")))
    qb = QuestionBuilder(
        contents, lambda: BookLaTeXRenderer(), translations=q_translations,
        catalogues_locaux=sorted((local / "questions").glob("*.json")) if est_autonome else (),
        edition_catalogue=catalogue)
    question_renderer = qb.build

    toc = json.loads(toc_path.read_text(encoding="utf-8"))

    # Traductions : fichiers parallèles optionnels
    tr_titles = {"chapters": {}, "sections": {}, "abstracts": {}}
    for d in reversed(tr_dirs):
        if (d / "titles.json").exists():
            for cle, valeurs in json.loads((d / "titles.json").read_text(encoding="utf-8")).items():
                tr_titles.setdefault(cle, {}).update(valeurs)
    if est_autonome:
        # v0.34 — le sommaire du BIR est déjà en français : titres et
        # chapeaux s'y lisent directement. On les déclare « traduits » par
        # eux-mêmes, ce qui laisse le garde-fou v0.33 en service.
        for c in toc["chapters"]:
            tr_titles["chapters"][c["title"]] = c["title"]
            if c.get("abstract"):
                tr_titles["abstracts"][c["abstract"]] = c["abstract"]
            for s in c["sections"]:
                tr_titles["sections"][s["ident"]] = s["title"]
        # Pas d'encart « En France » : tout l'ouvrage s'adresse à des Français.
        fautives = sorted(p.name for p in (local / "sections").glob("*.md")
                          if "<france>" in p.read_text(encoding="utf-8"))
        if fautives:
            raise SystemExit(f"!! édition {args.edition} : encart <france> interdit — "
                             + ", ".join(fautives))
    n_translated = 0

    if args.lang == "fr":
        title = FR_TITLES[args.edition]
        header = MASTER_HEADER_FR.replace("@TITLE@", title)
        # v0.37 — le livret de corrigés prend la page de titre des ouvrages
        # autonomes (nom sur deux lignes, sous-titre propre), mais reste une
        # traduction : le pied de page n'est pas réécrit.
        titre_propre = AUTONOMES.get(args.edition) or CORRIGES.get(args.edition)
        if titre_propre:
            sous_titre = ((titre_propre[3] if len(titre_propre) > 3
                           else "Manuel de l'élève") if est_autonome
                          else "Lösungshinweise du DARC, traduits")
            remplacements = [
                # Le nom du brevet est le titre (décision de Pierre sur
                # épreuve, 30/09/2026) : deux lignes, dans un corps réduit
                # de 56 à 32 pt en A4 pour que « Brevet d'Initiation » tienne
                # dans les 0,55 \paperwidth du bloc.
                ("{\\fontsize{0.0937226\\paperwidth}{0.0970699\\paperwidth}"
                 "\\selectfont\\bfseries 50\\,Ohm}",
                 "{\\fontsize{0.054\\paperwidth}{0.062\\paperwidth}"
                 # \\spaceskip : l'alignement du nœud fige l'espace entre mots sur le
                 # corps courant (10 pt) ; à 31 pt les mots se touchaient.
                 "\\selectfont\\bfseries\\spaceskip=\\fontdimen2\\font\\relax "
                 + titre_propre[1] + "\\\\"
                 + titre_propre[2] + "\\par}"),
                # Sous-titre « Manuel de l'élève ». Le titre se termine par
                # \\par, pour que sa dernière ligne garde son interligne :
                # le saut qui suit devient un \\vspace (un \\\\ après \\par
                # serait une erreur LaTeX, « There's no line here to end »).
                ("\\\\[0.0167362\\paperwidth]\n\t\t {\\Large\\color{TitleBand}"
                 "\\bfseries Préparation à l'examen radioamateur}",
                 "\\vspace{0.0167362\\paperwidth}\n\t\t {\\Large\\color{TitleBand}"
                 "\\bfseries " + sous_titre + "}"),
            ]
            if est_autonome:
                remplacements += [
                    ("Réalisé à partir des contenus de 50ohm.de (en allemand)",
                     "D'après les contenus de 50ohm.de"),
                    ("Traduit avec l'aide d'une IA par Pierre F4JWI",
                     "Adapté avec l'aide d'une IA par Pierre F4JWI"),
                ]
            for ancien, neuf in remplacements:
                if header.count(ancien) != 1:
                    raise SystemExit(f"!! v0.34 : page de titre, {header.count(ancien)} "
                                     f"occurrence(s) de « {ancien} » au lieu d'une.")
                header = header.replace(ancien, neuf)
        lettres = FR_CLASS_LETTER[args.edition]
        # v0.20 — Filigrane de la page de titre : EMPILÉ dès deux lettres.
        #
        # Le bandeau de droite fait 0,34 de la largeur du papier, soit 71 mm en
        # A4. Une lettre seule y tient à 220 pt. Réduire le corps à mesure —
        # ce que faisait la v0.9 — ne suffisait pas : mesuré sur épreuve,
        # « NEA » à 105 pt débordait ENCORE, le N mordant sur la zone blanche
        # à gauche et le A se faisant couper au bord droit de la page.
        #
        # Les lettres sont donc empilées, une par ligne, centrées sur l'axe du
        # bandeau (-0,17 de la largeur depuis le bord droit) et calées en haut.
        # Chaque lettre reste lisible à l'endroit et garde un corps de 150 pt,
        # au lieu des 105 pt illisibles de l'ancienne mise à plat.
        #
        # Décision de Pierre du 15/08/2026, sur épreuve : trois dispositions
        # ont été composées et comparées (à plat, pivotée à 90°, empilée).
        # v0.29 — le filigrane suit le papier. Son corps est une fraction de
        # \paperwidth (il doit tenir dans un bandeau qui vaut 0,34 de cette
        # largeur) et sa cote verticale une fraction de \paperheight. En A4 les
        # coefficients redonnent exactement 220 pt / 3,5 cm et 150 pt / 1,5 cm.
        #
        # Sans cela, le filigrane gardait sa taille absolue dans une page 19 %
        # plus courte : mesuré sur le PDF N en 20 x 24, il passait de 29 % à
        # 35 % de la hauteur et le jeu à gauche dans le bandeau tombait de
        # 11,6 à 8,5 mm. Il ne débordait pas — vérifié pixel par pixel — mais
        # la maquette 2/3-1/3 s'en trouvait déséquilibrée.
        if not lettres:
            watermark = ""          # v0.34 — BIR : pas de filigrane
        elif len(lettres) == 1:
            watermark = (
                r"\node[anchor=east, text=white!22, "
                r"font=\fontsize{0.3681960\paperwidth}{0.3681960\paperwidth}"
                r"\selectfont\bfseries]" "\n"
                r"		at ($(current page.east)+(-0.02\paperwidth,0.1178451\paperheight)$) "
                f"{{{lettres}}};")
        else:
            # v0.30 — une PILE de lettres est contrainte par la hauteur autant
            # que par la largeur : son corps est le minimum des deux cotes.
            # 0.17753 et 0.16568 donnent 150,02 et 140,007 pt en A4, un rien
            # au-dessus de 150 et 140 : la branche largeur l'y emporte
            # toujours, et l'A4 reste identique à l'octet (vérifié au pixel).
            # Sur un papier proportionnellement moins haut (20 x 24), la
            # hauteur prend la main et la pile ne descend plus sur le titre.
            empilees = r"\\".join(lettres)
            watermark = (
                r"\newlength{\DARCfiligraneCorps}"
                r"\newlength{\DARCfiligraneInterligne}" "\n"
                r"	\setlength{\DARCfiligraneCorps}{0.2510427\paperwidth}"
                r"\ifdim 0.17753\paperheight<\DARCfiligraneCorps"
                r"\setlength{\DARCfiligraneCorps}{0.17753\paperheight}\fi" "\n"
                r"	\setlength{\DARCfiligraneInterligne}{0.2343065\paperwidth}"
                r"\ifdim 0.16568\paperheight<\DARCfiligraneInterligne"
                r"\setlength{\DARCfiligraneInterligne}{0.16568\paperheight}\fi" "\n"
                r"	\node[anchor=north, align=center, text=white!22, "
                r"font=\fontsize{\the\DARCfiligraneCorps}"
                r"{\the\DARCfiligraneInterligne}"
                r"\selectfont\bfseries]" "\n"
                r"		at ($(current page.north east)+(-0.17\paperwidth,-0.0505051\paperheight)$) "
                f"{{{empilees}}};")
        if args.edition == "HAREC":
            # v0.40 — page de titre propre au HAREC (maquette B, choisie par
            # Pierre sur épreuve le 07/11/2026). L'aplat d'un tiers de page,
            # pensé pour la couleur et l'A4, sortait en noir plein en A5 nb ;
            # le pied débordait dessus et « HAREC » se coupait. Ici : bandeau
            # ÉTROIT (0,15 de la largeur), gris moyen, « HAREC » vertical en
            # blanc ; titre et pied tenus dans la zone claire.
            debut = header.index("\\begin{tikzpicture}[remember picture,overlay]")
            fin = header.index("\\end{tikzpicture}", debut)
            if header.count("\\begin{tikzpicture}[remember picture,overlay]") != 1:
                raise SystemExit("!! v0.40 : page de titre HAREC, tikzpicture non unique.")
            header = header[:debut] + TITRE_HAREC.replace(
                "@TITRE1@", titre_propre[1]).replace(
                "@TITRE2@", titre_propre[2]).replace(
                "@SOUSTITRE@", titre_propre[3]) + header[fin:]
            watermark = ""
        header = header.replace("@WATERMARK@", watermark)
        header = header.replace("@VERSION@", args.version_label)
        master = [header]
    else:
        master = [MASTER_HEADER_DE.replace("@TITLE@", escape_latex(
            ("Lösungshinweise --- " if est_corriges else "") + toc["title"]))]
    if est_corriges:
        # v0.37 — l'index des numéros, en fin de livret, est sur quatre colonnes.
        if master[0].count("\\begin{document}") != 1:
            raise SystemExit("!! v0.37 : \\begin{document} introuvable dans l'en-tête.")
        master[0] = master[0].replace("\\begin{document}",
                                      "\\usepackage{multicol}\n\\begin{document}")

    # v0.9 — Pièces liminaires optionnelles : avant-propos, remerciements,
    # avertissement. Rendues par la même chaîne DARCdown que les sections — gras,
    # italique, listes, tableaux et encadrés y fonctionnent à l'identique. Chacune
    # devient un chapitre NON numéroté, inscrit au sommaire, ouvert sur page
    # impaire. L'option est répétable et son ordre d'apparition fixe l'ordre des
    # pages. Ne pas y placer de [question:…], [picture:…] ni [photo:…] : ces
    # marqueurs n'ont pas de sens hors du corps de l'ouvrage.
    for spec in args.front_matter:
        titre, sep, chemin = spec.partition("=")
        if not sep:
            titre, chemin = args.front_matter_title, spec
        fm = Path(chemin).resolve()
        if not fm.is_file():
            print(f"!! --front-matter : fichier introuvable : {fm}", file=sys.stderr)
            sys.exit(1)
        with BookLaTeXRenderer(question_renderer=question_renderer) as renderer:
            fm_latex = renderer.render(
                Document(fm.read_text(encoding="utf-8").splitlines(keepends=True)))
        # Les intertitres d'une pièce liminaire sortent en \subsection. Sous un
        # \chapter* le compteur de chapitre vaut 0 : ils se numéroteraient
        # « 0.0.1 ». On bascule sur les variantes étoilées, qui suppriment à la
        # fois la numérotation et l'entrée au sommaire. Abaisser secnumdepth ne
        # suffirait pas : avec KOMA, un titre non numéroté reste inscrit au
        # sommaire, et la pièce liminaire y ferait doublon avec elle-même.
        fm_latex = re.sub(r"\\(sub)*section\{",
                          lambda m: m.group(0)[:-1] + "*{", fm_latex)
        master.append(f"\\chapter*{{{escape_latex(titre)}}}\n")
        master.append(f"\\addcontentsline{{toc}}{{chapter}}{{{escape_latex(titre)}}}\n")
        master.append(fix_latex(fm_latex))
        master.append("\\cleardoublepage\n")

    chapters = toc["chapters"]
    if args.limit_chapters:
        chapters = chapters[: args.limit_chapters]

    n_sections = 0
    if est_corriges:
        pieces, n_corriges, m_corriges, n_sections, index_corriges = composer_corriges(
            chapters, contents, tr_dirs, tr_titles, args.lang, out, question_renderer)
        master += pieces
        master.append(index_corriges)
        for marque, valeur in (("@NCORRIGES@", n_corriges), ("@MCORRIGES@", m_corriges)):
            if args.lang == "fr" and master[0].count(marque) != 1:
                raise SystemExit(f"!! v0.37 : page de titre, {master[0].count(marque)} "
                                 f"occurrence(s) de {marque} au lieu d'une.")
            master[0] = master[0].replace(marque, str(valeur))
        chapters_corps = []         # le corps du livret est déjà composé
    else:
        chapters_corps = chapters
    for chapter in chapters_corps:
        if est_autonome:
            # v0.34 — un chapitre pas encore rédigé est sauté ; les autres
            # gardent le numéro de leur séance.
            if not chapter["sections"]:
                continue
            master.append(f"\n\\setcounter{{chapter}}{{{toc['chapters'].index(chapter)}}}")
        ch_title = tr_titles["chapters"].get(chapter["title"], chapter["title"])
        master.append(f"\n\\chapter{{{escape_latex(ch_title)}}}\n")
        abstract = chapter.get("abstract")
        if abstract:
            abstract = tr_titles["abstracts"].get(abstract, abstract)
            master.append(f"\\textit{{{escape_latex(abstract)}}}\n")
        for section in chapter["sections"]:
            ident = section["ident"]
            md_file = contents / "contents/sections" / f"{ident}.md"
            for d in tr_dirs:
                if (d / "sections" / f"{ident}.md").exists():
                    md_file = d / "sections" / f"{ident}.md"
                    n_translated += 1
                    break
            if not md_file.exists():
                print(f"!! section manquante : {ident}", file=sys.stderr)
                continue
            with BookLaTeXRenderer(question_renderer=question_renderer) as renderer:
                latex = renderer.render(Document(md_file.read_text(encoding="utf-8").splitlines(keepends=True)))
            latex = fix_latex(latex)
            if est_autonome:
                latex = separer_paragraphes_bir(latex)
            (out / "sections" / f"{ident}.tex").write_text(latex, encoding="utf-8")
            sec_title = tr_titles["sections"].get(ident, section["title"])
            master.append(f"\\section{{{escape_latex(sec_title)}}}\n")
            master.append(f"\\input{{sections/{ident}.tex}}\n")
            n_sections += 1

    if est_corriges:
        # v0.37 — pas d'index alphabétique : les corrigés n'en portent aucune
        # entrée, et l'index des numéros le remplace.
        if MASTER_FOOTER.count("\\printindex\n") != 1:
            raise SystemExit("!! v0.37 : \\printindex introuvable dans MASTER_FOOTER.")
        master.append(MASTER_FOOTER.replace("\\printindex\n", ""))
    else:
        master.append(MASTER_FOOTER)
    master_file = out / f"book-{args.edition}.tex"
    master_file.write_text("".join(master), encoding="utf-8")

    n_warn = validate_output(out, toc, tr_titles, tr_dirs)

    print(f"OK : {n_sections} sections rendues dans {out}"
          + (f" ({n_translated} traduites)" if tr_dirs and not est_corriges else "")
          + (f", {qb.n_translated_q} questions traduites" if q_translations else "")
          + (f", {n_dessins_forkes} dessin(s) francisé(s)" if n_dessins_forkes else ""))
    if est_corriges:
        print(f"   {n_corriges} corrigé(s) composé(s) sur {m_corriges} "
              f"pour les questions du livre {CORRIGES[args.edition][0]}")
    # Une section sans fichier français sort EN ALLEMAND sans erreur ni message.
    # Sur une édition combinée, c'est le défaut le plus facile à ne pas voir :
    # le livre compile, il est simplement bilingue par endroits.
    # v0.37 — sans objet pour un livret de corrigés : ses « sections » sont
    # des corrigés, comptés à part.
    if tr_dirs and n_translated < n_sections and not est_corriges:
        manque = n_sections - n_translated
        print(f"!! {manque} section(s) sans traduction française : elles sortiront "
              f"EN ALLEMAND. Vérifier que tous les répertoires de classe sont "
              f"passés à --translations, et que l'arborescence amont n'a pas "
              f"dérivé (sections renommées ou ajoutées).", file=sys.stderr)
    if qb.missing:
        print(f"Questions introuvables ({len(qb.missing)}) : {sorted(qb.missing)[:10]}...")
        if est_autonome:
            # v0.34 — dans un ouvrage dont nous écrivons sections ET
            # questions, un appel sans question est une faute de frappe.
            raise SystemExit(f"!! édition {args.edition} : question(s) appelée(s) mais absente(s) "
                             "des catalogues de questions/.")
    if qb.sans_metadata:
        # Informatif, pas une alerte : sans image, une question se compose
        # parfaitement sans métadonnées (v0.24).
        print(f"   {len(qb.sans_metadata)} question(s) sans metadonnees amont "
              f"(sans image, donc sans effet) : "
              f"{', '.join(sorted(qb.sans_metadata)[:6])}"
              f"{'...' if len(qb.sans_metadata) > 6 else ''}")

    # v0.33 — une question sans énoncé français sort EN ALLEMAND, réponses
    # comprises, sans erreur. Fatal : le même constat, en simple message,
    # est resté cinq semaines à l'écran sans être lu (SWL, 60 questions).
    q_allemandes = sorted(qb.non_traduites - qb.missing)
    if args.lang == "fr" and q_allemandes:
        print(f"!! {len(q_allemandes)} question(s) sans énoncé français : elles "
              f"sortiraient EN ALLEMAND. Vérifier que tous les répertoires de "
              f"classe sont passés à --translations (pour le SWL : --questions-from "
              f"traductions/N).", file=sys.stderr)
        print(f"   {' '.join(q_allemandes[:40])}"
              f"{' ...' if len(q_allemandes) > 40 else ''}", file=sys.stderr)
        raise SystemExit(1)

    # v0.33 — même garde-fou pour les titres et les chapeaux de chapitre.
    # Un chapeau s'indexe par son TEXTE allemand : une virgule corrigée en
    # amont, ou un sommaire combiné qui le formule autrement, et il ressort
    # en allemand sans message. Trouvé le 30/09/2026 : 10 chapeaux du SWL,
    # 3 du NEA, tous imprimés dans la release a.3.
    if args.lang == "fr":
        t_allemands = (
            [f"titre de chapitre « {c['title']} »" for c in chapters
             if c["title"] not in tr_titles["chapters"]]
            + [f"chapeau du chapitre « {c['title']} »" for c in chapters
               if c.get("abstract") and c["abstract"] not in tr_titles["abstracts"]]
            + [f"titre de section « {s['ident']} »" for c in chapters
               for s in c["sections"] if s["ident"] not in tr_titles["sections"]])
        if t_allemands:
            print(f"!! {len(t_allemands)} titre(s) ou chapeau(x) sans traduction "
                  f"dans titles.json : ils sortiraient EN ALLEMAND.", file=sys.stderr)
            for ligne in t_allemands[:40]:
                print(f"   {ligne}", file=sys.stderr)
            raise SystemExit(1)

    if qb.corrige:
        # v0.34 — corrigé des questions locales, après mélange des réponses.
        (out / f"corrige-{args.edition}.txt").write_text(
            "".join(f"{n}\t{qb.corrige[n]}\n" for n in sorted(qb.corrige)),
            encoding="utf-8")
        print(f"   corrigé de {len(qb.corrige)} question(s) : corrige-{args.edition}.txt")

    if args.no_compile:
        return

    # 5. Compilation
    print("Compilation LuaLaTeX (latexmk)...")
    r = subprocess.run(
        ["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error", master_file.name],
        cwd=out,
    )
    if r.returncode == 0:
        print(f"PDF généré : {out / master_file.with_suffix('.pdf').name}")
    else:
        print("Échec de compilation — voir le .log", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
