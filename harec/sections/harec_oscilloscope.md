% Sources : E/oszilloskop_1, A/oszilloskop_2 (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées. Mesure du taux de modulation sur
% l'enveloppe (rubrique 7.1) : écrite à neuf, à faire relire (Sylvain F6DBI).

L'**oscilloscope** [index:Oscilloscope] est un voltmètre qui dessine : il montre la tension en fonction du **temps**. L'écran est divisé en carreaux, ou **divisions**. L'axe vertical est gradué en volts par division, l'axe horizontal, la **base de temps**, en secondes par division. Le **déclenchement** (*trigger*) [index:Déclenchement] fait partir chaque tracé au même point du signal : l'image reste immobile.

<tip>
**Méthode — lire un oscilloscope.** Réglages : $\qty{0,5}{\volt}$ et $\qty{50}{\nano\second}$ par division. La sinusoïde occupe 6 divisions de haut et se répète toutes les 5 divisions. Crête à crête : $6 \times \num{0,5} = \qty{3}{\volt}$ ; crête : $\qty{1,5}{\volt}$ ; efficace : $\num{1,5} \div \num{1,414} \approx \qty{1,06}{\volt}$. Période : $5 \times 50 = \qty{250}{\nano\second}$ ; fréquence : $f = 1 / T = \qty{4}{\mega\hertz}$.
</tip>

La durée d'une impulsion se mesure à **mi-hauteur**, parce que ses flancs ne sont jamais parfaitement raides.

<margin>
[picture:1005:harec_m_impulsion:Durée d'une impulsion, mesurée à mi-hauteur]
</margin>

**La sonde.** L'oscilloscope a une résistance d'entrée de $\qty{1}{\mega\ohm}$ en général. Une **sonde** 10:1 [index:Sonde d'oscilloscope] la porte à $\qty{10}{\mega\ohm}$ et charge dix fois moins le circuit, mais elle **divise la tension par dix** : il faut en tenir compte à la lecture.

---

**L'enveloppe.** Branché sur un émetteur, l'oscilloscope montre l'**enveloppe de modulation** : sa hauteur maximale donne la PEP, des sommets aplatis trahissent la saturation (chapitre *Émetteurs*, essai à deux tons). En AM, on y lit le taux de modulation à partir de la plus grande hauteur $A$ et de la plus petite hauteur $B$ :

$m = \dfrac{A - B}{A + B}$

Avec 6 et 2 divisions, $m = (6 - 2) \div (6 + 2) = \num{0,5}$, soit $\qty{50}{\percent}$.

**L'analyseur de spectre** [index:Analyseur de spectre] montre l'amplitude en fonction de la **fréquence** : une raie pour chaque composante, d'ordinaire en décibels. C'est l'appareil des **harmoniques** et des **rayonnements non essentiels**, invisibles à l'oscilloscope quand ils sont faibles. On place un **atténuateur** devant l'entrée, qu'un émetteur détruirait.

| l: Appareil | l: Axe horizontal | l: Usage |
| oscilloscope | temps | forme, crête, enveloppe |
| analyseur de spectre | fréquence | harmoniques, largeur de bande |
[table:harec_m_osc_analyseur:Deux regards sur un même signal]
