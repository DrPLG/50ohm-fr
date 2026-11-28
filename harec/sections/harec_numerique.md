% Sources : E/digitale_signalverarbeitung_einleitung, A/sampling_quantisierung,
% A/abtasttheorem, A/dac_adc (traductions françaises du corpus 50ohm.de,
% CC BY 4.0), condensées. Démodulation numérique : ajoutée, programme 1.10,
% sans détail.

Dans un récepteur ou un émetteur-récepteur moderne, une partie du traitement du signal — filtrage, démodulation, réduction du bruit — est faite par le calcul, dans un processeur. C'est le **traitement numérique du signal** [index:Traitement numérique du signal] ; poussé jusqu'au bout, il donne la **radio logicielle** (SDR, *software defined radio*).

<margin>
[picture:911:harec_chaine_numerique:Principe du traitement numérique du signal]
</margin>

La chaîne a toujours la même forme : un **convertisseur analogique-numérique** [index:Convertisseur analogique-numérique] (CAN) transforme le signal en nombres, le processeur les traite, puis un **convertisseur numérique-analogique** [index:Convertisseur numérique-analogique] (CNA) rend un signal analogique, pour le haut-parleur ou l'émetteur.

---

Numériser, c'est faire deux choses :

* l'**échantillonnage** [index:Échantillonnage] : mesurer le signal à intervalles réguliers, à la **fréquence d'échantillonnage** $f_\mathrm{e}$, en échantillons par seconde ; le signal devient **discret dans le temps** ;
* la **quantification** [index:Quantification] : arrondir chaque mesure à l'un des niveaux disponibles ; le signal devient **discret en valeur**.

<margin>
[picture:411:harec_signal_numerise:Signal discret en valeur et dans le temps]
</margin>

Pour reconstituer sans faute un signal dont la plus haute fréquence est $f_\mathrm{max}$, il faut l'échantillonner à **plus du double** de cette fréquence : c'est le **théorème d'échantillonnage** [index:Théorème d'échantillonnage] (Nyquist-Shannon).

$f_\mathrm{e} > 2 \cdot f_\mathrm{max}$

Sinon, les fréquences trop hautes se replient et réapparaissent à de fausses fréquences : c'est le **repliement** (*aliasing*). On place donc devant le CAN un filtre passe-bas, dit **anti-repliement**, qui supprime tout ce qui dépasse $f_\mathrm{e}/2$.

<tip>
**Méthode — fréquence d'échantillonnage.** Un CD est échantillonné à $\num{44100}$ échantillons par seconde : il reproduit les sons jusqu'à $\qty{22,05}{\kilo\hertz}$. Pour numériser une voix limitée à $\qty{3}{\kilo\hertz}$, il faut plus de $\num{6000}$ échantillons par seconde.
</tip>

---

La **résolution** d'un convertisseur se compte en **bits** : $n$ bits donnent $2^n$ niveaux. Avec $\qty{8}{\bit}$, $\num{256}$ niveaux ; avec $\qty{16}{\bit}$, $\num{65536}$. L'arrondi au niveau le plus proche crée une **erreur de quantification**, qui s'entend comme un bruit : plus il y a de bits, plus il est faible.

<margin>
[picture:300:harec_can_4bits:Sinusoïde numérisée sur 4 bits, puis reconstituée]
</margin>

Pour un convertisseur de $n$ bits couvrant une plage de tension $U$, le pas entre deux niveaux vaut :

$\Delta U = \dfrac{U}{2^n - 1}$

<tip>
**Méthode — pas d'un convertisseur.** Un CNA de $\qty{4}{\bit}$ sur $\num{0}$ à $\qty{1}{\volt}$ : $2^4 = 16$ niveaux, donc 15 pas, de $1 \div 15 \approx \qty{67}{\milli\volt}$.
</tip>

Un signal plus grand que la plage du CAN est **écrêté** (*clipping*) ; un signal trop petit n'utilise que quelques niveaux. L'horloge d'échantillonnage doit être très stable : ses fluctuations (la **gigue**, *jitter*) ajoutent du bruit. Une fois le signal numérisé, la **démodulation** se fait par le calcul : le même appareil passe de l'AM à la BLU ou à la FM en changeant de programme, sans changer de circuit.
