% Sources : E/spule_1, A/spule_2, A/skineffekt (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées. Fil de Litz et fil argenté :
% ajoutés, connaissance courante.

En alternatif, la bobine oppose une **réactance inductive** [index:Réactance inductive] $X_L$, en ohms :

$X_L = 2 \pi f L$

Elle est **proportionnelle** à la fréquence : nulle en continu, elle croît avec la fréquence. Une bobine laisse passer le continu et freine la HF : la **self de choc** [index:Self de choc] amène l'alimentation continue à un étage HF tout en empêchant la HF de s'échapper par l'alimentation.

<tip>
**Méthode — réactance d'une bobine.** $\qty{10}{\micro\henry}$ à $\qty{14}{\mega\hertz}$ : $X_L = 2\pi \times \num{14e6} \times \num{10e-6} \approx \qty{880}{\ohm}$. À $\qty{3,5}{\mega\hertz}$, quatre fois moins : $\qty{220}{\ohm}$.
</tip>

Dans une bobine, le **courant est en retard de $\qty{90}{\degree}$** sur la tension. Comme le condensateur, une bobine idéale ne dissipe rien : elle stocke l'énergie dans son champ magnétique et la rend.

---

**Impédance.** [index:Impédance] Résistance et réactance ne s'additionnent pas simplement : leurs effets sont déphasés de $\qty{90}{\degree}$. Elles se combinent comme les côtés d'un triangle rectangle, dont l'hypoténuse est l'**impédance** $Z$ :

$Z = \sqrt{R^2 + X^2} \qquad \text{avec} \qquad X = X_L - X_C$

<margin>
[picture:1067:harec_triangle_impedance:L'impédance, somme géométrique de la résistance et de la réactance]
</margin>

Les réactances de la bobine et du condensateur agissent en sens contraires et peuvent s'annuler : c'est la **résonance**, étudiée au chapitre *Circuits*.

<tip>
**Méthode — impédance.** Une résistance de $\qty{100}{\ohm}$ en série avec une réactance de $\qty{100}{\ohm}$ : $Z = \sqrt{100^2 + 100^2} \approx \qty{141}{\ohm}$, et non $\qty{200}{\ohm}$.
</tip>

---

**Pertes et facteur de qualité.** Une bobine réelle a la résistance de son fil, augmentée en HF par l'**effet de peau** [index:Effet de peau] : à haute fréquence, le courant ne circule plus qu'en surface du conducteur, dont la section utile se réduit. On le combat avec du fil de grand diamètre, du tube, du fil **argenté** ou du fil de **Litz** (multibrin à brins isolés). Le facteur de qualité de la bobine vaut :

$Q = \dfrac{X_L}{R}$

Plus il est grand, moins la bobine a de pertes, et plus le circuit accordé qu'elle forme est sélectif.

**Blindage.** Une bobine rayonne son champ et capte celui des voisines. On la place dans un **pot de blindage** métallique, ou l'on choisit un tore, qui garde ses lignes de champ à l'intérieur.
