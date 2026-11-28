% Sources : E/spitze_effektiv_wert, A/wechselstrom_leistung (traductions
% françaises du corpus 50ohm.de, CC BY 4.0), condensées. Valeur moyenne
% d'une alternance : ajoutée, programme 1.6.

Une tension sinusoïdale change sans cesse de valeur. On la caractérise par quatre valeurs :

* la **valeur de crête** $\hat{U}$ [index:Valeur de crête], ou amplitude : c'est elle que doit supporter un condensateur, dont la tension de service ne doit jamais être dépassée ;
* la **valeur crête à crête** $U_\mathrm{ss}$ : l'écart entre le sommet positif et le sommet négatif, $U_\mathrm{ss} = 2 \hat{U}$ (on écrit aussi $U_\mathrm{cc}$) ;
* la **valeur efficace** $U_\mathrm{eff}$ [index:Valeur efficace] : la tension continue qui chaufferait autant la même résistance ;
* la **valeur moyenne** [index:Valeur moyenne] : nulle sur une période entière, les deux alternances se compensant ; sur une seule alternance, elle vaut $2\hat{U}/\pi \approx \num{0,64}\,\hat{U}$.

<margin>
[picture:834:harec_valeurs_sinus:Valeur de crête, valeur crête à crête et valeur efficace d'une tension sinusoïdale]
</margin>

Pour une sinusoïde, et pour elle seule :

$U_\mathrm{eff} = \dfrac{\hat{U}}{\sqrt{2}} \approx \num{0,707}\,\hat{U} \qquad \hat{U} = U_\mathrm{eff} \cdot \sqrt{2} \approx \num{1,414}\,U_\mathrm{eff}$

Une tension alternative donnée sans précision est une valeur **efficace** : les $\qty{230}{\volt}$ du secteur sont efficaces, et la crête atteint $230 \times \num{1,414} \approx \qty{325}{\volt}$, soit $\qty{650}{\volt}$ crête à crête. Les mêmes relations valent pour les courants.

---

**Puissance en alternatif.** [index:Puissance en alternatif] Les formules de la puissance s'appliquent aux **valeurs efficaces**, jamais aux valeurs de crête :

$P = U_\mathrm{eff} \cdot I_\mathrm{eff} = \dfrac{U_\mathrm{eff}^2}{R} = R \cdot I_\mathrm{eff}^2$

Avec les valeurs de crête d'une sinusoïde, cela devient :

$P = \dfrac{\hat{U} \cdot \hat{I}}{2} = \dfrac{\hat{U}^2}{2R} = \dfrac{R \cdot \hat{I}^2}{2}$

<tip>
**Méthode — de l'oscilloscope à la puissance.** Sur une charge de $\qty{50}{\ohm}$, on lit $\qty{200}{\volt}$ crête à crête. Crête : $\qty{100}{\volt}$. Efficace : $100 \div \num{1,414} \approx \qty{70,7}{\volt}$. Puissance : $\num{70,7}^2 \div 50 \approx \qty{100}{\watt}$ — ou directement $100^2 \div (2 \times 50) = \qty{100}{\watt}$.
</tip>

Pour mesurer la valeur efficace d'un courant de forme quelconque, haute fréquence comprise, on utilise un **ampèremètre thermique**, qui mesure l'échauffement d'un fil parcouru par le courant.
