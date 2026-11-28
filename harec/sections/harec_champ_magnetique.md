% Sources : E/h_feld, E/em_feld (traductions françaises du corpus 50ohm.de,
% CC BY 4.0), condensées. Blindage : ajouté, connaissance générale.

Tout conducteur parcouru par un courant s'entoure d'un **champ magnétique** [index:Champ magnétique] $H$ : une boussole posée près du fil dévie (Ørsted, 1820). Autour d'un fil rectiligne, les lignes de champ sont des **cercles fermés**, centrés sur le fil. L'intensité du champ croît avec le courant et décroît avec la distance $r$ au fil :

$H = \dfrac{I}{2 \pi r}$

Son unité est l'**ampère par mètre** ($\unit{\ampere\per\meter}$).

<margin>
[picture:833:harec_champ_fil:Lignes de champ magnétique autour d'un conducteur parcouru par un courant]
</margin>

Enroulé en **bobine**, le fil concentre le champ à l'intérieur, où il devient homogène ; les lignes se referment à l'extérieur. Pour une bobine de $N$ spires et de longueur moyenne $l$, $H = N \cdot I / l$. Une **bobine torique** referme ses lignes de champ à l'intérieur du tore : elle ne rayonne presque pas de champ de fuite.

<margin>
[picture:882:harec_champ_bobine:Lignes de champ magnétique dans une bobine cylindrique]
</margin>

<tip>
**Méthode — bobine torique.** Un tore de diamètre moyen $\qty{2,6}{\centi\meter}$ porte 6 spires parcourues par $\num{2,5}$ ampères. Longueur moyenne : $\pi \times \num{0,026} \approx \qty{0,082}{\meter}$. Champ : $6 \times \num{2,5} \div \num{0,082} \approx \qty{183}{\ampere\per\meter}$.
</tip>

---

**Induction.** Un champ magnétique **variable** fait naître une tension dans un conducteur voisin (Faraday, 1831). C'est le principe du transformateur, et la raison pour laquelle deux câbles parallèles se couplent.

**Blindage magnétique.** Le champ magnétique traverse le cuivre et l'aluminium. À basse fréquence, on le détourne avec un matériau **ferromagnétique** (fer, mu-métal), qui canalise les lignes de champ. En haute fréquence, le champ induit dans un écran conducteur des courants qui s'opposent à lui : un bon boîtier métallique fermé protège alors des deux champs à la fois.
