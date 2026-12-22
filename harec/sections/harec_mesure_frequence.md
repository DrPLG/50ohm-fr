% Sources : E/frequenzmessung_1, A/frequenzmessung_2 (traductions françaises
% du corpus 50ohm.de, CC BY 4.0), condensées.

Le **fréquencemètre** [index:Fréquencemètre] **compte** les périodes du signal pendant une durée connue, le **temps de porte** $T_\mathrm{G}$. S'il compte $\num{1000}$ périodes en une seconde, la fréquence est de $\qty{1000}{\hertz}$. Plus la porte est longue, plus la mesure est fine :

$\Delta f = \dfrac{1}{T_\mathrm{G}}$

[picture:1126:harec_m_temps_porte:Un signal de 1,1 kHz compté pendant deux temps de porte]

<tip>
**Méthode — temps de porte.** Pour lire à $\qty{10}{\hertz}$ près, il faut une porte de $1 \div 10 = \qty{0,1}{\second}$. Pour lire à $\qty{1}{\hertz}$ près, une seconde entière.
</tip>

La **résolution** dépend du temps de porte ; la **précision** dépend du quartz qui sert de **base de temps**. Un quartz juste à $\num{1}$ ppm laisse une erreur de $\qty{145}{\hertz}$ sur $\qty{145}{\mega\hertz}$, quel que soit le nombre de chiffres affichés.

Au-dessus de sa limite, on fait précéder l'appareil d'un **prédiviseur** : derrière un diviseur par dix, $\qty{2,4}{\giga\hertz}$ s'affichent $\qty{240}{\mega\hertz}$.

---

**Sur un émetteur**, on mesure une **porteuse non modulée**, prélevée par un atténuateur ou par un couplage très lâche. Un émetteur BLU sans modulation n'émet rien : on lui injecte une tonalité, que l'on **retranche** de la lecture en BLS et que l'on **ajoute** en BLI. Avec une tonalité de $\qty{1}{\kilo\hertz}$ en BLS, une lecture de $\qty{14201}{\kilo\hertz}$ correspond à une porteuse de $\qty{14200}{\kilo\hertz}$.

**Sur un récepteur**, on fait l'inverse : on lui envoie un signal de fréquence connue, celui d'un générateur ou d'un **calibrateur à quartz** (chapitre *Récepteurs*), et l'on compare avec son affichage.

**À l'oscilloscope**, on lit la période et l'on calcule $f = 1/T$. C'est moins précis : quelques pour cent.
