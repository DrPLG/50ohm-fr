% Sources : A/spiegelfrequenzen (traduction française du corpus 50ohm.de,
% CC BY 4.0), condensée. Dessins 9806 et 9808 : copies des dessins 806 et
% 808 (DL9MJ) où f_ZF devient f_FI.

Avec un oscillateur $f_\mathrm{o}$ et une FI donnés, **deux** fréquences d'entrée tombent dans la FI : l'une au-dessus, l'autre au-dessous de l'oscillateur, chacune à $f_\mathrm{FI}$ de lui. L'une est la fréquence voulue ; l'autre est la **fréquence image** [index:Fréquence image]. Tout signal présent sur la fréquence image est transposé dans la FI et s'entend comme s'il était sur la fréquence voulue.

<margin>
[picture:9806:harec_r_deux_frequences:Deux fréquences de réception donnant la même FI]
</margin>

**Exemple.** L'oscillateur est sur $\qty{3,955}{\mega\hertz}$, la FI vaut $\qty{455}{\kilo\hertz}$. On reçoit à la fois $\num{3,955} - \num{0,455} = \qty{3,500}{\mega\hertz}$ et $\num{3,955} + \num{0,455} = \qty{4,410}{\mega\hertz}$. Si l'on écoute $\qty{3,500}{\mega\hertz}$, l'image est sur $\qty{4,410}{\mega\hertz}$, et inversement.

La fréquence image est **symétrique** de la fréquence reçue par rapport à l'oscillateur : elle est **du même côté que l'oscillateur**, à **deux fois la FI** de la fréquence reçue.

* oscillateur au-dessus de la fréquence reçue : $f_\mathrm{im} = f_\mathrm{e} + 2 f_\mathrm{FI}$ ;
* oscillateur au-dessous : $f_\mathrm{im} = f_\mathrm{e} - 2 f_\mathrm{FI}$.

<tip>
**Méthode — calculer la fréquence image.** Un récepteur reçoit $\qty{145,000}{\mega\hertz}$ avec une FI de $\qty{10,7}{\mega\hertz}$, oscillateur au-dessus. L'oscillateur est sur $145 + \num{10,7} = \qty{155,7}{\mega\hertz}$ ; l'image est sur $145 + 2 \times \num{10,7} = \qty{166,4}{\mega\hertz}$. Vérification : $\num{166,4} - \num{155,7} = \qty{10,7}{\mega\hertz}$, c'est bien la FI. L'oscillateur est toujours **au milieu** entre la fréquence reçue et l'image.
</tip>

---

**Se protéger de l'image.** La fréquence image doit être arrêtée **avant le mélangeur**, par un filtre passe-bande d'entrée, la **présélection** : après le mélange, il est trop tard, l'image est déjà dans la FI.

<margin>
[picture:9808:harec_r_preselection:Filtre passe-bande d'entrée contre la fréquence image]
</margin>

Plus la FI est **élevée**, plus l'image est **loin** de la fréquence voulue, et plus le filtre d'entrée l'atténue facilement. Avec une FI de $\qty{455}{\kilo\hertz}$, l'image n'est qu'à $\qty{910}{\kilo\hertz}$ de la fréquence reçue : le filtre d'entrée devrait avoir des flancs très raides. Avec une FI de $\qty{10,7}{\mega\hertz}$, elle est à $\qty{21,4}{\mega\hertz}$, et un simple circuit accordé suffit. L'efficacité de cette protection s'exprime en décibels : c'est la **réjection de la fréquence image**.

Une FI élevée protège donc de l'image, mais une FI basse permet des filtres plus étroits. Le récepteur à double changement de fréquence concilie les deux.
