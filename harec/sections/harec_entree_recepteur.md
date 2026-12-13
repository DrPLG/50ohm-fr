% Sources : E/vorverstaerker_daempfungsglied (traduction française du corpus
% 50ohm.de, CC BY 4.0), condensée. Calibrateur à quartz (rubrique 4.3 du
% programme, absente du corpus) : écrit à neuf, à faire relire (Sylvain F6DBI).

**L'atténuateur.** [index:Atténuateur] En ondes décamétriques, les signaux sont souvent **trop forts** : l'étage d'entrée et le premier mélangeur saturent, et le signal voulu sort déformé, brouillé par l'intermodulation. Un **atténuateur** commutable (en anglais *attenuator*), de $\qty{10}{\dB}$ ou $\qty{20}{\dB}$, affaiblit tout ce qui entre. Le signal voulu perd autant de décibels, mais les produits d'intermodulation du troisième ordre en perdent trois fois plus (chapitre *Brouillages et protections*). L'atténuateur se construit en T ou en $\pi$, avec des résistances.

**Le préamplificateur.** [index:Préamplificateur] En VHF et au-delà, c'est l'inverse : le signal est faible, et le câble d'antenne l'affaiblit encore. Un **préamplificateur** à faible bruit compense les pertes. Il se place **au plus près de l'antenne**, en tête de mât, avant les pertes du câble : placé après, il amplifierait un signal déjà noyé dans le bruit. Il doit être **mis hors circuit en émission**, commandé par la pédale ou le bouton d'émission, sous peine d'être détruit. On peut aussi le couper en réception quand un émetteur local puissant le sature.

<margin>
[picture:839:harec_r_preampli:Préamplificateur à l'entrée d'un récepteur superhétérodyne]
</margin>

En ondes décamétriques, un préamplificateur sert rarement : le bruit qui arrive par l'antenne, atmosphérique et industriel, dépasse de loin le bruit propre du récepteur (section *Sélectivité, sensibilité, stabilité*).

---

**Le calibrateur à quartz.** [index:Calibrateur à quartz] Un récepteur à VFO ne dit pas toujours juste la fréquence qu'il affiche. Le **calibrateur** est un oscillateur à **quartz**, par exemple sur $\qty{100}{\kilo\hertz}$, dont le signal, volontairement **riche en harmoniques**, produit des **repères** tous les $\qty{100}{\kilo\hertz}$ sur toutes les bandes. On place le récepteur sur un repère, on règle le cadran au **battement nul**, puis on sait exactement où l'on est. Il sert surtout à vérifier les **limites de bande** : émettre hors de la bande est interdit.

<tip>
**Méthode — repères du calibrateur.** Avec un calibrateur de $\qty{100}{\kilo\hertz}$, les repères de la bande de $\qty{40}{\metre}$ tombent sur $\qty{7,000}{\mega\hertz}$, $\qty{7,100}{\mega\hertz}$ et $\qty{7,200}{\mega\hertz}$ : ce sont les harmoniques de rangs 70, 71 et 72 ($\num{70} \times \qty{100}{\kilo\hertz} = \qty{7}{\mega\hertz}$).
</tip>

Dans les appareils modernes, toutes les fréquences sont tirées d'un **synthétiseur** (chapitre *Circuits*, section *La boucle à verrouillage de phase*), lui-même piloté par un seul oscillateur à quartz de référence. C'est ce quartz qu'on étalonne, en le comparant à une fréquence étalon ; l'affichage est alors juste sur toutes les bandes.
