% Sources : E/transistor_1, A/transistor_2, A/emitterschaltung (tableau des
% montages) (traductions françaises du corpus 50ohm.de, CC BY 4.0),
% condensées. Montage base commune : ajouté, connaissance courante.

Le **transistor à effet de champ** [index:Transistor à effet de champ] (TEC, en anglais *FET*) commande le courant dans un **canal** par un champ électrique. Ses bornes sont la **source**, le **drain** et la **grille** (en anglais *gate*). La tension grille-source règle le courant drain-source, et **aucun courant ne circule dans la grille** : le FET est commandé en **tension**, sans rien prélever sur le signal. Son impédance d'entrée est très élevée.

On distingue :

* le **JFET** (FET à jonction), dont la grille est une jonction PN polarisée en inverse ;
* le **MOSFET**, dont la grille est isolée du canal par une mince couche d'oxyde ; elle forme avec lui un condensateur, sensible aux décharges électrostatiques ;
* le canal **N** ou **P**, selon les porteurs du courant ;
* le FET à **déplétion** (normalement passant, il conduit sans tension de grille) et à **enrichissement** (normalement bloqué).

<margin>
[picture:1075:harec_symboles_fet:Les différents FET et leurs symboles]
</margin>

Les MOSFET de puissance équipent les amplificateurs et les alimentations à découpage. Passant, le canal se comporte comme une faible résistance $R_\mathrm{DSon}$, qui dissipe $P = R_\mathrm{DSon} \cdot I^2$ : $\qty{4}{\milli\ohm}$ traversés par $\qty{25}{\ampere}$ chauffent de $\num{0,004} \times 625 = \qty{2,5}{\watt}$.

---

**Les trois montages.** Un transistor a trois bornes : l'une est commune à l'entrée et à la sortie. Le choix de cette borne donne trois montages aux propriétés très différentes, détaillés au chapitre *Circuits*.

| l: Montage | l: Gain en tension | l: Entrée | l: Sortie | l: Déphasage |
| émetteur commun | élevé | moyenne | élevée | $\qty{180}{\degree}$ |
| collecteur commun | un peu moins de 1 | élevée | faible | $\qty{0}{\degree}$ |
| base commune | élevé | faible | élevée | $\qty{0}{\degree}$ |
[table:harec_trois_montages:Les trois montages du transistor bipolaire — gain et impédances]

Le montage **émetteur commun** amplifie et inverse le signal. Le **collecteur commun**, ou émetteur suiveur, n'amplifie pas la tension mais adapte une haute impédance à une basse. La **base commune** se prête aux étages HF. Avec un FET, les montages équivalents s'appellent **source commune**, **drain commun** et **grille commune**.
