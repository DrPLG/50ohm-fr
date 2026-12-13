% Sources : A/oszillator_spannungsstabilitaet (chirp), E/ssb_2 (largeur de
% bande de la CW) (traductions françaises du corpus 50ohm.de, CC BY 4.0).
% Émetteur A1A et claquements de manipulation (rubriques 5.2 et 5.4, absents
% du corpus) : écrits à neuf, à faire relire (Sylvain F6DBI).

L'émetteur de télégraphie (A1A) est le plus simple de tous : une porteuse **interrompue** au rythme du manipulateur. Il ne faut ni modulateur ni filtre BF. Le manipulateur commande un étage de la chaîne : on choisit **un étage après l'oscillateur**, excitateur ou étage final, jamais l'oscillateur lui-même, qui doit tourner sans à-coup.

**Le piaulement (*chirp*).** [index:Piaulement] Si la manipulation fait varier la charge ou la tension d'alimentation de l'oscillateur, sa fréquence glisse au début de chaque signal : la note monte ou descend avant de se stabiliser, comme un gazouillis. Les remèdes sont ceux de la stabilité : un **étage séparateur** derrière l'oscillateur, une **alimentation stabilisée** et découplée pour lui seul, la manipulation d'un étage éloigné de l'oscillateur.

---

**Les claquements de manipulation.** [index:Claquements de manipulation] Une porteuse établie ou coupée **instantanément** a des flancs raides. Or un flanc raide contient une multitude de fréquences : le signal s'étale de part et d'autre de la porteuse, bien au-delà des quelques centaines de hertz utiles. Les stations voisines entendent un **claquement** à chaque début et à chaque fin de signal, même à plusieurs kilohertz de distance.

On adoucit les flancs : le circuit de manipulation, un simple réseau $RC$ par exemple, fait monter et descendre l'amplitude en **quelques millisecondes**, environ $\qty{5}{\milli\second}$. Trop lents, les flancs rendraient les signaux mous et difficiles à lire à grande vitesse ; trop raides, ils claquent. Les émetteurs modernes façonnent ces flancs numériquement et permettent souvent de régler ce temps.

**La largeur de bande d'une émission A1A** [index:Largeur de bande] dépend de la vitesse de manipulation et de la raideur des flancs. À une vitesse moyenne, 20 mots par minute, elle est d'environ $\qty{300}{\hertz}$, bien plus étroite que celle de la plus étroite des émissions de phonie, la BLU. Le récepteur, avec un filtre de $\qty{500}{\hertz}$, l'isole aisément (chapitre *Récepteurs*).

<tip>
**À retenir.** Piaulement : la **fréquence** glisse au début du signal, faute de stabilité. Claquements : le **spectre** s'élargit, faute de flancs adoucis. Les deux gênent les voisins ; les deux se corrigent dans l'émetteur, pas dans le récepteur.
</tip>
