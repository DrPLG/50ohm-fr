% Sources : N/ssb, E/ssb_2, A/ssb_3 (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées.

Puisque la porteuse ne transmet rien et que les deux bandes latérales portent la même information, il suffit d'émettre **une seule bande latérale**, sans porteuse : c'est la **bande latérale unique** [index:Bande latérale unique] (BLU, en anglais *SSB*, *single sideband*). Selon la bande conservée, on parle de **BLI** (bande latérale inférieure, LSB) ou de **BLS** (bande latérale supérieure, USB).

<margin>
[picture:1056:harec_bandes_laterales:Bandes latérales en AM et en BLU]
</margin>

Toute la puissance de l'émetteur sert à l'information, et la largeur de bande est **divisée par deux** : elle égale celle du signal modulant, environ $\qty{2,7}{\kilo\hertz}$ pour la voix (de $\num{300}$ à $\qty{3000}{\hertz}$). Sans porteuse, l'émetteur ne rayonne presque rien pendant les silences. La puissance d'un émetteur BLU s'exprime en puissance en crête (PEP, chapitre *Brouillages et protections*).

<attention>
**USB n'est pas « inférieure ».** USB signifie *upper sideband*, bande latérale **supérieure**. Par l'usage, on émet en LSB en dessous de $\qty{10}{\mega\hertz}$ et en USB au-dessus.
</attention>

---

En BLU, une fréquence modulante $f_\mathrm{mod}$ ne produit qu'une raie : en $f_\mathrm{p} + f_\mathrm{mod}$ en USB, en $f_\mathrm{p} - f_\mathrm{mod}$ en LSB, où $f_\mathrm{p}$ est la porteuse supprimée, la fréquence affichée par l'émetteur-récepteur.

<tip>
**Méthode — où tombe le signal.** Affichage $\qty{7100}{\kilo\hertz}$, son de $\qty{2}{\kilo\hertz}$ : en LSB, l'émission est sur $\qty{7098}{\kilo\hertz}$ ; en USB, sur $\qty{7102}{\kilo\hertz}$. Près d'une limite de bande, on vérifie de quel côté de l'affichage tombe le signal : réglé sur $\qty{7200}{\kilo\hertz}$, limite haute de la bande, un émetteur en LSB reste dans la bande, en USB il en sort.
</tip>

Un réglage trop fort du gain micro sature les étages et élargit l'émission (*splatter*) ; trop faible, il réduit la puissance émise. On contrôle la linéarité d'un émetteur BLU en le modulant par **deux sons** simultanés : l'enveloppe doit rester régulière, sans sommets aplatis.
