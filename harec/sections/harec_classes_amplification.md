% Sources : A/verstaerker_klasse, A/verstaerker_wirkungsgrad (traductions
% françaises du corpus 50ohm.de, CC BY 4.0), condensées. Dessin 1091
% (push-pull) écarté : étiquettes allemandes « A » et « E ».

Selon la **polarisation** du transistor, c'est-à-dire son point de repos, il conduit pendant tout ou partie de la période du signal. On le mesure par l'**angle de conduction** $\Theta$, et l'on en tire les **classes d'amplification** [index:Classe d'amplification].

<margin>
[picture:1087:harec_classe_a:Courant de collecteur en classe A]
[picture:1089:harec_classe_b:Courant de collecteur en classe B]
[picture:1090:harec_classe_c:Courant de collecteur en classe C]
</margin>

| c: Classe | l: Angle de conduction | l: Rendement | l: Linéarité |
| A | $\qty{360}{\degree}$ | de l'ordre de $\qty{40}{\percent}$ | excellente |
| AB | entre $\num{180}$ et $\qty{360}{\degree}$ | $\qtyrange{50}{80}{\percent}$ | bonne |
| B | $\qty{180}{\degree}$ | jusqu'à $\qty{78}{\percent}$ | en push-pull |
| C | moins de $\qty{180}{\degree}$ | $\qtyrange{80}{87}{\percent}$ | nulle |
[table:harec_classes:Les classes d'amplification]

La classe A sert aux préamplificateurs et aux petits étages ; la classe AB, aux amplificateurs de puissance BLU ; la classe C, à la FM, à la télégraphie et aux multiplicateurs de fréquence.

* La **classe A** reproduit fidèlement le signal mais chauffe, même sans signal, car son courant de repos circule en permanence.
* En **classe B**, un transistor ne reproduit qu'une alternance. Deux transistors montés en **push-pull** (montage symétrique) amplifient chacun la sienne et reconstituent le signal ; un petit courant de repos, en **classe AB**, efface la distorsion de raccordement.
* La **classe C** déforme beaucoup le signal : elle ne convient qu'aux signaux d'**amplitude constante** (FM, télégraphie), et demande un **circuit accordé** en sortie, qui reconstitue la sinusoïde et élimine les harmoniques.

<attention>
**AM et BLU demandent un amplificateur linéaire** : classe A ou AB. Un amplificateur en classe C déformerait leur enveloppe, et l'émission déborderait largement de sa bande.
</attention>

<tip>
**Méthode — rendement et chaleur.** Un amplificateur de classe AB alimenté sous $\qty{13,8}{\volt}$ et $\qty{18}{\ampere}$ absorbe $\qty{248}{\watt}$ ; s'il rend $\qty{125}{\watt}$ HF, son rendement est d'environ $\qty{50}{\percent}$, et il dissipe $\qty{123}{\watt}$ en chaleur.
</tip>
