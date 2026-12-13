% Sources : E/agc_1, A/agc_2, A/s_meter, N/squelch, A/squelch_2 (traductions
% françaises du corpus 50ohm.de, CC BY 4.0), condensées. Niveaux de S9 en dBm :
% calculés.

**La commande automatique de gain.** [index:CAG] La **CAG** (en anglais *AGC*, *automatic gain control*) garde le volume à peu près constant quand la force du signal reçu varie, par exemple avec l'évanouissement. Sans elle, les signaux forts satureraient la BF, les faibles seraient à peine audibles, et il faudrait toucher sans cesse au volume.

[picture:1055:harec_r_cag:La CAG dans un récepteur superhétérodyne]

Une partie du signal FI est **redressée** par une diode, puis **lissée** par une cellule $RC$ : on obtient une **tension continue** d'autant plus grande que le signal est fort. Cette **tension de régulation** revient vers les amplificateurs HF et FI et **réduit leur gain** quand le signal augmente. C'est une **boucle de régulation fermée**.

<margin>
[picture:142:harec_r_tension_cag:Formation de la tension de CAG]
</margin>

La **constante de temps** de la CAG se règle souvent : **lente** en BLU, pour que le volume ne pompe pas entre les syllabes ; **rapide** en télégraphie, pour qu'un signal fort ne masque pas longtemps un signal faible. Pour certains modes numériques, ou face à un signal très fort, on la coupe et l'on règle le **gain HF** à la main. Ne pas confondre la CAG avec l'**ALC**, sa cousine de l'émetteur (chapitre *Émetteurs*).

---

**Le S-mètre.** [index:S-mètre] Il indique la force du signal à l'entrée du récepteur, souvent à partir de la tension de CAG. Son échelle va de **S1 à S9** ; **un point S vaut** $\qty{6}{\dB}$, soit une tension doublée ou une puissance quadruplée. Au-delà de S9, on lit en décibels : « S9 + $\qty{20}{\dB}$ ».

| l: Repère | l: Ondes décamétriques | l: À partir de $\qty{144}{\mega\hertz}$ |
| S9, tension sur $\qty{50}{\ohm}$ | $\qty{50}{\micro\volt}$ | $\qty{5}{\micro\volt}$ |
| S9, puissance | $\qty{-73}{\dBm}$ | $\qty{-93}{\dBm}$ |
| un point S | $\qty{6}{\dB}$ | $\qty{6}{\dB}$ |
[table:harec_r_s_metre:Étalonnage du S-mètre]

<tip>
**Méthode — points S et décibels.** Un signal passe de S5 à S9 : $4 \times \qty{6}{\dB} = \qty{24}{\dB}$. Un correspondant quadruple sa puissance, de $\qty{100}{\watt}$ à $\qty{400}{\watt}$ : $\qty{6}{\dB}$ de plus, **un seul point S**. Doubler la puissance ne fait gagner que $\qty{3}{\dB}$, un demi-point. « S9 + $\qty{20}{\dB}$ », c'est une tension dix fois plus forte qu'à S9.
</tip>

Les S-mètres ne sont souvent étalonnés qu'autour de S9 ; les petites valeurs sont imprécises. **S0 n'existe pas** : il y a toujours au moins le bruit du récepteur.

---

**Le silencieux.** [index:Silencieux] Sur une fréquence où personne n'émet, on entend du bruit, très fort en FM. Le **silencieux** (*squelch*, SQL) coupe la BF tant que le signal reste sous un **seuil** réglé. Il prélève sa mesure sur la FI (force du signal) ou sur la BF (bruit). On le règle **juste au seuil** où le bruit disparaît : trop bas, on entend le bruit ; trop haut, les signaux faibles sont coupés eux aussi.

<margin>
[picture:737:harec_r_silencieux:Le silencieux coupe le bruit, mais aussi les signaux faibles sous le seuil]
</margin>
