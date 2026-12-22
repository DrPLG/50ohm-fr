% Sources : A/sender_messungen, N/dummy_load_1, A/dummy_load_2 (traductions
% françaises du corpus 50ohm.de, CC BY 4.0), condensées. Exemple chiffré de
% la sonde : calculé pour ce livre.

On mesure la puissance d'un émetteur sur une **charge non rayonnante** [index:Charge non rayonnante], ou charge fictive (*dummy load*) : une résistance de $\qty{50}{\ohm}$ **non inductive**, capable de dissiper la puissance. L'émetteur la voit comme une antenne parfaitement adaptée, et rien n'est rayonné. Elle n'est plus obligatoire en France, à la différence de l'**indicateur de puissance** (chapitre *Réglementation nationale*), mais elle reste indispensable pour régler et mesurer sans gêner personne. On l'assemble souvent avec des résistances en parallèle : vingt résistances de $\qty{1}{\kilo\ohm}$ et $\qty{2}{\watt}$ font $1000 \div 20 = \qty{50}{\ohm}$ et supportent $\qty{40}{\watt}$.

**La sonde HF.** [index:Sonde HF] Une **diode** redresse la tension HF et un **condensateur** se charge à la valeur de **crête**, que l'on lit en continu avec un multimètre. La diode retient sa tension de seuil, qu'il faut rajouter.

<margin>
[picture:576:harec_m_sonde_hf:Sonde HF avec sa charge de 50 ohms et un diviseur par deux]
</margin>

<tip>
**Méthode — de la sonde à la puissance.** La sonde de la figure divise d'abord la tension par deux. Au point A, on lit $\qty{4,7}{\volt}$ ; la diode Schottky retient $\qty{0,3}{\volt}$. Avant la diode : $\num{4,7} + \num{0,3} = \qty{5}{\volt}$. À l'entrée : $\hat{U} = 2 \times 5 = \qty{10}{\volt}$. Puissance dans $\qty{50}{\ohm}$ : $P = \hat{U}^2 / (2R) = 100 \div 100 = \qty{1}{\watt}$.
</tip>

---

**Puissance moyenne ou puissance de crête ?** Pour une porteuse constante, en télégraphie manipulateur baissé ou en FM, les deux sont égales. En BLU et en AM, elles diffèrent :

* la **puissance de crête** (PEP) se mesure à l'oscilloscope, au sommet de l'enveloppe, ou avec un wattmètre en position **PEP**, qui garde la valeur maximale ;
* la **puissance moyenne** est celle qui **chauffe** la charge ; un wattmètre ordinaire, dont l'aiguille est lente, en donne une idée.

À l'oscilloscope, la tension crête à crête suffit : $P = U_\mathrm{ss}^2 / (8R)$. Pour $\qty{200}{\volt}$ sur $\qty{50}{\ohm}$ : $\num{40000} \div 400 = \qty{100}{\watt}$. On excite l'émetteur BLU avec deux tonalités, jamais avec la voix (chapitre *Brouillages et protections*, section *La puissance en crête (PEP)*).

Pour une puissance trop forte, on intercale un **atténuateur** et l'on en tient compte : derrière $\qty{20}{\decibel}$, une lecture de $\qty{1}{\watt}$ signifie $\qty{100}{\watt}$.
