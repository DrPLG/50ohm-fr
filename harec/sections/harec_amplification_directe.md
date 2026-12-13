% Sources : N/aufbau_empfaenger, E/ueberlagerungsempfaenger_einfachsuper_1
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.

Un récepteur se décrit par un **synoptique** [index:Synoptique], ou schéma-bloc : chaque bloc remplit une fonction, sans descendre au niveau des composants. L'examen en fait grand usage — il faut savoir nommer chaque bloc et dire son rôle.

<margin>
[picture:736:harec_r_amplification_directe:Récepteur à amplification directe]
</margin>

Le plus simple est le **récepteur à amplification directe** [index:Récepteur à amplification directe] : la fréquence reçue n'y est pas changée jusqu'au démodulateur. De l'antenne au haut-parleur :

1. l'**antenne** capte une multitude d'ondes et les transforme en tensions et courants HF ;
2. le **filtre passe-bande** ne laisse passer que la plage de fréquences voulue ;
3. l'**amplificateur HF** amplifie le signal ainsi choisi, par exemple sur $\qty{144,3}{\mega\hertz}$ ;
4. le **démodulateur**, ou détecteur, retire la porteuse et retrouve l'information transmise, par exemple la voix : c'est le signal **BF** (basse fréquence), au-dessous de $\qty{20}{\kilo\hertz}$ ;
5. l'**amplificateur BF** porte ce signal au niveau qu'exige le haut-parleur ;
6. le **haut-parleur** le transforme en onde sonore.

Sur le symbole du filtre passe-bande, les deux ondes barrées sont les fréquences arrêtées, au-dessus et au-dessous ; l'onde du milieu, celle qui passe. Le démodulateur est dessiné par le symbole de la **diode**, cœur de nombreux détecteurs (chapitre *Circuits*, section *Les détecteurs*). Le récepteur à galène, qui n'a ni amplificateur ni pile, en est la forme la plus dépouillée.

---

**Son défaut : la sélectivité.** Pour séparer une station de ses voisines, il faudrait des filtres très étroits. Plusieurs circuits accordés en cascade y parviennent, mais **tous doivent suivre** chaque changement de fréquence : leur réglage simultané est laborieux, et la sélectivité varie d'un bout à l'autre de la gamme. C'est pour lever cette difficulté qu'est né, vers 1918, le **récepteur superhétérodyne**, étudié dans la section suivante. Lucien Lévy en France, Edwin Armstrong aux États-Unis et Walter Schottky en Allemagne y ont travaillé chacun de leur côté.

Deux qualités servent à juger un récepteur, quel qu'il soit : la **sensibilité**, son aptitude à recevoir des signaux faibles, et la **sélectivité**, son aptitude à séparer le signal voulu des signaux voisins. Elles sont détaillées dans la section *Sélectivité, sensibilité, stabilité*.
