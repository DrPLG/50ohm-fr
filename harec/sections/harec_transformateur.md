% Sources : E/uebertrager_1, A/uebertrager_2 (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées.

Un **transformateur** [index:Transformateur] est fait de deux bobines couplées par un noyau magnétique : le **primaire**, qui reçoit la tension, et le **secondaire**, qui la rend. Le courant alternatif du primaire crée un champ variable, qui induit une tension dans le secondaire. Un transformateur ne fonctionne donc **qu'en alternatif** : en continu, son primaire n'est qu'un fil de faible résistance, un court-circuit.

<margin>
[picture:1017:harec_symbole_transformateur:Symbole du transformateur]
</margin>

Le **transformateur parfait** ne perd aucune puissance : ce qu'il reçoit au primaire, il le rend au secondaire. Son **rapport de transformation** $m$ relie les nombres de spires, les tensions, les courants et les impédances :

$m = \dfrac{N_\mathrm{P}}{N_\mathrm{S}} = \dfrac{U_\mathrm{P}}{U_\mathrm{S}} = \dfrac{I_\mathrm{S}}{I_\mathrm{P}} = \sqrt{\dfrac{Z_\mathrm{P}}{Z_\mathrm{S}}}$

* Les **tensions** sont dans le rapport des spires : le côté qui a le plus de spires a la plus haute tension.
* Les **courants** sont dans le rapport **inverse** : le côté basse tension débite le plus fort courant, et demande le fil le plus gros.
* Les **impédances** sont dans le rapport du **carré** des spires.

<tip>
**Méthode — trois calculs de transformateur.** Un primaire de 600 spires sous $\qty{230}{\volt}$ doit donner $\qty{11,5}{\volt}$ : $m = 230 \div \num{11,5} = 20$, il faut $600 \div 20 = 30$ spires au secondaire. Si le secondaire débite $\qty{2}{\ampere}$, le primaire absorbe $2 \div 20 = \qty{0,1}{\ampere}$. Pour adapter $\qty{50}{\ohm}$ à $\qty{2450}{\ohm}$, rapport d'impédances $1:49$, il faut un rapport de spires $1:7$ (chapitre *Antennes et lignes*, alimentation en bout).
</tip>

---

**Les types.** Le **transformateur d'alimentation** abaisse les $\qty{230}{\volt}$ du secteur ; son noyau est en tôles de fer feuilletées, pour limiter les courants induits dans le fer. En haute fréquence, on bobine sur des **tores** ou des noyaux de **ferrite** ou de poudre de fer, qui ont peu de pertes : transformateurs d'**adaptation d'impédance**, symétriseurs, transformateurs à large bande. Un **autotransformateur** n'a qu'un enroulement, avec une prise intermédiaire : il n'isole pas le secondaire du primaire.

Un transformateur réel a des pertes : résistance des enroulements (pertes « cuivre »), échauffement du noyau (pertes « fer »), flux de fuite. Son rendement, élevé, n'atteint jamais $\qty{100}{\percent}$.
