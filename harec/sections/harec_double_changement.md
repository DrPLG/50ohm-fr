% Sources : A/doppelueberlagerungsempfaenger_doppelsuper (traduction française
% du corpus 50ohm.de, CC BY 4.0), condensée. Première FI au-dessus de 30 MHz
% (valeurs usuelles) : ajouté.

Le **double superhétérodyne** [index:Double changement de fréquence] change deux fois de fréquence :

* une **première FI élevée** met la fréquence image très loin de la fréquence reçue : le filtre d'entrée l'élimine sans peine ;
* une **seconde FI basse** porte les filtres étroits, aux flancs raides, qui donnent la sélectivité.

[picture:810:harec_r_double_super:Double superhétérodyne et sa CAG]

La première FI doit aussi être **loin** des fréquences reçues, pour qu'un signal sur la FI elle-même ne passe pas directement de l'antenne aux étages FI. Les récepteurs décamétriques modernes la placent **au-dessus** de la plus haute fréquence reçue, souvent entre $\qty{45}{\mega\hertz}$ et $\qty{70}{\mega\hertz}$ : c'est le **changement de fréquence vers le haut**.

De l'antenne au haut-parleur :

1. partie HF avec **présélection** ;
2. **premier mélangeur** et VFO, qui forment la première FI ;
3. premier amplificateur FI et son **filtre de tête** (*roofing filter*) ;
4. **deuxième mélangeur** et oscillateur à quartz fixe, qui forment la seconde FI ;
5. second amplificateur FI et son filtre, choisi selon le mode, souvent commutable ;
6. **détecteur** — détecteur de produit et BFO en BLU et en télégraphie — qui fournit aussi la tension de **CAG** ;
7. amplificateur BF, haut-parleur ou casque.

Le **filtre de tête** [index:Filtre de tête] (*roofing filter*), placé juste après le premier mélangeur, est aussi étroit que le permet le mode le plus large qu'on veut recevoir. Il arrête dès la première FI les signaux forts voisins, qui sinon satureraient les étages suivants : il améliore la **tenue aux signaux forts**. Un **triple** changement de fréquence ajoute une troisième FI, plus basse encore, pour un traitement particulier (filtre *notch*, démodulation).

---

**Calculer les oscillateurs.** Pour chaque mélangeur, l'oscillateur peut être au-dessus ou au-dessous de sa fréquence d'entrée : il y a donc **deux solutions** à chaque étage.

$f_\mathrm{o} = f_\mathrm{entree} + f_\mathrm{sortie} \qquad \text{ou} \qquad f_\mathrm{o} = f_\mathrm{entree} - f_\mathrm{sortie}$

<tip>
**Méthode — double changement de fréquence.** Réception sur $\qty{14,200}{\mega\hertz}$, première FI $\qty{45}{\mega\hertz}$, seconde FI $\qty{455}{\kilo\hertz}$.
* Premier oscillateur, au-dessus : $\num{14,2} + 45 = \qty{59,2}{\mega\hertz}$ (au-dessous, $\num{14,2} - 45$ serait négatif : une seule solution ici).
* Second oscillateur : $45 + \num{0,455} = \qty{45,455}{\mega\hertz}$ ou $45 - \num{0,455} = \qty{44,545}{\mega\hertz}$.
* Image du premier changement : $\num{14,2} + 2 \times 45 = \qty{104,2}{\mega\hertz}$, très loin des ondes courtes. Un passe-bas d'entrée à $\qty{30}{\mega\hertz}$ l'élimine.
</tip>
