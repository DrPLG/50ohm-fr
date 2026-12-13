% Sources : E/ueberlagerungsempfaenger_einfachsuper_1, A/ueberlagerungsempfaenger_einfachsuper_2
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.
% Termes « supradyne » et « infradyne » et valeurs de FI usuelles : ajoutés.

L'idée du **superhétérodyne** [index:Superhétérodyne], ou récepteur à changement de fréquence, est simple : au lieu d'accorder tous les filtres sur la fréquence reçue, on **transpose** le signal reçu sur une fréquence **fixe**, la **fréquence intermédiaire** [index:Fréquence intermédiaire] (FI). Sur une fréquence fixe, on sait construire des filtres très sélectifs, aux flancs raides, qu'on n'a jamais à régler.

[picture:913:harec_r_superheterodyne:Superhétérodyne à simple changement de fréquence]

La transposition est l'œuvre d'un **mélangeur**, alimenté par le signal reçu $f_\mathrm{e}$ et par un **oscillateur local** variable $f_\mathrm{o}$, le **VFO** (*variable frequency oscillator*). On règle le récepteur en déplaçant le VFO : la fréquence reçue est celle qui tombe dans la FI.

$f_\mathrm{FI} = \left| f_\mathrm{e} - f_\mathrm{o} \right|$

Dans l'exemple de la figure, le filtre d'entrée laisse passer les ondes courtes, de $\qty{3}{\mega\hertz}$ à $\qty{30}{\mega\hertz}$ ; le VFO parcourt $\qty{3,455}{\mega\hertz}$ à $\qty{30,455}{\mega\hertz}$ ; tout signal reçu est ramené sur la FI de $\qty{455}{\kilo\hertz}$. Les étages qui suivent, filtre et amplificateur FI, détecteur, BFO, travaillent tous sur cette même fréquence.

L'oscillateur peut être placé **au-dessus** de la fréquence reçue (montage **supradyne**) ou **au-dessous** (montage **infradyne**). Les FI les plus courantes sont $\qty{455}{\kilo\hertz}$ pour l'AM, $\qty{10,7}{\mega\hertz}$ pour la FM, $\qty{9}{\mega\hertz}$ dans bien des émetteurs-récepteurs BLU.

<tip>
**Méthode — fréquence de l'oscillateur local.** Pour recevoir $\qty{7,050}{\mega\hertz}$ avec une FI de $\qty{455}{\kilo\hertz}$, l'oscillateur se place sur $\num{7,050} + \num{0,455} = \qty{7,505}{\mega\hertz}$ (au-dessus), ou sur $\num{7,050} - \num{0,455} = \qty{6,595}{\mega\hertz}$ (au-dessous). Les deux solutions sont justes : l'énoncé dit lequel des deux montages est employé.
</tip>

---

**Ce qu'on y gagne.** La sélectivité est fixée par le **filtre FI**, quelle que soit la fréquence reçue. Comme il n'a pas à être accordable, on l'optimise en largeur de bande et en raideur de flancs : **filtre à quartz**, céramique ou numérique, d'environ $\qty{2,4}{\kilo\hertz}$ pour la BLU, $\qty{300}{\hertz}$ à $\qty{500}{\hertz}$ pour la télégraphie. Les étages FI, eux aussi fixes, sont plus simples et plus stables.

**Ce qu'on y perd.** Le mélange fait naître une seconde fréquence de réception, la **fréquence image**, traitée deux sections plus loin. C'est la contrepartie du principe.

**La conversion directe.** [index:Conversion directe] Dans le cas extrême, l'oscillateur est réglé tout près de la fréquence reçue : la « fréquence intermédiaire » est directement la BF. Le récepteur est très simple, mais il n'a pas de filtre FI : sa sélectivité ne tient qu'à un filtre BF.
