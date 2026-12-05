% Source : E/kondensator_1 (traduction française du corpus 50ohm.de,
% CC BY 4.0), condensée. Valeur de epsilon_0 corrigée : l'amont écrit
% 0,855e-11, la valeur exacte est 8,854e-12 F/m (défaut amont, signalé).
% Constante de temps RC : ajoutée, connaissance courante.

Un **condensateur** [index:Condensateur] est fait de deux armatures conductrices séparées par un isolant, le **diélectrique**. Soumis à une tension $U$, il stocke une charge $Q$ proportionnelle à sa **capacité** [index:Capacité] $C$ :

$Q = C \cdot U$

<margin>
[picture:922:harec_condensateur_principe:Constitution d'un condensateur]
</margin>

La capacité se mesure en **farads** ($\unit{\farad}$) ; en pratique en microfarads, nanofarads et picofarads. Pour un condensateur plan :

$C = \dfrac{\varepsilon_0 \cdot \varepsilon_\mathrm{r} \cdot A}{d}$

avec $A$ la surface en regard des armatures, $d$ leur écartement, $\varepsilon_0 \approx \qty{8,85e-12}{\farad\per\meter}$ la permittivité du vide et $\varepsilon_\mathrm{r}$ la **permittivité relative** du diélectrique (1 pour l'air, environ $\num{2,3}$ pour le polyéthylène, 2 pour le PTFE). La capacité **augmente** avec la surface et avec $\varepsilon_\mathrm{r}$, **diminue** quand on écarte les armatures ; elle ne dépend pas de la tension appliquée.

<tip>
**Méthode — capacité d'un condensateur plan.** Deux plaques de $\qty{100}{\centi\meter\squared}$ ($\qty{0,01}{\meter\squared}$) espacées de $\qty{1}{\milli\meter}$ dans l'air : $C = \num{8,85e-12} \times \num{0,01} \div \num{0,001} \approx \qty{88,5}{\pico\farad}$. Avec un diélectrique de $\varepsilon_\mathrm{r} = 2$ au lieu de l'air, la capacité double.
</tip>

---

**Les types.** On les distingue par leur diélectrique :

* **céramique** : petites valeurs, bon comportement en HF (découplage, filtres) ;
* **film plastique** : valeurs moyennes, stables ;
* **électrolytique** (« chimique ») : grandes capacités sous un petit volume, mais **polarisé** — on respecte la polarité et on ne l'emploie qu'en tension continue, sous peine de destruction ;
* **à air** : condensateurs variables des boîtes d'accord et des circuits accordés, dont on fait varier la surface en regard en tournant l'axe ; l'**ajustable** se règle une fois pour toutes.

<margin>
[picture:924:harec_symboles_condensateurs:Symboles du condensateur — a fixe, b polarisé, c variable, d ajustable]
</margin>

Chaque condensateur a une **tension de service** : la **valeur de crête** de la tension appliquée ne doit jamais la dépasser, sinon le diélectrique claque.

---

**En continu.** À travers une résistance $R$, le condensateur se charge progressivement : le courant, d'abord fort, décroît jusqu'à devenir nul quand il est chargé, et la tension à ses bornes monte selon une courbe exponentielle. La **constante de temps** [index:Constante de temps] $\tau = R \cdot C$ donne le rythme : en une constante de temps, la tension atteint environ $\qty{63}{\percent}$ de la tension finale ; au bout de cinq, la charge est pratiquement complète. Une fois chargé, le condensateur **bloque le courant continu**.

<margin>
[picture:185:harec_charge_condensateur:Tension aux bornes d'un condensateur pendant sa charge]
</margin>
