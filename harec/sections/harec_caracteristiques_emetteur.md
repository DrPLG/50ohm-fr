% Sources : A/oszillator_spannungsstabilitaet, A/ssb_3 (deux tons),
% E/senderausgangsleistung, A/unerwuenschte_aussendungen_3 (ronflement)
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.
% Rayonnement du coffret (rubrique 5.4, absent du corpus) et méthode des ppm :
% écrits à neuf, à faire relire (Sylvain F6DBI). Plafonds réglementaires :
% renvoi à I.2, rien de nouveau.

La rubrique 5.4 du programme énumère les qualités d'un émetteur. Plusieurs ont déjà été vues : elles sont rappelées d'une ligne avec leur renvoi.

**La stabilité de fréquence.** [index:Stabilité de fréquence] L'émetteur doit rester sur sa fréquence, et dans la bande. La fréquence d'un VFO dépend de la température et de sa **tension d'alimentation** : on lui donne un régulateur à lui seul, filtré et découplé des autres étages. Les quartz, compensés (TCXO) ou thermostatés (OCXO), et les synthétiseurs font mieux (chapitre *Circuits*). La stabilité s'exprime souvent en **ppm**, millionièmes de la fréquence.

<tip>
**Méthode — stabilité en ppm.** Un oscillateur stable à $\num{0,5}$ ppm, sur $\qty{435}{\mega\hertz}$, peut s'écarter de $435 \times \num{0,5} = \qty{217,5}{\hertz}$, environ $\qty{220}{\hertz}$. Sur $\qty{14}{\mega\hertz}$, la même stabilité donne $\qty{7}{\hertz}$.
</tip>

**Les largeurs de bande BF et HF.** La bande BF va de $\qty{300}{\hertz}$ à $\qty{3}{\kilo\hertz}$ environ en phonie. La largeur de bande HF en découle : à peu près celle de la BF en BLU ($\qty{2,7}{\kilo\hertz}$), le double en AM, beaucoup plus en FM selon la règle de Carson (chapitre *Électricité, électromagnétisme et radioélectricité*). Les plafonds sont au chapitre *Réglementation nationale*.

**L'excursion et l'indice de modulation** de la FM : même chapitre ; la section *L'émetteur FM* dit comment on les limite.

---

**La non-linéarité.** [index:Non-linéarité] Un émetteur BLU doit être **linéaire** : un étage qui déforme le signal crée des produits d'intermodulation qui l'élargissent. On le vérifie par l'**essai à deux tons** : deux sons BF, par exemple $\qty{700}{\hertz}$ et $\qty{1200}{\hertz}$, sans rapport entier entre eux. À l'oscilloscope, sur une charge, l'enveloppe HF doit battre à la différence, $\qty{500}{\hertz}$, avec des arches **régulières** ; des sommets aplatis signalent une saturation. Le même essai sert à mesurer la PEP.

[picture:1092:harec_e_deux_tons:Un ton et deux tons, en AM et en BLU]

**L'impédance et la puissance de sortie.** L'émetteur est construit pour débiter sur une charge de $\qty{50}{\ohm}$ ; sur une charge désadaptée, il réduit sa puissance pour se protéger (chapitre *Antennes et lignes*). La puissance se mesure **directement à sa sortie**, en PEP, sur une charge de $\qty{50}{\ohm}$, avec une ou deux tonalités, jamais avec la voix (chapitre *Brouillages et protections*).

**Le rendement** : rapport de la puissance HF fournie à la puissance prise à l'alimentation, même chapitre. Un émetteur qui délivre $\qty{100}{\watt}$ en consommant $\qty{20}{\ampere}$ sous $\qty{13,8}{\volt}$, soit $\qty{276}{\watt}$, a un rendement d'environ $\qty{36}{\percent}$.

**Les claquements de manipulation** : section *L'émetteur de télégraphie*. **Les rayonnements non essentiels** : chapitre *Brouillages et protections*, et leurs niveaux maximaux, chapitre *Réglementation nationale*. Une alimentation mal filtrée y ajoute une modulation d'amplitude au rythme du secteur : la note de télégraphie **ronfle**.

**Le rayonnement du coffret.** [index:Rayonnement du coffret] Un émetteur ne doit rayonner que par son antenne. Or ses étages, oscillateurs et multiplicateurs surtout, rayonnent directement, et la HF s'échappe par tous les câbles qui sortent du boîtier : alimentation, micro, manipulateur. On l'en empêche par un **coffret métallique fermé**, des cloisons de blindage entre étages, et des **traversées filtrées** sur chaque fil qui sort. On le contrôle en émettant **sur une charge non rayonnante** : un récepteur voisin ne doit presque rien entendre.
