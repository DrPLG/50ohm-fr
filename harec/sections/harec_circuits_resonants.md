% Sources : E/schwingkreis_1, A/schwingkreis_2, E/oszillatoren (quartz)
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.
% Filtre à quartz : ajouté, rubrique 3.2 du programme.

Une bobine et un condensateur associés forment un **circuit résonant** [index:Circuit résonant], ou circuit oscillant. L'énergie y passe du champ électrique du condensateur au champ magnétique de la bobine, puis revient. Il oscille à sa **fréquence de résonance** [index:Fréquence de résonance], celle où les deux réactances sont égales, $X_L = X_C$. C'est la **formule de Thomson** :

$f_0 = \dfrac{1}{2 \pi \sqrt{L C}}$

Augmenter $L$ ou $C$ **abaisse** la fréquence de résonance ; quadrupler l'un des deux la divise par deux.

<tip>
**Méthode — formule de Thomson.** $L = \qty{10}{\micro\henry}$ et $C = \qty{100}{\pico\farad}$ : $LC = \num{1e-15}$, $\sqrt{LC} \approx \num{3,16e-8}$, $f_0 = 1 \div (2\pi \times \num{3,16e-8}) \approx \qty{5,03}{\mega\hertz}$.
</tip>

<margin>
[picture:1026:harec_circuits_serie_parallele:Circuit résonant série (a) et parallèle (b)]
</margin>

| l: À la résonance | l: Circuit série | l: Circuit parallèle |
| impédance | **minimale**, égale à la résistance de pertes | **maximale** |
| courant fourni par la source | maximal | minimal |
| usage | circuit d'absorption, passe-bande en série | **circuit bouchon**, passe-bande vers la masse |
[table:harec_serie_ou_parallele:Circuit résonant série et parallèle]

<margin>
[picture:1037:harec_reponse_serie:Impédance d'un circuit résonant série en fonction de la fréquence]
[picture:1036:harec_reponse_parallele:Impédance d'un circuit résonant parallèle en fonction de la fréquence]
</margin>

Placé **en série** sur le trajet du signal, un circuit parallèle bloque sa fréquence de résonance : c'est le **circuit bouchon** [index:Circuit bouchon], des trappes d'antenne. Placé **vers la masse**, un circuit série court-circuite sa fréquence : c'est le **circuit d'absorption**. Les montages inverses donnent des **passe-bande**.

<margin>
[picture:1040:harec_circuit_bouchon_reponse:Circuit bouchon — la fréquence de résonance est arrêtée]
</margin>

---

**Facteur de qualité et bande passante.** Les pertes, résistance de la bobine surtout, amortissent le circuit. Le **facteur de qualité** $Q$ dit combien il est sélectif, et fixe sa **bande passante** $B$ à $\qty{-3}{\dB}$ :

$Q = \dfrac{f_0}{B} \qquad \text{circuit série : } Q = \dfrac{X_L}{R_\mathrm{s}} \qquad \text{circuit parallèle : } Q = \dfrac{R_\mathrm{p}}{X_L}$

Plus $Q$ est grand, plus la courbe est pointue et la bande étroite. Une charge branchée sur un circuit parallèle l'**amortit** : elle abaisse son $Q$ et élargit sa bande.

<tip>
**Méthode — bande passante.** Un circuit accordé sur $\qty{7}{\mega\hertz}$ avec $Q = 100$ a une bande passante de $\num{7000} \div 100 = \qty{70}{\kilo\hertz}$.
</tip>

---

**Le quartz.** [index:Quartz] Une lamelle de quartz vibre mécaniquement et, par effet **piézoélectrique**, se comporte comme un circuit résonant d'une stabilité et d'un facteur de qualité exceptionnels : plusieurs dizaines de milliers. Il a une résonance **série** et, un peu plus haut, une résonance **parallèle**. Plusieurs quartz associés forment un **filtre à quartz**, aux flancs très raides : c'est lui qui donne aux récepteurs leurs filtres de $\qty{500}{\hertz}$ ou de $\qty{2,7}{\kilo\hertz}$ en fréquence intermédiaire.
