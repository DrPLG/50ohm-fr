% Sources : E/transistor_1, A/transistor_2 (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées.

Le **transistor bipolaire** [index:Transistor bipolaire] est un empilement de trois zones dopées, **NPN** ou **PNP**. Ses trois bornes sont l'**émetteur** (E), la **base** (B) et le **collecteur** (C). Sur le symbole, la flèche est sur l'émetteur : elle **sort** de la base pour le NPN, elle y **entre** pour le PNP.

<margin>
[picture:864:harec_symboles_npn_pnp:Symboles des transistors NPN et PNP]
</margin>

Pour qu'un transistor NPN conduise, sa jonction base-émetteur doit être polarisée en sens direct, la base environ $\qty{0,6}{\volt}$ plus positive que l'émetteur (silicium), et sa jonction base-collecteur en sens inverse. Pour un PNP, toutes les polarités sont inversées.

Un **petit courant de base** commande alors un **courant de collecteur** beaucoup plus grand. Leur rapport est le **gain en courant** [index:Gain en courant] $B$ (on écrit aussi $\beta$ ou $h_\mathrm{FE}$), de 50 à plusieurs centaines selon le transistor :

$B = \dfrac{I_\mathrm{C}}{I_\mathrm{B}} \qquad I_\mathrm{E} = I_\mathrm{C} + I_\mathrm{B}$

<margin>
[picture:863:harec_courants_npn:Courants et tensions d'un transistor NPN]
</margin>

<tip>
**Méthode — courants d'un transistor.** Un transistor de gain 200 doit conduire $\qty{2}{\milli\ampere}$ de collecteur : il lui faut $2 \div 200 = \qty{0,01}{\milli\ampere}$, soit $\qty{10}{\micro\ampere}$ de base. Le courant d'émetteur vaut $\num{2,01}$ milliampères, pratiquement le courant de collecteur.
</tip>

---

**Polariser le transistor.** Pour amplifier un signal sans le déformer, on fixe un **point de fonctionnement** par des résistances. Le gain réel d'un transistor varie beaucoup d'un exemplaire à l'autre et avec la température : on fixe donc la tension de base par un **pont diviseur**, dont le courant vaut une dizaine de fois le courant de base, et l'on place une **résistance d'émetteur**. Si le courant de collecteur augmente, la tension aux bornes de cette résistance monte, la tension base-émetteur diminue, et le transistor conduit moins : cette **contre-réaction** stabilise le point de fonctionnement.

**En commutation.** Le transistor sert aussi d'**interrupteur** : bloqué (pas de courant de base) ou saturé (courant de base suffisant). Pour commander une bobine, un relais par exemple, on place une **diode de roue libre** en parallèle sur la bobine, montée en inverse : à la coupure, elle écoule la surtension induite, qui détruirait sinon le transistor.

<margin>
[picture:426:harec_relais_roue_libre:Relais commandé par un transistor NPN, avec sa diode de roue libre]
</margin>
