% Sources : E/em_feld, N/funkwellen, N/wellenlaenge, E/wellenlaenge_2,
% N/frequenzspektrum (traductions françaises du corpus 50ohm.de, CC BY 4.0),
% condensées. Gammes de fréquences : RR de l'UIT, édition de 2024, numéro 2.1.

Un champ électrique variable crée un champ magnétique variable, qui crée à son tour un champ électrique variable : les deux s'entretiennent et se détachent du conducteur. Ce **champ électromagnétique** [index:Champ électromagnétique] se propage même dans le vide : c'est l'**onde radio**, de même nature que la lumière. Il faut pour la produire un **courant variable** dans une antenne ; un courant continu n'en rayonne pas.

<margin>
[picture:886:harec_onde_em:Propagation de l'onde électromagnétique]
</margin>

Loin de l'antenne, le champ électrique et le champ magnétique sont **perpendiculaires** entre eux, et tous deux perpendiculaires à la **direction de propagation**. La direction du champ électrique donne la **polarisation** de l'onde (chapitre *Antennes et lignes*).

---

Dans le vide, l'onde se propage à la **vitesse de la lumière** [index:Vitesse de la lumière], $c \approx \qty{300000}{\kilo\meter\per\second}$. Pendant une période, elle parcourt une **longueur d'onde** [index:Longueur d'onde] $\lambda$ :

$\lambda = \dfrac{c}{f} \qquad \text{soit, en pratique,} \qquad \lambda[\unit{\meter}] = \dfrac{300}{f[\unit{\mega\hertz}]}$

Plus la fréquence est haute, plus la longueur d'onde est courte. On nomme les bandes d'amateur par leur longueur d'onde arrondie : la bande des $\qty{2}{\meter}$ va de $\num{144}$ à $\qty{146}{\mega\hertz}$.

<tip>
**Méthode — fréquence et longueur d'onde.** $\qty{145,3}{\mega\hertz}$ : $300 \div \num{145,3} \approx \qty{2,06}{\meter}$. $\qty{21}{\mega\hertz}$ : $300 \div 21 \approx \qty{14,3}{\meter}$ — la bande « des $\qty{15}{\meter}$ » porte mal son nom. Une longueur d'onde de $\qty{3}{\centi\meter}$ : $300 \div \num{0,03} = \qty{10000}{\mega\hertz}$, soit $\qty{10}{\giga\hertz}$. Toujours en mètres et en mégahertz.
</tip>

---

Le RR découpe le spectre radioélectrique en **gammes** [index:Gammes de fréquences] de rapport dix, désignées par un symbole anglais et par leur longueur d'onde :

| l: Symbole | l: Fréquences | l: Ondes | X: Bandes d'amateur |
| LF | $\qtyrange{30}{300}{\kilo\hertz}$ | kilométriques | $\qty{2200}{\meter}$ |
| MF | $\qtyrange{300}{3000}{\kilo\hertz}$ | hectométriques | $\qty{630}{\meter}$, $\qty{160}{\meter}$ |
| HF | $\qtyrange{3}{30}{\mega\hertz}$ | décamétriques | $\qty{80}{\meter}$ à $\qty{10}{\meter}$ |
| VHF | $\qtyrange{30}{300}{\mega\hertz}$ | métriques | $\qty{6}{\meter}$, $\qty{2}{\meter}$ |
| UHF | $\qtyrange{300}{3000}{\mega\hertz}$ | décimétriques | $\qty{70}{\centi\meter}$, $\qty{23}{\centi\meter}$ |
| SHF | $\qtyrange{3}{30}{\giga\hertz}$ | centimétriques | $\qty{3}{\centi\meter}$ |
| EHF | $\qtyrange{30}{300}{\giga\hertz}$ | millimétriques | |
[table:harec_gammes_frequences:Les gammes de fréquences du RR]
