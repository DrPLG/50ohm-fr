% Sources : A/spannungsstabilisierung, E/schaltnetzteil_1, A/schaltnetzteil_2
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.

La tension redressée et filtrée varie avec le secteur et avec la charge. Un **régulateur** [index:Régulateur de tension] la maintient constante. Trois solutions, de la plus simple à la plus performante :

* la **diode Zener** avec sa résistance série : la Zener absorbe l'excédent de courant et fixe la tension à $U_\mathrm{Z}$. Simple, mais elle gaspille de l'énergie et ne convient qu'aux faibles courants ;
* le **régulateur linéaire** : un transistor en série, commandé par une tension de référence, absorbe la différence entre l'entrée et la sortie ;
* le **régulateur intégré** à trois broches (entrée, masse, sortie), qui réunit référence, transistor et protections ; il fixe une tension standard, $\qty{5}{\volt}$, $\qty{12}{\volt}$… Il demande une tension d'entrée supérieure de quelques volts à la sortie.

<margin>
[picture:323:harec_stabilisation_zener:Stabilisation de tension par diode Zener]
</margin>

Un régulateur linéaire dissipe en chaleur la différence de tension multipliée par le courant : $P = (U_\mathrm{e} - U_\mathrm{s}) \cdot I$. Il lui faut un radiateur.

<tip>
**Méthode — chaleur d'un régulateur linéaire.** Entrée $\qty{18}{\volt}$, sortie $\qty{13,8}{\volt}$, courant $\qty{10}{\ampere}$ : le régulateur dissipe $(18 - \num{13,8}) \times 10 = \qty{42}{\watt}$, et son rendement n'est que de $\num{13,8} \div 18 \approx \qty{77}{\percent}$.
</tip>

---

L'**alimentation à découpage** [index:Alimentation à découpage] redresse directement le secteur, puis découpe cette tension continue à haute fréquence, des dizaines à des centaines de kilohertz, par un transistor qui commute. Un petit transformateur à noyau de ferrite isole la sortie du secteur et abaisse la tension, qui est de nouveau redressée et filtrée. On régule en faisant varier le rapport entre les durées de conduction et de blocage du transistor.

| l: | l: Alimentation linéaire | l: Alimentation à découpage |
| rendement | moyen | élevé |
| masse, volume | lourde (transformateur $\qty{50}{\hertz}$) | légère, compacte |
| perturbations HF | très faibles | **à surveiller** : la commutation rayonne |
[table:harec_lineaire_decoupage:Alimentation linéaire et à découpage]

Une alimentation à découpage mal filtrée produit des parasites sur toutes les bandes HF : on la choisit conforme aux normes de compatibilité électromagnétique, et l'on ajoute au besoin des ferrites sur ses câbles.
