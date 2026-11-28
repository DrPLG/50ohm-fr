% Sources : N/bandbreite, E/bandbreite_2, A/bandreite_3, E/ssb_2
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.
% Plafonds français : décision ARCEP n° 2012-1241, repris de I.2.

La **largeur de bande** [index:Largeur de bande] d'un signal, en hertz, est l'écart entre la plus haute et la plus basse des fréquences qu'il occupe. On la mesure ordinairement entre les points où la puissance est tombée à la moitié de son maximum, soit $\qty{-3}{\dB}$. Pour une émission, on retient la bande qui contient $\qty{99}{\percent}$ de la puissance.

<margin>
[picture:1044:harec_largeur_bande_fig:Définition de la largeur de bande]
</margin>

| l: Émission | X: Largeur de bande usuelle |
| télégraphie (CW, A1A) | quelques centaines de hertz, selon la vitesse |
| BLU (J3E) | environ $\qty{2,7}{\kilo\hertz}$ |
| AM (A3E) | environ $\qty{5,4}{\kilo\hertz}$, double de la BLU |
| FM à bande étroite (F3E) | environ $\qty{11}{\kilo\hertz}$ |
| FM à large bande | $\qty{16}{\kilo\hertz}$ et plus |
[table:harec_largeurs_usuelles:Largeurs de bande usuelles]

---

La largeur de bande se partage : un signal plus large que nécessaire brouille les voisins. En France, elle est **plafonnée** selon la fréquence ($\qty{6}{\kilo\hertz}$ en dessous de $\qty{28}{\mega\hertz}$, $\qty{12}{\kilo\hertz}$ jusqu'à $\qty{144}{\mega\hertz}$, $\qty{20}{\kilo\hertz}$ jusqu'à $\qty{225}{\mega\hertz}$ : chapitre *Réglementation nationale*), et le signal doit rester **tout entier à l'intérieur de la bande**.

<tip>
**Méthode — près d'une limite de bande.** Une FM de $\qty{15}{\kilo\hertz}$ s'étend de $\qty{7,5}{\kilo\hertz}$ de part et d'autre de la porteuse : réglée sur $\qty{430,000}{\mega\hertz}$, elle déborderait sous la bande ; il faut au moins $\qty{430,0075}{\mega\hertz}$. Une BLU ne s'étend que d'un côté : en USB, on ne s'approche pas de la limite haute ; en LSB, de la limite basse.
</tip>
