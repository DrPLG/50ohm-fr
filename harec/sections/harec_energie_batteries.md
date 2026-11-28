% Sources : A/ladung_energie, N/batterien_und_akkus, A/akku (traductions
% françaises du corpus 50ohm.de, CC BY 4.0), condensées.

L'**énergie** [index:Énergie] $W$ est la puissance multipliée par la durée pendant laquelle elle est fournie :

$W = P \cdot t = U \cdot Q$

Son unité est le **joule** : $\qty{1}{\joule} = \qty{1}{\watt\second}$. Pour les grandes quantités, on compte en **wattheures** ($\qty{1}{\watt\hour} = \qty{3600}{\joule}$) ou en kilowattheures.

<tip>
**Méthode — chaleur dans une résistance.** Une tension de $\qty{10}{\volt}$ aux bornes d'une résistance de $\qty{100}{\ohm}$ y dissipe $P = 10^2 \div 100 = \qty{1}{\watt}$. En une heure, elle y transforme en chaleur $\qty{1}{\watt\hour}$, soit $\qty{3600}{\joule}$.
</tip>

---

Une **pile** ne sert qu'une fois ; un **accumulateur** [index:Accumulateur] se recharge, sa réaction chimique pouvant s'inverser. Plomb, nickel-hydrure métallique (NiMH), lithium-ion et lithium-fer-phosphate ($\mathrm{LiFePO_4}$) demandent chacun un **chargeur adapté** : une charge ou une décharge mal conduite peut provoquer échauffement, incendie ou explosion.

La **capacité** [index:Capacité d'un accumulateur] d'un accumulateur est la charge qu'il peut fournir, en **ampères-heures** ($\unit{\ampere\hour}$). Un accumulateur de $\qty{5}{\ampere\hour}$ fournit $\qty{1}{\ampere}$ pendant $\qty{5}{\hour}$, ou $\qty{5}{\ampere}$ pendant une heure : la durée de décharge vaut $t = Q / I$. L'énergie stockée est la capacité multipliée par la tension : $W = Q \cdot U$.

---

**Associer des éléments.** En **série**, les tensions s'additionnent et la capacité reste celle d'un élément. En **parallèle**, la tension reste celle d'un élément et les capacités s'additionnent. On n'associe que des éléments identiques, de même état de charge.

<tip>
**Méthode — accumulateur de station.** Quatre éléments $\mathrm{LiFePO_4}$ de $\qty{3,3}{\volt}$ et $\qty{4,2}{\ampere\hour}$ en série donnent $\qty{13,2}{\volt}$ et $\qty{4,2}{\ampere\hour}$, soit $\num{13,2} \times \num{4,2} \approx \qty{55}{\watt\hour}$. Un émetteur-récepteur qui consomme $\qty{1}{\ampere}$ en réception le vide en un peu plus de quatre heures ; à $\qty{20}{\ampere}$ en émission, en une douzaine de minutes ($\num{4,2} \div 20 = \qty{0,21}{\hour}$).
</tip>

<attention>
**Accumulateurs et court-circuit.** Un gros accumulateur, comme une batterie de voiture, peut débiter brièvement plus de $\qty{1000}{\ampere}$, et rien ne l'en empêche. On place toujours un **fusible** au plus près de ses bornes, et l'on évite la **décharge profonde**, qui l'abîme.
</attention>
