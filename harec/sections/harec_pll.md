% Sources : A/oszillator_pll, A/demodulator (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées.

La **boucle à verrouillage de phase** [index:PLL] (PLL, *phase locked loop*) associe la souplesse d'un VCO à la stabilité d'un quartz. Elle compte trois éléments, plus un quatrième en option :

* un **comparateur de phase** [index:Comparateur de phase], qui compare le signal du VCO à celui d'un **oscillateur de référence** à quartz, et délivre une tension selon leur écart de phase ;
* un **filtre passe-bas**, qui lisse cette tension ;
* le **VCO**, que cette tension commande ;
* un **diviseur de fréquence** par $n$, entre le VCO et le comparateur.

<margin>
[picture:45:harec_pll_schema:Boucle à verrouillage de phase avec diviseur de fréquence]
</margin>

Si le VCO dérive, l'écart de phase change, la tension de commande le corrige : la boucle **verrouille** le VCO. Avec un diviseur, c'est la fréquence du VCO divisée par $n$ qui est égale à la référence :

$f_\mathrm{sortie} = n \cdot f_\mathrm{ref}$

<tip>
**Méthode — fréquence d'une PLL.** Référence de $\qty{10}{\mega\hertz}$, diviseur par 100 : le VCO est verrouillé sur $\qty{1}{\giga\hertz}$. Avec une référence de $\qty{12,5}{\kilo\hertz}$, chaque pas du diviseur déplace la sortie de $\qty{12,5}{\kilo\hertz}$ : c'est le **pas de canal** d'un émetteur-récepteur VHF.
</tip>

En changeant $n$, un microprocesseur choisit la fréquence : c'est le **synthétiseur de fréquence** des émetteurs-récepteurs modernes, aussi stable que son quartz de référence. La même boucle, verrouillée sur un signal FM reçu, le démodule : sa tension de commande reproduit la modulation.
