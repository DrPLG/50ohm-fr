% Sources : N/fm, E/fm_2, A/fm_3, A/pm (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées. Indice de modulation : ajouté,
% programme 1.8.

En **modulation de fréquence** [index:Modulation de fréquence] (FM), la fréquence de la porteuse varie au rythme du signal modulant ; son amplitude reste constante.

<margin>
[picture:906:harec_signal_fm:Évolution d'un signal FM dans le temps — amplitude constante, fréquence variable]
</margin>

* L'**amplitude** du signal modulant (parler plus fort) fixe l'écart maximal de fréquence, l'**excursion** [index:Excursion de fréquence] $\Delta f$.
* La **fréquence** du signal modulant fixe la rapidité avec laquelle la fréquence de la porteuse va et vient.

Le rapport des deux est l'**indice de modulation** [index:Indice de modulation] :

$\beta = \dfrac{\Delta f}{f_\mathrm{mod}}$

La largeur de bande d'une émission FM se calcule par la **règle de Carson** [index:Règle de Carson], qui englobe environ $\qty{99}{\percent}$ de la puissance :

$B \approx 2 \cdot (\Delta f + f_\mathrm{mod\,max})$

<tip>
**Méthode — règle de Carson.** Excursion de $\qty{5}{\kilo\hertz}$, voix limitée à $\qty{3}{\kilo\hertz}$ : $B \approx 2 \times (5 + 3) = \qty{16}{\kilo\hertz}$. En FM à bande étroite (NFM), excursion de $\qty{2,5}{\kilo\hertz}$ : $2 \times (\num{2,5} + 3) = \qty{11}{\kilo\hertz}$. Le plafond français de largeur de bande, $\qty{12}{\kilo\hertz}$ entre $\num{28}$ et $\qty{144}{\mega\hertz}$, n'admet que la seconde sur $\qty{29}{\mega\hertz}$.
</tip>

L'information n'étant pas dans l'amplitude, le récepteur FM écrête le signal dans un **limiteur** avant de le démoduler : les parasites d'amplitude (allumage, moteurs, orages) disparaissent. C'est pourquoi la FM convient au trafic mobile. L'émetteur, lui, fournit la même puissance que l'on parle ou non, tant que l'alternat est enfoncé. On produit simplement une FM en faisant varier, par le signal BF, la capacité d'une **diode varicap** dans le circuit oscillant d'un oscillateur.

---

En **modulation de phase** [index:Modulation de phase] (PM), c'est la **phase** de la porteuse qui varie, proportionnellement à l'amplitude du signal modulant. FM et PM forment la famille des **modulations angulaires** : faire varier la phase fait varier la fréquence, et inversement. La différence se voit avec un signal carré : en PM, chaque front provoque un **saut de phase** immédiat ; en FM, il provoque un changement de fréquence.

<margin>
[picture:907:harec_signal_pm:Modulation de phase — sauts de phase de la porteuse]
</margin>

| l: Modulation | X: Ce qui varie | l: Largeur de bande |
| AM (A3E) | l'amplitude | $2 f_\mathrm{mod}$ |
| BLU (J3E) | l'amplitude, une seule bande, sans porteuse | $f_\mathrm{mod}$ |
| FM (F3E) | la fréquence | $2(\Delta f + f_\mathrm{mod})$ |
| PM (G3E) | la phase | comparable à la FM |
[table:harec_comparaison_modulations:Comparaison des modulations]
