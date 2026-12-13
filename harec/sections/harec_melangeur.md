% Sources : E/mischer, A/mischer_2 (traductions françaises du corpus 50ohm.de,
% CC BY 4.0), condensées.

Le **mélangeur** [index:Mélangeur] transpose une fréquence, ou une bande de fréquences, vers le haut ou vers le bas. Il **multiplie** deux signaux : le signal d'entrée $f_\mathrm{e}$ et celui d'un oscillateur $f_\mathrm{o}$. Sur un synoptique, il se dessine par un cercle ou un carré portant une croix, rappel de cette multiplication.

<margin>
[picture:903:harec_r_melangeur:Le mélangeur et ses deux produits]
</margin>

Multiplier deux sinusoïdes donne leur **somme** et leur **différence** :

$\sin(f_1) \cdot \sin(f_2) = \frac{1}{2}\left(\cos(f_1 - f_2) - \cos(f_1 + f_2)\right)$

À la sortie, on trouve donc deux **produits de mélange** :

$f_\mathrm{e} + f_\mathrm{o} \qquad \text{et} \qquad \left| f_\mathrm{e} - f_\mathrm{o} \right|$

La valeur absolue rend positive une différence négative. Un filtre placé derrière le mélangeur ne garde que le produit voulu.

<tip>
**Méthode — produits d'un mélangeur.** Un signal de $\qty{21}{\mega\hertz}$ mélangé à un oscillateur de $\qty{31,7}{\mega\hertz}$ donne $21 + \num{31,7} = \qty{52,7}{\mega\hertz}$ et $\left| 21 - \num{31,7} \right| = \qty{10,7}{\mega\hertz}$. Si la FI est de $\qty{10,7}{\mega\hertz}$, c'est la différence qu'on garde.
</tip>

---

**Il faut un élément non linéaire.** Un circuit **linéaire**, une résistance par exemple, peut amplifier, atténuer ou additionner des signaux : il ne crée **aucune fréquence nouvelle**. Pour mélanger, il faut un composant **non linéaire**, diode ou transistor, ou un montage où le signal de l'oscillateur **commute** le signal d'entrée, l'allume et l'éteint ou inverse sa polarité.

Un mélangeur réel produit aussi des **produits d'ordre supérieur**, comme $2 f_\mathrm{e} \pm f_\mathrm{o}$, et laisse fuir une partie des deux signaux d'entrée. Les filtres doivent les éliminer, et l'étage doit être **bien blindé** : ses produits parasites ne doivent ni gagner d'autres étages ni rayonner.

**Le mélangeur équilibré en anneau.** [index:Mélangeur en anneau] Quatre diodes montées **en anneau**, la cathode de chacune reliée à l'anode de la suivante, entre deux transformateurs. L'oscillateur local rend conductrices, à chaque alternance, deux diodes opposées : l'anneau inverse la polarité du signal d'entrée au rythme de l'oscillateur. Grâce à sa symétrie, il **supprime les deux signaux d'entrée** à sa sortie, ce que ne font pas les mélangeurs dissymétriques à une ou deux diodes. L'oscillateur doit y être nettement plus fort que le signal. On l'appelle aussi **modulateur en anneau** : c'est lui qui produit la BLU à l'émission (chapitre *Émetteurs*).

<margin>
[picture:805:harec_r_anneau:Mélangeur équilibré en anneau]
</margin>

<tip>
**Attention — anneau ou pont redresseur ?** Les deux schémas comptent quatre diodes. Dans l'**anneau**, les diodes se suivent toutes dans le même sens, cathode contre anode. Dans le **pont redresseur**, deux cathodes sont reliées ensemble, et deux anodes ensemble.
</tip>
