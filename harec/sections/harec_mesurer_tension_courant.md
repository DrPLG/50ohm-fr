% Sources : N/spannungsmessung, N/strommessung, E/strom_spannung_messung_2,
% A/strom_spannung_messung_3 (traductions françaises du corpus 50ohm.de,
% CC BY 4.0), condensées. Mesure d'une résistance et position du voltmètre
% (rubrique 7.1) : ajoutées, à faire relire (Sylvain F6DBI).

**La tension** se mesure **entre deux points** : le **voltmètre** [index:Voltmètre] se branche **en parallèle** sur le composant, sans rien couper. **Le courant** se mesure **à travers** un conducteur : on coupe le circuit et l'on intercale l'**ampèremètre** [index:Ampèremètre] **en série**.

<margin>
[picture:238:harec_m_volt_ampere:Mesure simultanée du courant et de la tension]
</margin>

L'appareil ne doit pas changer ce qu'il mesure :

* un voltmètre a une résistance interne **très grande**, pour ne presque rien dériver ;
* un ampèremètre a une résistance **très petite**, pour ne provoquer presque aucune chute de tension.

<attention>
**Jamais d'ampèremètre en parallèle.** Branché directement sur une pile ou une alimentation, il la met en court-circuit : au mieux, son fusible saute.
</attention>

En **courant continu**, on respecte la polarité. En **courant alternatif**, l'appareil affiche une valeur **efficace** (chapitre *Électricité, électromagnétisme et radioélectricité*). On commence toujours par le **plus grand calibre**, puis on descend.

---

**La résistance** se mesure de deux façons.

* **À l'ohmmètre** [index:Ohmmètre] : sa pile interne fait passer un petit courant dans le composant. Le circuit doit être **hors tension**, condensateurs déchargés, et le composant débranché d'un côté au moins ; sinon on mesure aussi ce qui est en parallèle avec lui.
* **Par la loi d'Ohm**, avec un voltmètre et un ampèremètre : $R = U / I$. Sur la figure, l'ampèremètre indique bien le courant de $R$, mais le voltmètre mesure la tension de $R$ **plus** celle de l'ampèremètre : ce montage convient aux **grandes** résistances. Pour une **petite** résistance, on branche le voltmètre directement à ses bornes.

Le **pont de Wheatstone** (chapitre *Circuits*) est plus précis, parce qu'il compare à une résistance étalon au lieu de lire deux appareils.

**La puissance** en continu se déduit de la même double mesure : $P = U \cdot I$. Pour connaître la consommation d'un seul appareil, l'ampèremètre se place dans le fil qui n'alimente que lui.
