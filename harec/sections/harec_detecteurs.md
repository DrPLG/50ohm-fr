% Sources : E/detektorempfänger, A/demodulator (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées. Discriminateur de Foster-Seeley :
% écrit à neuf (rubrique 3.5 du programme), à faire relire (Sylvain F6DBI).
% Dessins 141 et 153 écartés : étiquettes allemandes « NF », « ZF ».

Le **détecteur** [index:Démodulation], ou démodulateur, retrouve le signal BF dans le signal reçu. Chaque modulation a le sien.

**AM : le détecteur d'enveloppe.** [index:Détecteur d'enveloppe] Une **diode** redresse le signal HF. Un condensateur, avec une résistance en parallèle, se charge aux crêtes et suit l'**enveloppe**, c'est-à-dire la modulation. Un second filtre retire le reste de HF et la composante continue. C'est tout le récepteur à galène : un circuit accordé, une diode, un écouteur à haute impédance, et aucune pile.

**BLU et télégraphie : le détecteur de produit.** [index:Détecteur de produit] La BLU n'a plus de porteuse, et une enveloppe ne suffit plus à la démoduler. Le **détecteur de produit** est un **mélangeur** qui multiplie le signal reçu par celui d'un oscillateur local, le **BFO** (*beat frequency oscillator*), placé à la fréquence de la porteuse supprimée. La différence des deux fréquences redonne la BF. En télégraphie, le BFO décalé de quelques centaines de hertz rend audible la porteuse manipulée, sous forme d'une note.

<tip>
**Méthode — réglage du BFO.** Une BLU supérieure arrive sur une fréquence intermédiaire dont la porteuse supprimée tombe en $\qty{9,0000}{\mega\hertz}$ ; le BFO est réglé sur cette fréquence. Un son modulant de $\qty{1}{\kilo\hertz}$ arrive en $\qty{9,0010}{\mega\hertz}$ ; la différence avec le BFO redonne $\qty{1}{\kilo\hertz}$. Un BFO décalé de $\qty{200}{\hertz}$ fausse toutes les fréquences de la voix de $\qty{200}{\hertz}$ : la voix devient aiguë ou grave, « canard ».
</tip>

---

**FM : convertir la fréquence en tension.** Le récepteur FM écrête d'abord le signal dans un **limiteur**, qui supprime les variations d'amplitude.

* Le **discriminateur à flanc** place la fréquence intermédiaire sur le **flanc** de la courbe d'un circuit accordé : quand la fréquence varie, l'amplitude varie, et un détecteur d'enveloppe la mesure. Simple, mais peu linéaire.
* Le **discriminateur de Foster-Seeley** [index:Discriminateur de Foster-Seeley] utilise un transformateur à primaire et secondaire accordés sur la fréquence intermédiaire, le secondaire à point milieu, et deux diodes. À la fréquence centrale, les deux diodes donnent des tensions égales et opposées : la sortie est nulle. Quand la fréquence s'écarte, le déphasage entre primaire et secondaire change, l'une des tensions l'emporte : la sortie est **proportionnelle à l'écart de fréquence**, positive d'un côté, négative de l'autre. Il demande un limiteur devant lui ; sa variante, le **détecteur de rapport**, y est moins sensible.
* La **PLL** (section *La boucle à verrouillage de phase*) démodule aussi la FM : la tension qui commande son oscillateur suit la fréquence reçue, c'est la BF.

<margin>
[picture:841:harec_discriminateur_flanc:Discriminateur à flanc — le flanc du circuit accordé convertit l'écart de fréquence en écart de tension]
</margin>
