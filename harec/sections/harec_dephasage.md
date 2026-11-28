% Source : A/phase (traduction française du corpus 50ohm.de, CC BY 4.0),
% condensée.

Une sinusoïde naît d'une rotation : une bobine qui tourne dans un champ magnétique, un vecteur qui fait le tour d'un cercle. Un tour complet, une période, correspond à **$\qty{360}{\degree}$**, ou à $2\pi$ radians ; une demi-période à $\qty{180}{\degree}$ ($\pi$), un quart de période à $\qty{90}{\degree}$ ($\pi/2$). On peut donc graduer l'axe du temps en degrés.

<margin>
[picture:878:harec_angle_phase:Angle de phase en degrés, en radians et en fraction de période]
</margin>

Deux signaux de **même fréquence** peuvent être décalés dans le temps : c'est le **déphasage** [index:Déphasage] $\varphi$. On le mesure en degrés, en rapportant le décalage $\Delta t$ entre deux passages par zéro à la période $T$ :

$\varphi = \dfrac{\Delta t}{T} \cdot \qty{360}{\degree}$

Deux signaux sont **en phase** si leurs sommets coïncident ($\qty{0}{\degree}$), **en quadrature** s'ils sont décalés d'un quart de période ($\qty{90}{\degree}$), **en opposition de phase** s'ils le sont d'une demi-période ($\qty{180}{\degree}$) : s'ils ont la même amplitude, leur somme est nulle à chaque instant.

<tip>
**Méthode — lire un déphasage.** À l'oscilloscope, une période occupe 8 divisions et les deux courbes passent par zéro à 1 division d'écart : $\varphi = 1 \div 8 \times 360 = \qty{45}{\degree}$, soit $\pi/4$.
</tip>

Les déphasages naissent dans les circuits qui contiennent des condensateurs et des bobines : le courant y est en avance ou en retard sur la tension (chapitres *Composants* et *Circuits*).
