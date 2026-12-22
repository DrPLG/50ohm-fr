% Sources : E/swr_meter_1, A/swr_meter_2 (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées. Définition et calculs du ROS : I.4,
% section harec_ros, non répétés.

Le ROS et ses calculs sont au chapitre *Antennes et lignes*. Voici comment l'appareil le mesure.

Le **ROS-mètre** [index:ROS-mètre] contient deux **coupleurs directifs** [index:Coupleur directif]. Chacun prélève une très petite partie du signal de deux façons à la fois : par effet **capacitif**, proportionnellement à la **tension** de la ligne, et par effet **inductif**, proportionnellement au **courant**. Pour une onde qui va dans un sens, les deux prélèvements s'**ajoutent** ; pour une onde qui va dans l'autre, ils s'**annulent**. L'un des coupleurs ne voit donc que l'onde **directe**, l'autre que l'onde **réfléchie**. Une diode et un condensateur transforment chaque signal en tension continue pour l'affichage.

[picture:499:harec_m_ros_coupleurs:ROS-mètre à deux coupleurs directifs]

**S'en servir.** Sur un appareil à une aiguille, on se place sur **direct**, on règle la sensibilité jusqu'à la **pleine échelle**, puis on passe sur **réfléchi** et on lit le ROS. Un appareil à **aiguilles croisées** montre les deux puissances d'un coup : le ROS se lit à leur croisement, sans réglage.

---

**Où le placer ?** Tout dépend de ce qu'on cherche.

* **Au pied de l'antenne** : on mesure l'adaptation de l'antenne elle-même.
* **À la sortie de l'émetteur** : on mesure ce que voit l'émetteur, câble, filtres et boîte d'accord compris. Les pertes du câble rendent alors le ROS **meilleur** qu'à l'antenne.
* **Entre l'émetteur et la boîte d'accord** : c'est là qu'on suit le réglage de la boîte.

On émet à **faible puissance**, brièvement, sur une fréquence libre, et l'on donne son indicatif.
