% Sources : N/sinusschwingung, A/nicht_sinus_signale (traductions françaises
% du corpus 50ohm.de, CC BY 4.0), condensées.

La parole, la musique, les signaux numériques ne sont pas des sinusoïdes. On rencontre aussi des signaux **carrés** (rectangulaires), **triangulaires** et **en dents de scie**. Tout signal périodique, quelle que soit sa forme, est pourtant une **somme de sinusoïdes** :

* la **fondamentale** [index:Fondamentale], de même fréquence $f_0$ que le signal ;
* des **harmoniques** [index:Harmonique], de fréquences multiples entières de la fondamentale : $2 f_0$, $3 f_0$, $4 f_0$…
* éventuellement une **composante continue**, la valeur moyenne du signal, qui le décale au-dessus ou au-dessous de zéro.

<margin>
[picture:505:harec_signal_carre:Signal carré]
</margin>

L'harmonique de rang $N$ a pour fréquence $f_N = N \cdot f_0$. Attention au vocabulaire : la fondamentale est l'**harmonique 1** ; l'harmonique 2, au double de la fréquence, est aussi appelée **premier harmonique supérieur**.

| l: Fréquence | l: Harmonique | l: Harmonique supérieur |
| $f_0$ | 1 (fondamentale) | — |
| $2 f_0$ | 2 | 1er |
| $3 f_0$ | 3 | 2e |
| $4 f_0$ | 4 | 3e |
[table:harec_harmoniques:Harmoniques et harmoniques supérieurs]

Un signal **carré** symétrique ne contient que des harmoniques de **rang impair** (3, 5, 7…) ; un signal en **dents de scie** contient tous les rangs. Plus la forme s'éloigne de la sinusoïde, plus ses harmoniques sont forts. Un amplificateur saturé, qui écrête les sommets, rapproche la sinusoïde du carré et produit des harmoniques : c'est l'une des sources des émissions non désirées (chapitre *Brouillages et protections*).

<tip>
**Méthode — fréquence d'un harmonique.** Un émetteur sur $\qty{7,1}{\mega\hertz}$ : son harmonique 3 tombe sur $\qty{21,3}{\mega\hertz}$, en plein dans la bande des $\qty{15}{\meter}$, et son deuxième harmonique supérieur aussi, puisque c'est le même.
</tip>

L'oscilloscope montre la forme du signal dans le temps ; l'**analyseur de spectre** [index:Analyseur de spectre] montre ses composantes, chacune à sa fréquence. Un signal qui paraît sinusoïdal à l'oscilloscope peut contenir des harmoniques que seul l'analyseur révèle.
