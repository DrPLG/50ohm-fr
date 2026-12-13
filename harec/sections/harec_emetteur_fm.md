% Sources : A/modulatoren (traduction française du corpus 50ohm.de,
% CC BY 4.0), condensée. Modulation indirecte par la phase et
% multiplication de l'excursion : ajoutées, à faire relire (Sylvain F6DBI).

L'émetteur FM (F3E) fait varier la **fréquence** de son oscillateur au rythme de la BF. L'excursion, l'indice de modulation et la règle de Carson sont au chapitre *Électricité, électromagnétisme et radioélectricité*.

**La modulation directe.** [index:Diode varicap] Une **diode à capacité variable** (varicap), polarisée en inverse, fait partie du circuit accordé de l'oscillateur. On superpose la BF à sa tension de polarisation : sa capacité varie au rythme de la BF, et avec elle la fréquence de l'oscillateur. C'est la modulation d'un **VCO** (chapitre *Circuits*). Dans un synthétiseur, la boucle à verrouillage de phase doit être assez lente pour ne pas « corriger » la modulation.

<margin>
[picture:155:harec_e_modulateur_fm:Oscillateur modulé en fréquence par une diode varicap]
</margin>

**La modulation indirecte.** Un oscillateur à quartz, très stable, se laisse mal tirer en fréquence. On module alors la **phase** dans un étage qui suit l'oscillateur, puis on **multiplie** la fréquence. Comme la multiplication multiplie aussi l'excursion, une faible excursion obtenue sur une fréquence basse devient l'excursion voulue à la sortie.

<tip>
**Méthode — excursion après multiplication.** Un oscillateur sur $\qty{12}{\mega\hertz}$ est modulé avec une excursion de $\qty{250}{\hertz}$ puis multiplié par 12. La sortie est sur $\qty{144}{\mega\hertz}$, avec une excursion de $12 \times 250 = \qty{3000}{\hertz}$, soit $\qty{3}{\kilo\hertz}$. Inversement, pour $\qty{2,5}{\kilo\hertz}$ à la sortie, l'oscillateur ne doit dévier que de $2500 \div 12 \approx \qty{208}{\hertz}$.
</tip>

---

**Limiter l'excursion.** Une BF trop forte donne une excursion trop grande : le signal s'élargit et déborde sur les canaux voisins. L'amplificateur BF d'un émetteur FM comporte donc un **limiteur**, par exemple deux diodes tête-bêche qui écrêtent la BF, suivi d'un **filtre passe-bas** qui retire les harmoniques nées de l'écrêtage. Un réglage fixe la limite.

<margin>
[picture:44:harec_e_limiteur_excursion:Limiteur d'excursion — diodes tête-bêche suivies d'un filtre]
</margin>

L'amplitude d'un émetteur FM est **constante** : son étage final peut travailler en **classe C**, au meilleur rendement, sans déformer l'information (chapitre *Circuits*, section *Les classes d'amplification*).
