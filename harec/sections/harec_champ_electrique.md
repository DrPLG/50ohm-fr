% Sources : E/e_feld, E/em_feld (traductions françaises du corpus 50ohm.de,
% CC BY 4.0), condensées. Blindage : ajouté, connaissance générale.

Entre deux conducteurs portés à des tensions différentes règne un **champ électrique** [index:Champ électrique] $E$. Entre les armatures d'un **condensateur plan**, écartées de $d$ et soumises à la tension $U$, il est le même partout (champ **homogène**) :

$E = \dfrac{U}{d}$

Son unité découle de la formule : le **volt par mètre** ($\unit{\volt\per\meter}$).

<margin>
[picture:881:harec_condensateur_plan:Champ électrique homogène entre les armatures d'un condensateur plan]
</margin>

Les **lignes de champ électrique** partent des charges positives et aboutissent aux charges négatives : elles ont un **début et une fin**. C'est ce qui les distingue des lignes de champ magnétique, toujours fermées.

<tip>
**Méthode — champ et tension de claquage.** Un condensateur de $\qty{300}{\volt}$ dont le diélectrique a $\qty{0,15}{\milli\meter}$ d'épaisseur : $E = 300 \div \num{0,00015} = \qty{2000000}{\volt\per\meter}$, soit $\qty{2000}{\kilo\volt\per\meter}$. Chaque isolant ne supporte qu'un champ limité, sa **rigidité diélectrique** $E_\mathrm{d}$ ; la tension de claquage vaut $U_\mathrm{d} = E_\mathrm{d} \cdot d$. Attention aux unités : on convertit tout en mètres.
</tip>

---

**Blindage électrique.** Une enveloppe métallique fermée, reliée à la masse, arrête le champ électrique : à l'intérieur, il ne pénètre pas. C'est la **cage de Faraday** [index:Cage de Faraday]. Le boîtier métallique d'un émetteur ou d'un récepteur, la tresse d'un câble coaxial jouent ce rôle d'écran.
