% Sources : E/spannungsquelle, A/innenwiderstand, N/batterien_und_akkus
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.

Un générateur réel se représente par une **source idéale**, qui fournit sa **force électromotrice** [index:Force électromotrice] (f.é.m.), en série avec sa **résistance interne** [index:Résistance interne] $R_\mathrm{i}$. Le schéma note la f.é.m. $U_\mathrm{q}$ et la tension aux bornes $U_\mathrm{k}$ ; on écrit aussi $E$ pour la f.é.m.

<margin>
[picture:1018:harec_source_reelle:Schéma équivalent d'une source de tension réelle]
</margin>

À vide, aucun courant ne circule et la tension aux bornes vaut la f.é.m. Dès qu'une charge $R_\mathrm{L}$ débite un courant $I$, une partie de la tension se perd dans la résistance interne, et la tension aux bornes baisse :

$U_\mathrm{k} = U_\mathrm{q} - R_\mathrm{i} \cdot I \qquad I = \dfrac{U_\mathrm{q}}{R_\mathrm{i} + R_\mathrm{L}}$

Si l'on court-circuite les bornes, seule la résistance interne limite le courant : c'est le **courant de court-circuit** [index:Courant de court-circuit] $I_\mathrm{cc} = U_\mathrm{q} / R_\mathrm{i}$. Plus la résistance interne est faible, plus la source garde sa tension en charge, et plus son court-circuit est violent.

<tip>
**Méthode — mesurer la résistance interne.** On ne la mesure pas à l'ohmmètre : on la calcule. Une batterie donne $\qty{12,6}{\volt}$ à vide et $\qty{12,0}{\volt}$ en débitant $\qty{20}{\ampere}$. Elle perd $\qty{0,6}{\volt}$ pour $\qty{20}{\ampere}$ : $R_\mathrm{i} = \num{0,6} \div 20 = \qty{0,03}{\ohm}$. Son courant de court-circuit vaut $\num{12,6} \div \num{0,03} = \qty{420}{\ampere}$.
</tip>

---

Une bonne **source de tension** a une résistance interne très **faible** devant la charge : sa tension change peu quand le courant varie. Une **source de courant**, à l'inverse, a une résistance interne très **élevée** : elle fournit le même courant quelle que soit la charge. La source fournit la **puissance maximale** quand la charge égale sa résistance interne, $R_\mathrm{L} = R_\mathrm{i}$ ; le rendement n'est alors que de $\qty{50}{\percent}$ (chapitre *Brouillages et protections*).

---

**Associer des générateurs.** En **série**, les f.é.m. et les résistances internes s'additionnent. En **parallèle**, avec $n$ générateurs identiques, la f.é.m. reste la même et la résistance interne est divisée par $n$ : le courant disponible est multiplié par $n$.

| l: Association de $n$ générateurs identiques | l: F.é.m. | l: Résistance interne |
| en série | $n \cdot U_\mathrm{q}$ | $n \cdot R_\mathrm{i}$ |
| en parallèle | $U_\mathrm{q}$ | $R_\mathrm{i} / n$ |
[table:harec_association_generateurs:Associer des générateurs identiques]
