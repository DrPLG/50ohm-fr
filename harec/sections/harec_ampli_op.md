% Rubrique 3.4 (« ampli op, bref » selon la matrice). Rien dans le corpus :
% section écrite à neuf, connaissance courante, à faire relire (Sylvain F6DBI).

L'**amplificateur opérationnel** [index:Amplificateur opérationnel] (AOP) est un circuit intégré à deux entrées, l'une **non inverseuse** (+), l'autre **inverseuse** (−), et une sortie. Il amplifie la **différence** des deux tensions d'entrée avec un gain énorme, plusieurs centaines de milliers, et ses entrées ne consomment presque aucun courant.

Seul, il saturerait au moindre écart. On l'emploie donc toujours avec une **contre-réaction** : une partie de la sortie, prélevée par deux résistances, revient sur l'entrée inverseuse. Le gain ne dépend alors plus que de ces résistances.

| l: Montage | l: Gain en tension | X: Propriétés |
| inverseur | $-\dfrac{R_2}{R_1}$ | sortie en opposition de phase ; entrée sur $R_1$ |
| non inverseur | $1 + \dfrac{R_2}{R_1}$ | sortie en phase ; impédance d'entrée très élevée |
| suiveur | 1 | étage tampon : sortie en phase, impédance de sortie faible |
[table:harec_montages_aop:Montages de base de l'amplificateur opérationnel]

$R_2$ est la résistance de contre-réaction, entre la sortie et l'entrée inverseuse ; $R_1$ relie l'entrée inverseuse à l'entrée du signal (inverseur) ou à la masse (non inverseur).

<tip>
**Méthode — gain d'un AOP.** Montage inverseur, $R_1 = \qty{10}{\kilo\ohm}$, $R_2 = \qty{100}{\kilo\ohm}$ : gain $-10$, soit $\qty{20}{\dB}$, en opposition de phase. Les mêmes résistances en montage non inverseur donnent un gain de 11.
</tip>

L'AOP sert surtout en basse fréquence : préamplificateurs de microphone, filtres actifs de télégraphie ou de BLU, comparateurs.
