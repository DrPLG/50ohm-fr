% Sources : E/kondensator_1, A/kondensator_2 (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées. Moyen mnémotechnique CIVIL :
% ajouté, usage courant en France.

En alternatif, le condensateur se laisse traverser, d'autant mieux que la fréquence est haute. Il oppose une **réactance capacitive** [index:Réactance capacitive] $X_C$, en ohms :

$X_C = \dfrac{1}{2 \pi f C}$

Elle est **inversement proportionnelle** à la fréquence et à la capacité : doubler la fréquence divise la réactance par deux. Un condensateur bloque le continu ($f = 0$) et laisse passer la haute fréquence : c'est ce qui en fait un **condensateur de liaison** (il transmet le signal et arrête le continu) ou de **découplage** (il envoie la HF à la masse).

<tip>
**Méthode — réactance d'un condensateur.** $\qty{100}{\pico\farad}$ à $\qty{7}{\mega\hertz}$ : $X_C = 1 \div (2\pi \times \num{7e6} \times \num{100e-12}) \approx \qty{227}{\ohm}$. Le même condensateur à $\qty{14}{\mega\hertz}$ : environ $\qty{114}{\ohm}$. On convertit tout en unités de base avant de calculer.
</tip>

---

Dans un condensateur, le **courant est en avance de $\qty{90}{\degree}$** sur la tension : il est maximal quand la tension passe par zéro. La puissance instantanée est tantôt positive, tantôt négative, et sa moyenne est nulle : un condensateur idéal emmagasine l'énergie dans son champ électrique puis la rend, sans rien dissiper. C'est une **puissance réactive**, d'où le nom de *réactance*.

<attention>
**CIVIL.** Dans un **C**, **I** précède **V** (le courant est en avance) ; dans une bobine **L**, c'est **V** qui précède **I**. On note parfois la réactance capacitive avec un signe moins, pour marquer ce déphasage opposé à celui de la bobine.
</attention>

---

Un condensateur réel a des **pertes** : la résistance de ses armatures et de ses connexions (**ESR**, *equivalent series resistance*), les pertes dans le diélectrique, et une petite inductance parasite qui le rend inductif aux très hautes fréquences. Un condensateur qui chauffe en HF a des pertes.

<margin>
[picture:1065:harec_schema_condensateur:Schéma équivalent d'un condensateur réel]
</margin>

On les chiffre par le **facteur de pertes** $\tan \delta$ ou par le **facteur de qualité** $Q$ [index:Facteur de qualité], inverses l'un de l'autre :

$Q = \dfrac{1}{\tan \delta} = \dfrac{|X_C|}{R}$

Plus les pertes sont faibles, plus $Q$ est grand. Les condensateurs céramique et à air ont les meilleurs facteurs de qualité en HF.
