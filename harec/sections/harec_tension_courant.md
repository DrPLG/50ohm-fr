% Sources : N/spannung, N/strom, N/stromkreis, A/ladung_energie
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.

Une **source de tension** — pile, accumulateur, alimentation, alternateur — sépare des charges positives et négatives, qui cherchent à se rejoindre : il existe entre ses deux pôles une **tension** [index:Tension] $U$, mesurée en **volts** ($\unit{\volt}$). Si l'on relie les pôles par un circuit fermé, les charges se déplacent : un **courant** [index:Courant] $I$ circule, mesuré en **ampères** ($\unit{\ampere}$).

<margin>
[picture:662:harec_circuit_ferme:Circuit électrique fermé — source, interrupteur et résistance]
</margin>

Le courant ne circule que dans un **circuit fermé**, qui va du pôle plus au pôle moins **d'une même source**. Un interrupteur ouvert l'interrompt. Par convention, le **sens du courant** va du pôle plus vers le pôle moins à l'extérieur de la source ; les électrons, eux, circulent en sens inverse. Un circuit sans résistance, fait seulement de fils, est un **court-circuit** : le courant n'y est limité par rien, et il peut détruire la source ou provoquer un incendie.

---

La **charge électrique** $Q$ [index:Charge électrique] est la quantité d'électricité déplacée. Son unité est le coulomb : un courant de $\qty{1}{\ampere}$ transporte $\qty{1}{\coulomb}$ en une seconde.

$Q = I \cdot t$

---

En radio, les grandeurs vont du microvolt à l'antenne de réception jusqu'au kilovolt dans un amplificateur à tube. On les écrit avec des **préfixes** :

| l: Préfixe | l: Symbole | l: Facteur | X: Exemple |
| giga | G | $10^{9}$ | $\qty{1,2}{\giga\hertz}$ |
| méga | M | $10^{6}$ | $\qty{145}{\mega\hertz}$ |
| kilo | k | $10^{3}$ | $\qty{2,7}{\kilo\hertz}$ |
| milli | m | $10^{-3}$ | $\qty{42}{\milli\ampere} = \qty{0,042}{\ampere}$ |
| micro | µ | $10^{-6}$ | $\qty{10}{\micro\volt}$ à l'entrée d'un récepteur |
| nano | n | $10^{-9}$ | $\qty{100}{\nano\farad}$ |
| pico | p | $10^{-12}$ | $\qty{47}{\pico\farad}$ |
[table:harec_prefixes_unites:Les préfixes des unités]

<tip>
**Méthode — convertir sans se tromper.** On passe toujours par l'unité de base avant de calculer : $\qty{42}{\milli\ampere}$ deviennent $\num{0,042}$ ampère, $\qty{0,6}{\centi\meter}$ deviennent $\num{0,006}$ mètre. La plupart des erreurs de calcul à l'examen sont des erreurs de préfixe.
</tip>
