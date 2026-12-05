% Sources : N/widerstandsfarbcode, E/widerstand_smd, E/widerstand_materialien,
% E/widerstand_toleranz (traductions françaises du corpus 50ohm.de, CC BY 4.0),
% condensées. Puissance nominale, code R des CMS et moyen mnémotechnique :
% ajoutés, connaissance courante.

Une **résistance** [index:Résistance (composant)] limite le courant et transforme en chaleur l'énergie qu'elle reçoit. Elle se caractérise par trois valeurs : sa **valeur** en ohms, sa **tolérance**, et la **puissance** qu'elle peut dissiper sans dommage ($\qty{0,25}{\watt}$, $\qty{0,5}{\watt}$, $\qty{1}{\watt}$…). Une résistance qui dissipe plus que sa puissance nominale chauffe, change de valeur, puis brûle : on vérifie toujours $P = R \cdot I^2$ avant de la choisir.

| l: Technologie | X: Usage |
| à couche de carbone | bon marché, tolérance large, peu inductive, usage courant |
| à couche métallique | précise (faible tolérance), stable en température |
| à couche d'oxyde métallique | peu inductive, convient au-dessus de $\qty{30}{\mega\hertz}$, charges fictives VHF |
| bobinée | forte puissance, mais **inductive** : réservée aux basses fréquences |
[table:harec_types_resistances:Les technologies de résistances]

---

**Le code des couleurs.** [index:Code des couleurs] Sur une résistance à quatre anneaux, les deux premiers donnent les chiffres, le troisième le **multiplicateur**, le quatrième la **tolérance**.

<margin>
[picture:665:harec_code_couleurs:Résistance à quatre anneaux de couleur]
</margin>

| l: Couleur | c: Chiffre | l: Multiplicateur | l: Tolérance |
| noir | 0 | $\times 1$ | |
| marron | 1 | $\times 10$ | $\qty{\pm 1}{\percent}$ |
| rouge | 2 | $\times 100$ | $\qty{\pm 2}{\percent}$ |
| orange | 3 | $\times 1000$ | |
| jaune | 4 | $\times 10^4$ | |
| vert | 5 | $\times 10^5$ | |
| bleu | 6 | $\times 10^6$ | |
| violet | 7 | | |
| gris | 8 | | |
| blanc | 9 | | |
| or | | $\times \num{0,1}$ | $\qty{\pm 5}{\percent}$ |
| argent | | $\times \num{0,01}$ | $\qty{\pm 10}{\percent}$ |
[table:harec_tableau_couleurs:Le code des couleurs des résistances]

<tip>
**Méthode — lire une résistance.** Jaune, violet, orange, argent : 4 et 7 font 47, multipliés par $1000$, soit $\qty{47}{\kilo\ohm}$, à $\qty{\pm 10}{\percent}$ près ; la valeur réelle est comprise entre $\num{42,3}$ et $\qty{51,7}{\kilo\ohm}$. Pour retenir l'ordre des couleurs de 0 à 9 : « **N**e **M**angez **R**ien **O**u **J**e **V**ous **B**rûle **V**otre **G**rande **B**arbe ».
</tip>

Les composants montés en surface (**CMS**, en anglais *SMD*) portent un code de trois chiffres : les deux premiers sont les chiffres, le dernier le nombre de zéros. $\mathrm{113}$ signifie $11 \times 10^3 = \qty{11}{\kilo\ohm}$. Une lettre R tient lieu de virgule : $\mathrm{4R7}$ vaut $\qty{4,7}{\ohm}$.

<margin>
[picture:1006:harec_cms:Résistance CMS marquée 113]
</margin>
