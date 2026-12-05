% Sources : E/schwingkreis_1, A/schwingkreis_2 (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées. Filtres en pi et en T : ajoutés,
% connaissance courante, rubrique 3.2 du programme.

Un **filtre** laisse passer certaines fréquences et en affaiblit d'autres. Les plus simples sont des **diviseurs de tension** dont l'un des éléments dépend de la fréquence : un condensateur, dont la réactance baisse quand la fréquence monte, ou une bobine, dont la réactance monte.

* **Passe-bas** [index:Passe-bas] : il laisse passer les fréquences basses et affaiblit les hautes. Une résistance en série, un condensateur vers la masse.
* **Passe-haut** [index:Passe-haut] : l'inverse. Un condensateur en série, une résistance (ou une bobine) vers la masse.

<margin>
[picture:1024:harec_reponse_passe_bas:Réponse d'un passe-bas]
[picture:1022:harec_reponse_passe_haut:Réponse d'un passe-haut]
</margin>

La **fréquence de coupure** [index:Fréquence de coupure] est celle où la tension de sortie est tombée à $1/\sqrt{2} \approx \qty{70}{\percent}$ de sa valeur, soit $\qty{-3}{\dB}$. Pour une cellule RC :

$f_\mathrm{c} = \dfrac{1}{2 \pi R C}$

<tip>
**Méthode — fréquence de coupure.** $R = \qty{1}{\kilo\ohm}$ et $C = \qty{100}{\nano\farad}$ : $f_\mathrm{c} = 1 \div (2\pi \times 1000 \times \num{100e-9}) \approx \qty{1,6}{\kilo\hertz}$. Pour retenir le sens d'un filtre LC : une **bobine en série** bloque la HF, c'est un passe-bas ; un **condensateur en série** bloque les basses fréquences, c'est un passe-haut.
</tip>

---

Une cellule RC a une pente douce et dissipe de la puissance dans sa résistance. En HF, on construit les filtres avec des **bobines et des condensateurs**, sans pertes, et l'on enchaîne plusieurs cellules pour des flancs plus raides. Les deux formes de base :

* le filtre en **π** : un élément en série entre deux éléments vers la masse — par exemple condensateur, bobine, condensateur pour un passe-bas ;
* le filtre en **T** : un élément vers la masse entre deux éléments en série — par exemple bobine, condensateur, bobine pour un passe-bas.

Le **filtre passe-bas** en π, placé à la sortie d'un émetteur, affaiblit les harmoniques ; il sert aussi d'adaptateur d'impédance dans les étages de puissance. Un **diplexeur** associe un passe-bas et un passe-haut pour séparer deux bandes sur un même câble, par exemple $\qty{2}{\meter}$ et $\qty{70}{\centi\meter}$.

La **bande passante** d'un filtre est l'écart entre ses deux fréquences de coupure à $\qty{-3}{\dB}$. Les filtres des récepteurs se choisissent selon le mode : environ $\qty{500}{\hertz}$ pour la télégraphie, $\qty{2,7}{\kilo\hertz}$ pour la BLU.
