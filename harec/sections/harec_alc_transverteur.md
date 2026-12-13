% Sources : E/alc, E/transverter_1, A/transverter_2 (traductions françaises
% du corpus 50ohm.de, CC BY 4.0), condensées.

**L'ALC.** [index:ALC] La **commande automatique de niveau** (*automatic level control*) surveille la puissance de sortie de l'étage final. Si elle dépasse la valeur réglée, l'ALC renvoie une tension de régulation vers un étage amplificateur en amont et **réduit l'excitation** : l'étage final ne sature pas. C'est la sœur de la CAG du récepteur, qui ne doit pas être confondue avec elle.

[picture:914:harec_e_alc:L'ALC dans un émetteur BLU]

En BLU, une légère action de l'ALC est souhaitable : elle compense les variations de la voix et utilise toute la puissance disponible. L'indicateur d'ALC a une **zone admise** ; au-delà, l'ALC ne peut plus compenser sans déformer.

<tip>
**Méthode — régler le niveau BF.** On monte lentement le gain micro, ou le niveau BF venant de l'ordinateur, jusqu'à ce que l'ALC réagisse, puis on le redescend légèrement : l'ALC ne réagit tout juste plus, la puissance de sortie est atteinte. En mode numérique (FT8, WSPR), un ALC qui réagit signale un niveau BF trop fort et un signal élargi.
</tip>

---

**Convertisseur et transverteur.** [index:Transverteur] Pour ouvrir à un appareil une bande qu'il ne couvre pas, on **mélange** son signal avec un oscillateur. Un **convertisseur** ne transpose que dans un sens, à la réception ou à l'émission. Un **transverteur** transpose dans les deux sens : deux mélangeurs, deux chemins de signal, un commutateur émission-réception, et un oscillateur commun, souvent un quartz suivi d'un multiplicateur.

[picture:843:harec_e_transverteur:Transverteur de 28 MHz vers 144 MHz]

<tip>
**Méthode — transverteur.** Un quartz de $\qty{38,666}{\mega\hertz}$ triplé donne un oscillateur de $\qty{116}{\mega\hertz}$. En émission, la bande de $\qty{28}{\mega\hertz}$ à $\qty{30}{\mega\hertz}$ de l'émetteur-récepteur devient $28 + 116 = \qty{144}{\mega\hertz}$ à $30 + 116 = \qty{146}{\mega\hertz}$. En réception, $144 - 116 = \qty{28}{\mega\hertz}$ : le chemin inverse.
</tip>

L'oscillateur placé **au-dessous** de la fréquence utile conserve la bande latérale ; placé **au-dessus**, il l'**inverse** : la BLS devient BLI. Comme toute erreur de fréquence est multipliée avec elle, l'oscillateur d'un transverteur pour les gigahertz doit être très stable, quartz compensé en température, voire asservi à une référence GPS.
