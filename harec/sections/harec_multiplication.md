% Sources : E/frequenzvervielfacher_1, A/frequenzvervielfacher_2,
% E/transverter_1 (traductions françaises du corpus 50ohm.de, CC BY 4.0),
% condensées.

Un **multiplicateur de fréquence** [index:Multiplicateur de fréquence] fournit un multiple entier de sa fréquence d'entrée. Il **déforme** volontairement le signal dans un étage non linéaire, une diode ou un amplificateur en **classe C**, ce qui crée des **harmoniques** ; un **circuit accordé** sur l'harmonique voulue la sélectionne. On se limite en pratique au **doublement** et au **triplement** : les harmoniques plus élevées sont trop faibles.

<margin>
[picture:1042:harec_e_doubleur:Synoptique d'un doubleur de fréquence]
</margin>

Pour multiplier davantage, on met des étages **en cascade** : leurs facteurs se **multiplient**. Doubleur puis tripleur font un facteur 6 ; trois tripleurs, un facteur 27.

<margin>
[picture:489:harec_e_multiplicateur:Multiplicateur à transistor en classe C, sans polarisation de base]
</margin>

Le montage typique est un transistor **sans tension de polarisation de base** : il ne conduit que sur les crêtes, en classe C, et son courant de collecteur, très déformé, est riche en harmoniques. Le circuit accordé du collecteur, réglé sur $2f$ ou $3f$, en extrait la bonne.

<tip>
**Méthode — chaîne de multiplication.** Un oscillateur à quartz de $\qty{12}{\mega\hertz}$ suivi d'un tripleur, d'un doubleur et d'un doubleur donne $12 \times 3 \times 2 \times 2 = \qty{144}{\mega\hertz}$. Pour remonter de la sortie à l'oscillateur, on **divise** : $144 \div 12 = \qty{12}{\mega\hertz}$. Entre les étages, on trouve $\qty{36}{\mega\hertz}$ et $\qty{72}{\mega\hertz}$ : ces fréquences intermédiaires existent aussi dans l'appareil.
</tip>

---

**Ce qui se multiplie avec la fréquence.**

* Les **écarts** de fréquence : un oscillateur qui dérive de $\qty{100}{\hertz}$ devant un multiplicateur par 12 fait dériver la sortie de $\qty{1,2}{\kilo\hertz}$. Les oscillateurs des transverteurs pour les gigahertz sont donc des quartz compensés, voire asservis à une référence GPS.
* L'**excursion** de la FM : une excursion de $\qty{250}{\hertz}$ sur l'oscillateur devient $\qty{3}{\kilo\hertz}$ après une multiplication par 12 (section *L'émetteur FM*).

**Ce qu'il faut surveiller.** Chaque étage produit, outre l'harmonique voulue, la fondamentale et les autres harmoniques ; les fréquences intermédiaires de la chaîne sont autant de sources de **rayonnements non essentiels**. Les multiplicateurs doivent être **bien blindés** et suivis de filtres. Autrefois, un seul oscillateur stable sur $\qty{3,5}{\mega\hertz}$ desservait par multiplication les bandes de $\qty{7}{\mega\hertz}$, $\qty{14}{\mega\hertz}$ et $\qty{28}{\mega\hertz}$, qui sont des multiples entiers de la première.
