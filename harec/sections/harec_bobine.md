% Sources : E/spule_1, A/spule_2 (traductions françaises du corpus 50ohm.de,
% CC BY 4.0), condensées.

Une **bobine** [index:Bobine] est un fil enroulé en spires. Le courant qui la traverse crée un champ magnétique, et toute variation de ce courant y induit une tension qui **s'oppose à la variation** (loi de Lenz). Cette propriété est l'**inductance** [index:Inductance] $L$, mesurée en **henrys** ($\unit{\henry}$) ; en pratique en millihenrys, microhenrys et nanohenrys.

<margin>
[picture:948:harec_bobine_constitution:Constitution d'une bobine cylindrique]
</margin>

Pour une bobine cylindrique longue :

$L = \dfrac{\mu_0 \cdot \mu_\mathrm{r} \cdot N^2 \cdot A}{l}$

avec $N$ le nombre de spires, $A$ la section, $l$ la longueur, $\mu_0 \approx \qty{1,257e-6}{\henry\per\meter}$ la perméabilité du vide et $\mu_\mathrm{r}$ la **perméabilité relative** du noyau. D'où les règles à retenir :

* l'inductance croît comme le **carré** du nombre de spires : deux fois plus de spires, quatre fois plus d'inductance ;
* on l'augmente en **resserrant** les spires (longueur plus courte), en élargissant la section, ou en introduisant un noyau **ferromagnétique** (fer, ferrite), dont la perméabilité relative vaut de quelques dizaines à plusieurs milliers ;
* un noyau en **cuivre ou en aluminium**, au contraire, la **diminue** : le champ y induit des courants qui s'opposent à lui ;
* même un fil droit a une petite inductance, qui compte en VHF et en UHF.

<margin>
[picture:942:harec_symboles_bobines:Symboles des bobines — sans noyau, variable, à noyau de ferrite, à noyau de fer]
</margin>

Pour une bobine sur **tore** de ferrite, le fabricant donne la valeur $A_\mathrm{L}$ [index:Valeur AL], en nanohenrys par spire au carré :

$L = N^2 \cdot A_\mathrm{L}$

<tip>
**Méthode — bobine sur tore.** Un tore de $A_\mathrm{L} = \qty{50}{\nano\henry}$ : 10 spires donnent $100 \times 50 = \qty{5000}{\nano\henry}$, soit $\qty{5}{\micro\henry}$. Pour obtenir $\qty{20}{\micro\henry}$ : $N = \sqrt{20000 \div 50} = \sqrt{400} = 20$ spires.
</tip>

---

**En continu.** À la mise sous tension, la bobine **retarde** l'établissement du courant ; une fois le régime établi, elle n'oppose plus que la faible résistance de son fil. À la coupure, elle cherche à maintenir le courant et produit une **surtension** de sens opposé, parfois de plusieurs centaines de volts : c'est elle qui détruit le transistor qui commande un relais si l'on oublie la diode de roue libre (section *Le transistor bipolaire*).
