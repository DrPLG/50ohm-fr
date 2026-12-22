% Rubrique 7.2 : le corpus 50ohm.de ne traite ni le galvanomètre, ni le
% shunt, ni la résistance additionnelle. Section écrite à neuf, à faire
% relire (Sylvain F6DBI). Le multimètre reprend N/spannungsmessung et
% N/strommessung (CC BY 4.0).

Le **galvanomètre à cadre mobile** [index:Galvanomètre] est l'âme des appareils à aiguille. Une bobine légère tourne entre les pôles d'un aimant ; le courant qui la traverse la fait dévier contre un ressort, et la déviation est **proportionnelle au courant**. Il est défini par deux valeurs : son courant de **pleine déviation** $I_\mathrm{g}$, souvent de $\qty{50}{\micro\ampere}$ à $\qty{1}{\milli\ampere}$, et sa résistance $R_\mathrm{g}$.

Il ne connaît que le **courant continu** : en alternatif, l'aiguille ne peut pas suivre et reste à zéro. On place donc devant lui un **redresseur** à diodes.

**En faire un voltmètre.** Une **résistance additionnelle** [index:Résistance additionnelle], **en série**, limite le courant à $I_\mathrm{g}$ pour la tension du calibre :

$R_\mathrm{s} = \dfrac{U}{I_\mathrm{g}} - R_\mathrm{g}$

**En faire un ampèremètre.** Une résistance très petite, le **shunt** [index:Shunt], **en parallèle**, dérive le courant en trop :

$R_\mathrm{sh} = \dfrac{R_\mathrm{g} \cdot I_\mathrm{g}}{I - I_\mathrm{g}}$

<tip>
**Méthode — changer de calibre.** Un galvanomètre de $\qty{100}{\micro\ampere}$ et $\qty{1}{\kilo\ohm}$ a $\qty{0,1}{\volt}$ à ses bornes en pleine déviation. *Calibre* $\qty{10}{\volt}$ : la résistance totale doit valoir $10 \div \num{0,0001} = \qty{100}{\kilo\ohm}$, donc $R_\mathrm{s} = 100 - 1 = \qty{99}{\kilo\ohm}$. *Calibre* $\qty{100}{\milli\ampere}$ : le shunt laisse passer $\qty{99,9}{\milli\ampere}$ sous $\qty{0,1}{\volt}$, donc $R_\mathrm{sh} = \num{0,1} \div \num{0,0999} \approx \qty{1}{\ohm}$.
</tip>

---

**Le multimètre** [index:Multimètre] réunit voltmètre, ampèremètre et ohmmètre, avec un commutateur de calibres.

* **À aiguille**, c'est un galvanomètre, ses shunts et ses résistances additionnelles. Sa résistance interne en voltmètre dépend du calibre et se donne en **ohms par volt** : à $\qty{20}{\kilo\ohm}$ par volt, le calibre $\qty{10}{\volt}$ présente $\qty{200}{\kilo\ohm}$. Il montre bien une tension qui varie.
* **Numérique**, il convertit la tension en nombre. Sa résistance interne en voltmètre est en général de $\qty{10}{\mega\ohm}$, quel que soit le calibre.

Le cordon noir va à la borne **COM**, le rouge à la borne V ou A selon la mesure. Oublier le cordon rouge sur la borne A et mesurer une tension revient au court-circuit décrit plus haut.

En alternatif, un multimètre simple n'est juste que pour une **sinusoïde** et pour des **basses fréquences**, quelques centaines de hertz ou quelques kilohertz selon les modèles. Il ne mesure **pas** directement la HF : il lui faut une sonde (section *Mesurer la puissance d'un émetteur*).
