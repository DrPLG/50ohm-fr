% Sources : E/oszillatoren, A/oszillator_schaltungen,
% A/oszillator_spannungsstabilitaet, A/oszillator_tcxo_ocxo, A/oszillator_vco
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.

Un **oscillateur** [index:Oscillateur] produit un signal alternatif à partir d'une tension continue. C'est un **amplificateur dont une partie de la sortie revient sur l'entrée**. Il oscille à deux conditions :

* le signal réinjecté arrive **en phase** avec l'entrée (réaction positive) ;
* le **gain de boucle** est au moins égal à 1 : ce qui revient compense ce qui se perd.

Un circuit résonant, ou un quartz, dans la boucle fixe la fréquence : seule celle-là remplit les deux conditions.

<margin>
[picture:760:harec_oscillateur:Oscillateur à réaction capacitive, en collecteur commun]
</margin>

| l: Oscillateur | X: Stabilité et usage |
| **LC** (VFO, Colpitts, Hartley) | accordable en continu ; sa fréquence dérive avec la température et la tension |
| **à quartz** (XO) | très stable, mais sur une seule fréquence |
| **TCXO** | quartz compensé en température |
| **OCXO** | quartz dans une enceinte chauffée à température constante : le plus stable |
| **VCO** | accordé par une tension, au moyen d'une varicap |
[table:harec_types_oscillateurs:Les types d'oscillateurs]

---

**La stabilité.** La fréquence d'un oscillateur LC suit la formule de Thomson : tout ce qui change $L$ ou $C$ la déplace. La **température** dilate les composants ; la **tension d'alimentation** déplace le point de fonctionnement du transistor — un émetteur télégraphique mal alimenté fait entendre un **glissement** de fréquence (*chirp*) au début de chaque signe. On stabilise donc l'alimentation de l'oscillateur par un régulateur, on choisit des condensateurs à faible coefficient de température, on isole thermiquement et l'on **blinde** l'oscillateur.

On prélève le signal au point de plus basse impédance, et l'on fait suivre l'oscillateur d'un **étage tampon** (*buffer*), qui l'isole de la charge : sans lui, tout changement en aval tirerait sa fréquence. Les mesures se font après le tampon.

---

**Le VCO.** [index:VCO] Une **varicap** dans le circuit résonant rend la fréquence commandable par une tension. Plus la tension inverse est élevée, plus la capacité de la varicap est faible, et plus la fréquence **monte**.

<margin>
[picture:752:harec_vco:Oscillateur commandé en tension par une diode à capacité variable]
</margin>

Un oscillateur ne produit jamais une sinusoïde parfaite : il fournit aussi des **harmoniques**, que l'on filtre — ou que l'on exploite, dans un **multiplicateur de fréquence**, pour atteindre une fréquence plus haute à partir d'un quartz.
