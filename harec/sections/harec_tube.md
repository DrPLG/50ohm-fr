% Rubrique 2.7 du programme (« tube simple »). Rien dans le corpus : section
% écrite à neuf, connaissance courante, à faire relire (Sylvain F6DBI).

Avant le transistor, on amplifiait avec le **tube électronique** [index:Tube électronique], ou lampe. Dans une ampoule où l'on a fait le vide, une **cathode** chauffée par un filament émet des électrons : c'est l'**émission thermoélectronique**. Une **anode**, ou plaque, portée à une tension positive élevée, les attire : un courant circule de la cathode vers l'anode, dans un seul sens. Avec ces deux seules électrodes, le tube est une **diode**, qui redresse.

La **triode** [index:Triode] ajoute entre les deux une troisième électrode, la **grille**, un fin grillage que les électrons traversent. Une petite variation de la tension de grille, polarisée négativement par rapport à la cathode, fait varier fortement le courant d'anode : le tube **amplifie**. Comme le FET, il est commandé en **tension**, et sa grille ne consomme pratiquement pas de courant.

| l: Tube | l: Transistor bipolaire | l: FET |
| cathode | émetteur | source |
| grille | base | grille |
| anode (plaque) | collecteur | drain |
[table:harec_correspondance_tube:Correspondance des électrodes]

D'autres grilles s'ajoutent dans la **tétrode** et la **pentode**, pour améliorer le gain et la stabilité.

---

Le tube a presque disparu, sauf dans les **amplificateurs HF de forte puissance**, où il supporte bien les surcharges et les désadaptations. Il demande une tension de chauffage pour le filament et une **haute tension** d'anode de plusieurs centaines à plusieurs milliers de volts.

<attention>
**Danger de mort.** La haute tension d'un amplificateur à tube reste présente dans ses condensateurs de filtrage bien après l'arrêt. On ne l'ouvre qu'après l'avoir débranché, et après avoir déchargé les condensateurs (chapitre *Brouillages et protections*).
</attention>
