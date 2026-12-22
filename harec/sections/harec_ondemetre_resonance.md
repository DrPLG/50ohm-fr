% Ondemètre à absorption et dip-mètre (rubriques 7.1 et 7.2) : absents du
% corpus 50ohm.de, écrits à neuf, à faire relire (Sylvain F6DBI).
% Analyseur d'antenne : E/vna_1, A/vna_2 (traductions françaises, CC BY 4.0),
% condensées.

**L'ondemètre à absorption.** [index:Ondemètre à absorption] C'est un simple **circuit accordé** : une bobine et un condensateur variable dont le cadran est gradué en fréquences. On approche sa bobine du circuit à étudier et l'on tourne le condensateur. À la **résonance**, il **absorbe** un peu d'énergie ; une diode et un galvanomètre le signalent par un maximum. On lit alors la fréquence sur le cadran. Il n'a besoin d'**aucune alimentation** : il ne détecte donc que des circuits **en fonctionnement**, qui rayonnent.

Sa précision est faible, de l'ordre du pour cent, mais il a un atout : il est **sélectif**. Il répond à **une** fréquence à la fois et dit **laquelle**. Le fréquencemètre, lui, affiche un nombre faux si plusieurs signaux forts sont présents. L'ondemètre sert donc à :

* vérifier qu'un étage multiplicateur est accordé sur la **bonne harmonique**, la deuxième et non la troisième ;
* chercher les **harmoniques** et les **oscillations parasites** d'un émetteur ;
* s'assurer qu'on émet bien dans la bonne bande.

<attention>
**Couplage lâche.** Trop près, l'ondemètre désaccorde le circuit qu'il mesure et l'indication devient floue. On l'éloigne jusqu'à n'avoir qu'une déviation faible, mais nette.
</attention>

---

**Le dip-mètre.** [index:Dip-mètre] C'est l'inverse : un petit **oscillateur** réglable, à bobines interchangeables, muni d'un indicateur. On l'approche d'un circuit accordé **hors tension** ; quand les deux fréquences coïncident, le circuit lui prend de l'énergie et l'aiguille **plonge** (*dip*). On trouve ainsi la résonance d'un circuit $LC$, d'une trappe ou d'une antenne. On en tire aussi une inductance inconnue : on la met en parallèle avec un condensateur connu et l'on applique la formule de Thomson.

**L'analyseur d'antenne.** [index:Analyseur d'antenne] Il envoie un signal très faible, balaie une plage de fréquences et mesure ce qui revient. Il trace le ROS et l'impédance en fonction de la fréquence : la résonance d'une antenne est au point où sa **réactance est nulle**, en général tout près du ROS minimal. On l'**étalonne** avant usage avec trois terminaisons : circuit ouvert, court-circuit et charge de $\qty{50}{\ohm}$.

| l: Appareil | l: Circuit étudié |
| ondemètre à absorption | en marche |
| dip-mètre | hors tension |
| analyseur d'antenne | hors tension, émetteur débranché |
[table:harec_m_resonance:Trois appareils pour trouver une résonance]
