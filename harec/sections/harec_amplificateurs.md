% Sources : E/verstaerker, A/emitterschaltung, A/kollektorschaltung,
% A/verstaerker_begrenzung_bandbreite (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées. Dessins 136, 140 et 1091 écartés :
% étiquettes allemandes « A » (Ausgang) et « E » (Eingang).

Un **amplificateur** [index:Amplificateur] rend en sortie un signal plus grand qu'à l'entrée ; l'énergie supplémentaire vient de son alimentation. Il se caractérise par :

* son **gain** [index:Gain], en tension, en courant ou en puissance, souvent exprimé en décibels (chapitre *Brouillages et protections*) ;
* sa **bande passante** : la plage de fréquences amplifiées, entre les points à $\qty{-3}{\dB}$. Un amplificateur BF couvre l'audio ; un amplificateur HF, une bande ou une gamme ;
* sa **linéarité** : un amplificateur est **linéaire** si doubler l'entrée double la sortie. Trop poussé, il **sature**, écrête les sommets, déforme le signal et produit des **harmoniques** et des produits d'intermodulation ;
* ses impédances d'entrée et de sortie, et son **rendement**.

Un amplificateur de microphone limite volontairement sa bande, à environ $\num{300}$ à $\qty{3000}{\hertz}$, pour que l'émission n'occupe pas plus de spectre que nécessaire.

---

**Le montage émetteur commun.** [index:Montage émetteur commun] Le signal entre sur la base et sort sur le collecteur ; l'émetteur est commun aux deux, relié à la masse pour l'alternatif. Un **pont diviseur** polarise la base, une **résistance de collecteur** transforme les variations de courant en variations de tension, une **résistance d'émetteur** stabilise le point de fonctionnement, et des **condensateurs de liaison** laissent passer le signal en arrêtant le continu. Le gain en tension est élevé, de l'ordre de la centaine, et la sortie est **en opposition de phase** avec l'entrée ($\qty{180}{\degree}$).

**Le montage collecteur commun** [index:Montage collecteur commun] (émetteur suiveur). Le signal entre sur la base et sort sur l'émetteur, qui le **suit** : gain en tension un peu inférieur à 1, pas de déphasage, mais une impédance d'entrée élevée et une impédance de sortie faible. Il sert d'**étage tampon** et d'adaptateur d'impédance.

**Le montage base commune**, à impédance d'entrée faible, se rencontre dans les étages HF.

<tip>
**Méthode — reconnaître un montage.** On cherche la borne qui n'est **ni l'entrée ni la sortie** : elle donne son nom au montage. Sortie sur le collecteur, entrée sur la base : émetteur commun. Sortie sur l'émetteur : collecteur commun.
</tip>
