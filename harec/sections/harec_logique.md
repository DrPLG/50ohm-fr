% Sources : E/binaer, A/integrierte_schaltkreise (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées. Portes logiques : écrites à neuf,
% rubrique 2.7 du programme (« circuits numériques simples »).

Un circuit **numérique** ne connaît que deux états : 0 et 1, bloqué ou passant, $\qty{0}{\volt}$ ou $\qty{5}{\volt}$. On y compte en **binaire** [index:Binaire], en base deux : chaque position vaut le double de la précédente, en partant de la droite (1, 2, 4, 8, 16, 32, 64, 128). Un chiffre binaire est un **bit** ; huit bits font un **octet**.

<tip>
**Méthode — du binaire au décimal.** $\mathrm{10001110}$ : on écrit les poids au-dessus des chiffres et l'on additionne ceux qui portent un 1, $128 + 8 + 4 + 2 = 142$. Dans l'autre sens, 13 s'écrit $8 + 4 + 1$, soit $\mathrm{1101}$. Avec $n$ bits, on représente $2^n$ valeurs : 256 avec un octet.
</tip>

---

Les **portes logiques** [index:Porte logique] combinent des bits. Les trois de base :

* **ET** (AND) : la sortie vaut 1 seulement si **toutes** les entrées valent 1 ;
* **OU** (OR) : la sortie vaut 1 si **au moins une** entrée vaut 1 ;
* **NON** (NOT, inverseur) : la sortie est l'inverse de l'entrée.

Suivies d'un inverseur, ET et OU donnent **NON-ET** (NAND) et **NON-OU** (NOR). Le **OU exclusif** (XOR) vaut 1 si les deux entrées sont **différentes**.

| c: A | c: B | c: ET | c: OU | c: NON-ET | c: NON-OU | c: OU exclusif |
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |
[table:harec_tables_verite:Tables de vérité des portes à deux entrées]

---

Portes, bascules, compteurs, amplificateurs et même récepteurs entiers se fabriquent sur une seule puce de silicium : ce sont les **circuits intégrés** [index:Circuit intégré]. En hyperfréquence, les **MMIC** (*monolithic microwave integrated circuits*) sont des amplificateurs complets, prévus pour $\qty{50}{\ohm}$ en entrée et en sortie ; on les alimente souvent par leur sortie, à travers une self de choc, avec des condensateurs de liaison à l'entrée et à la sortie.
