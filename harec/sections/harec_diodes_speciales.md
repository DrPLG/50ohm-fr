% Sources : N/halbleiter, E/diode_1, A/diode_2 (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées.

**La diode Zener.** [index:Diode Zener] Polarisée en sens **inverse**, elle claque à une tension précise, sa **tension Zener** $U_\mathrm{Z}$, sans être détruite tant que le courant reste limité par une résistance. La tension à ses bornes reste alors presque constante, quel que soit le courant : elle sert à **stabiliser** une tension. Son symbole est celui d'une diode dont le trait de cathode porte un petit crochet.

<margin>
[picture:862:harec_caracteristique_zener:Caractéristique d'une diode Zener]
</margin>

**La diode électroluminescente.** [index:Diode électroluminescente] La DEL (en anglais *LED*) émet de la lumière quand elle conduit en sens direct ; la couleur dépend du matériau, et son seuil est plus élevé que celui d'une diode au silicium, de $\num{1,5}$ à $\qty{3}{\volt}$ environ. On limite toujours son courant par une résistance série :

$R = \dfrac{U - U_\mathrm{seuil}}{I}$

<tip>
**Méthode — résistance d'une DEL.** Une DEL de seuil $\qty{2}{\volt}$, alimentée sous $\qty{12}{\volt}$, doit recevoir $\qty{20}{\milli\ampere}$ : $R = (12 - 2) \div \num{0,02} = \qty{500}{\ohm}$. On prend la valeur normalisée voisine, $\qty{470}{\ohm}$ ou $\qty{560}{\ohm}$.
</tip>

**La diode à capacité variable.** [index:Varicap] La **varicap** est polarisée en sens inverse, sans courant. Sa zone vide de porteurs se comporte comme le diélectrique d'un condensateur : plus la tension inverse est **forte**, plus cette zone s'élargit et plus la **capacité diminue**. On accorde ainsi un circuit par une tension : oscillateur commandé en tension, modulation de fréquence.

<margin>
[picture:1068:harec_symbole_varicap:Symbole de la diode à capacité variable]
</margin>

**Photodiode et optocoupleur.** La **photodiode** produit un courant quand elle est éclairée. L'**optocoupleur** [index:Optocoupleur] réunit dans un même boîtier une DEL et une photodiode (ou un phototransistor) : le signal passe par la lumière, et les deux circuits restent **isolés électriquement**. On s'en sert pour commander un émetteur depuis un ordinateur sans créer de boucle de masse, source de ronflement.

<margin>
[picture:1070:harec_symbole_optocoupleur:Symbole de l'optocoupleur]
</margin>
