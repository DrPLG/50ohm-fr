% Sources : A/modulatoren, E/ssb_2, A/ssb_3 (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées. Méthode par déphasage (rubrique 5.3,
% absente du corpus) : écrite à neuf, à faire relire (Sylvain F6DBI).

L'émetteur BLU (J3E) produit d'abord un signal **à double bande latérale sans porteuse**, puis supprime l'une des deux bandes. Le spectre de la BLU est décrit au chapitre *Électricité, électromagnétisme et radioélectricité*.

**Le modulateur équilibré.** [index:Modulateur équilibré] C'est le mélangeur en anneau du récepteur (chapitre *Récepteurs*). L'oscillateur $f_\mathrm{OSC}$ fait conduire tour à tour l'une ou l'autre paire de diodes opposées : la BF est multipliée par la porteuse. Grâce à la symétrie du montage, la **porteuse s'annule** à la sortie. Sans BF, rien ne sort ; avec BF, on obtient les **deux bandes latérales** sans porteuse (en anglais *DSB*). Un potentiomètre et un condensateur ajustable équilibrent le montage pour supprimer la porteuse au mieux.

<margin>
[picture:759:harec_e_modulateur_equilibre:Modulateur équilibré à anneau de diodes]
</margin>

---

**La méthode du filtre.** [index:Filtre à quartz] Derrière le modulateur équilibré, un **filtre à quartz** étroit, environ $\qty{2,4}{\kilo\hertz}$, ne laisse passer qu'une bande latérale. Le filtre est fixe ; pour changer de bande, on change la fréquence de l'oscillateur, qui déplace les deux bandes par rapport au filtre.

<margin>
[picture:500:harec_e_methode_filtre:Production de la BLU par la méthode du filtre]
</margin>

<tip>
**Méthode — choisir la bande latérale.** Le filtre est centré sur $\qty{9000}{\kilo\hertz}$, sa bande va de $\qty{8998,5}{\kilo\hertz}$ à $\qty{9001,5}{\kilo\hertz}$. Avec un oscillateur à $\qty{8998,5}{\kilo\hertz}$, la bande **supérieure** (BLS, *USB*) tombe dans le filtre. Avec un oscillateur à $\qty{9001,5}{\kilo\hertz}$, c'est la bande **inférieure** (BLI, *LSB*). Deux quartz suffisent.
</tip>

**La méthode par déphasage.** [index:Méthode par déphasage] Elle se passe de filtre à quartz. Deux modulateurs équilibrés reçoivent l'un la BF et la porteuse telles quelles, l'autre la BF et la porteuse **déphasées toutes deux de** $\qty{90}{\degree}$. On additionne leurs sorties : une bande latérale est en phase dans les deux voies et se renforce, l'autre est en opposition et **s'annule**. En soustrayant au lieu d'additionner, on obtient l'autre bande. La difficulté est de déphaser de $\qty{90}{\degree}$ **toute** la bande BF, de $\qty{300}{\hertz}$ à $\qty{3}{\kilo\hertz}$ ; un défaut de phase laisse passer un résidu de l'autre bande. Le traitement numérique du signal (radio logicielle, SDR) réalise aujourd'hui ce déphasage avec précision.

---

**La bande BF.** La BF est limitée entre $\qty{300}{\hertz}$ et $\qty{3}{\kilo\hertz}$ environ : le signal émis ne dépasse pas $\qty{2,7}{\kilo\hertz}$, et deux stations peuvent travailler à $\qty{3}{\kilo\hertz}$ l'une de l'autre. Un **gain micro trop fort** sature les étages et élargit le signal : c'est le *splatter*, qui gêne les voisins. Un gain trop faible réduit la puissance émise (section *Le microphone*).
