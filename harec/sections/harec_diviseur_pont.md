% Sources : E/spannungsteiler_1, A/spannungsteiler_2, A/brueckenschaltung
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.

Deux résistances en série forment un **diviseur de tension** [index:Diviseur de tension] : la tension se partage dans le rapport des résistances.

<margin>
[picture:819:harec_diviseur_tension:Diviseur de tension]
</margin>

$\dfrac{U_1}{U_2} = \dfrac{R_1}{R_2} \qquad U_2 = U \cdot \dfrac{R_2}{R_1 + R_2}$

Ces formules valent pour un diviseur **à vide**, dont on ne prélève aucun courant. On le trouve partout : polarisation de la base d'un transistor, atténuateur, réglage de volume.

**Le diviseur chargé.** Si l'on branche une charge $R_\mathrm{L}$ sur $R_2$, elle se met en parallèle avec $R_2$ : la résistance du bas diminue, la tension de sortie **baisse**, et le courant dans $R_1$ augmente. Pour que la charge dérange peu le diviseur, on fait passer dans celui-ci un courant nettement plus grand que celui de la charge.

<tip>
**Méthode — diviseur chargé.** $\qty{12}{\volt}$ sur deux résistances de $\qty{1}{\kilo\ohm}$ : $\qty{6}{\volt}$ à vide. Chargé par $\qty{1}{\kilo\ohm}$, le bas devient $\qty{500}{\ohm}$, et la sortie tombe à $12 \times 500 \div 1500 = \qty{4}{\volt}$ ; le courant dans $R_1$ passe de $6$ à $\qty{8}{\milli\ampere}$.
</tip>

---

**Le pont.** [index:Pont de Wheatstone] Deux diviseurs en parallèle forment un **pont**. On mesure la tension entre leurs points milieux. Le pont est **équilibré** — tension nulle, aucun courant dans la diagonale — quand les deux diviseurs ont le même rapport :

$\dfrac{R_1}{R_2} = \dfrac{R_3}{R_4}$

<margin>
[picture:343:harec_pont:Montage en pont à quatre résistances]
</margin>

C'est le principe du **pont de Wheatstone** : on règle une résistance étalonnée jusqu'à l'équilibre, puis on calcule la résistance inconnue. Le même principe, avec des impédances, sert aux ponts de mesure en HF et aux ROS-mètres à pont.
