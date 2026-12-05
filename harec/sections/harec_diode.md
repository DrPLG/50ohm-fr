% Sources : N/halbleiter, E/diode_1, A/halbleiter_2, A/diode_2 (traductions
% françaises du corpus 50ohm.de, CC BY 4.0), condensées. Limites d'emploi :
% ajoutées, connaissance courante.

Un semi-conducteur pur, silicium ou germanium, conduit mal. On le **dope** : quelques atomes d'arsenic ou de phosphore apportent des électrons libres (dopage **n**), quelques atomes de bore ou de gallium créent des « trous », des places d'électron manquantes qui se comportent comme des charges positives (dopage **p**). À la frontière d'une zone p et d'une zone n, la **jonction PN**, se forme une zone vide de porteurs, qui bloque le courant.

La **diode** [index:Diode] est une jonction PN. Ses bornes sont l'**anode** (côté p) et la **cathode** (côté n), marquée d'un anneau sur le boîtier.

* En **sens direct** (anode plus positive que la cathode), la zone vide disparaît et la diode conduit, dès que la tension dépasse son **seuil** : environ $\qty{0,6}{\volt}$ à $\qty{0,7}{\volt}$ pour le silicium, $\qty{0,2}{\volt}$ à $\qty{0,3}{\volt}$ pour le germanium, à peu près la moitié du silicium pour la diode **Schottky** (jonction métal-semi-conducteur).
* En **sens inverse**, la zone vide s'élargit et seul un minuscule courant de fuite passe, jusqu'à la tension de **claquage**.

<margin>
[picture:861:harec_caracteristique_diode:Caractéristique courant-tension d'une diode]
</margin>

Le seuil baisse quand la température monte. Le symbole de la diode est une flèche qui pointe dans le sens conventionnel du courant, de l'anode vers la cathode.

---

**Usages.** La diode **redresse** le courant alternatif (chapitre *Circuits*), **détecte** un signal AM, **protège** un appareil contre une inversion de polarité. Deux diodes tête-bêche en parallèle forment un **écrêteur** : elles laissent passer les petits signaux et limitent les grands à $\qty{\pm 0,6}{\volt}$ (silicium), protégeant l'entrée d'un récepteur.

**Limites d'emploi.** On choisit une diode selon le **courant direct** maximal qu'elle supporte, la **tension inverse** maximale qu'elle tient sans claquer, et la **puissance** qu'elle peut dissiper. En HF, on regarde aussi sa capacité et sa rapidité de commutation.
