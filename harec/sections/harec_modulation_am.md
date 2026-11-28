% Sources : N/modulationsarten, E/unmodulierter_traeger, N/am, A/am_2
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.

Une **porteuse** [index:Porteuse] non modulée, sinusoïde d'amplitude, de fréquence et de phase constantes, n'occupe qu'une fréquence et ne transmet rien. Pour lui faire porter la voix ou des données, on fait varier l'une de ses grandeurs au rythme du **signal modulant** (basse fréquence, BF) : c'est la **modulation** [index:Modulation]. On module l'**amplitude** (AM et BLU) ou l'**angle**, c'est-à-dire la fréquence (FM) ou la phase (PM). Les désignations officielles des émissions, A3E, J3E, F3E, sont au chapitre *Réglementation nationale*.

---

En **modulation d'amplitude** [index:Modulation d'amplitude] (AM), l'amplitude de la porteuse suit le signal modulant ; sa fréquence ne change pas. La courbe qui relie les sommets de la porteuse, l'**enveloppe**, reproduit le signal BF. La télégraphie (CW), où la porteuse est simplement allumée et éteinte, en est le cas extrême.

Le **taux de modulation** $m$ [index:Taux de modulation] compare l'amplitude du signal modulant à celle de la porteuse non modulée :

$m = \dfrac{\hat{U}_\mathrm{mod}}{\hat{U}_\mathrm{p}}$

<margin>
[picture:24:harec_am_100:Signal AM modulé à $\qty{100}{\percent}$]
[picture:28:harec_am_surmod:Signal AM surmodulé — l'enveloppe est écrêtée]
</margin>

À $m = 1$ ($\qty{100}{\percent}$), l'enveloppe descend jusqu'à zéro et monte au double de l'amplitude de la porteuse. Au-delà, c'est la **surmodulation** [index:Surmodulation] : l'enveloppe est écrêtée, le signal démodulé est déformé, et l'émission s'élargit en produits indésirables (*splatter*) qui brouillent les voisins. En AM, le taux de modulation ne doit pas dépasser $\qty{100}{\percent}$.

---

Moduler la porteuse fait apparaître de part et d'autre deux **bandes latérales** [index:Bande latérale] : la bande latérale **inférieure** (LSB, *lower sideband*) et la bande latérale **supérieure** (USB, *upper sideband*). Un signal modulant de fréquence $f_\mathrm{mod}$ donne deux raies, en $f_\mathrm{p} - f_\mathrm{mod}$ et $f_\mathrm{p} + f_\mathrm{mod}$. L'information est dans les bandes latérales, chacune la portant entière ; la porteuse n'en porte aucune.

La **largeur de bande** d'une émission AM est donc le **double** de la plus haute fréquence modulante :

$B_\mathrm{AM} = 2 \cdot f_\mathrm{mod\,max}$

<tip>
**Méthode — spectre d'une AM.** Une porteuse de $\qty{3650}{\kilo\hertz}$ modulée par un son de $\qty{1}{\kilo\hertz}$ donne trois raies : $\num{3649}$, $\num{3650}$ et $\qty{3651}{\kilo\hertz}$. Une voix limitée à $\qty{2,7}{\kilo\hertz}$ occupe $\qty{5,4}{\kilo\hertz}$.
</tip>
