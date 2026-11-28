% Sources : N/ohmsches_gesetz, N/leistung (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées.

Un consommateur freine le passage du courant : il oppose une **résistance** [index:Résistance] $R$, mesurée en **ohms** ($\unit{\ohm}$). Pour une résistance donnée, le courant est **proportionnel** à la tension : doubler la tension double le courant. Le rapport des deux est la résistance, c'est la **loi d'Ohm** [index:Loi d'Ohm] :

$R = \dfrac{U}{I} \qquad I = \dfrac{U}{R} \qquad U = R \cdot I$

<margin>
[picture:664:harec_circuit_pile:Circuit d'une pile et d'une résistance]
</margin>

L'ohm se définit ainsi : $\qty{1}{\ohm} = \qty{1}{\volt\per\ampere}$. Une pile de $\qty{10}{\volt}$ qui débite $\qty{1}{\milli\ampere}$ dans une résistance indique une résistance de $10 \div \num{0,001} = \qty{10000}{\ohm}$, soit $\qty{10}{\kilo\ohm}$.

---

Le courant qui traverse une résistance la chauffe : l'énergie électrique y devient chaleur. La **puissance** [index:Puissance électrique] $P$, en **watts** ($\unit{\watt}$), est le produit de la tension et du courant. Avec la loi d'Ohm, on en tire deux autres formes :

$P = U \cdot I = R \cdot I^2 = \dfrac{U^2}{R}$

La puissance croît comme le **carré** du courant ou de la tension : doubler la tension aux bornes d'une même résistance quadruple la puissance. Le chapitre *Brouillages et protections* applique ces formules au rendement et à l'adaptation.

<tip>
**Méthode — le triangle.** Pour retrouver une formule, on écrit $U$ en haut d'un triangle, $R$ et $I$ en bas : cacher la grandeur cherchée donne le calcul. Même chose avec $P$ en haut, $U$ et $I$ en bas. Exemple : une lampe de $\qty{60}{\watt}$ sous $\qty{230}{\volt}$ absorbe $60 \div 230 \approx \qty{0,26}{\ampere}$, et sa résistance à chaud vaut $230^2 \div 60 \approx \qty{880}{\ohm}$.
</tip>
