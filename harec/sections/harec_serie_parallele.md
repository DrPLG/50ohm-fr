% Sources : E/reihe_parallel_widerstand, E/reihe_parallel_widerstandsnetz_1,
% A/reihe_parallel_widerstandsnetz_2, E/reihe_parallel_kondensator,
% A/reihenschaltung_spule, A/reihe_parallel_gemischt (traductions françaises
% du corpus 50ohm.de, CC BY 4.0), condensées.

Quand une valeur manque dans la série normalisée, ou qu'un composant doit supporter plus de puissance ou de tension qu'il n'en tient seul, on en associe plusieurs.

**En série**, le même courant traverse tous les composants, et les tensions s'additionnent. **En parallèle**, tous ont la même tension à leurs bornes, et les courants s'additionnent. Les résistances et les bobines suivent les mêmes règles ; les condensateurs suivent les règles **inverses**.

| l: Composant | l: En série | l: En parallèle |
| résistances | $R = R_1 + R_2 + \dots$ | $\dfrac{1}{R} = \dfrac{1}{R_1} + \dfrac{1}{R_2} + \dots$ |
| bobines (sans couplage) | $L = L_1 + L_2 + \dots$ | $\dfrac{1}{L} = \dfrac{1}{L_1} + \dfrac{1}{L_2} + \dots$ |
| condensateurs | $\dfrac{1}{C} = \dfrac{1}{C_1} + \dfrac{1}{C_2} + \dots$ | $C = C_1 + C_2 + \dots$ |
[table:harec_regles_serie_parallele:Associer des résistances, des bobines et des condensateurs]

<margin>
[picture:945:harec_resistances_parallele:Résistances en parallèle, tensions et courants]
</margin>

Pour **deux** composants en parallèle (ou deux condensateurs en série), on retient la forme « produit sur somme » :

$R = \dfrac{R_1 \cdot R_2}{R_1 + R_2}$

et pour $n$ composants **identiques** : $R/n$ en parallèle, $n \cdot R$ en série.

* En série, le total dépasse **la plus grande** des résistances ; en parallèle, il est inférieur à **la plus petite**.
* Des condensateurs en **parallèle** ajoutent leurs surfaces : la capacité augmente, la tension de service reste celle du plus faible. En **série**, la capacité diminue mais la tension supportée augmente.
* Une bobine réelle a une petite **capacité propre**, entre ses spires, qui s'ajoute aux condensateurs placés en parallèle sur elle.

<tip>
**Méthode — réseaux de composants.** Dix résistances de $\qty{500}{\ohm}$ en parallèle font $500 \div 10 = \qty{50}{\ohm}$ : une charge fictive de forte puissance. $\qty{100}{\micro\farad}$, $\qty{200}{\micro\farad}$ et $\qty{200}{\micro\farad}$ en série : $1/C = \num{0,01} + \num{0,005} + \num{0,005} = \num{0,02}$, soit $C = \qty{50}{\micro\farad}$. Dans un réseau mixte, on simplifie d'abord les groupes les plus petits, de l'intérieur vers l'extérieur.
</tip>

<margin>
[picture:822:harec_condensateurs_parallele:Trois condensateurs en parallèle]
[picture:823:harec_condensateurs_serie:Trois condensateurs en série]
</margin>
