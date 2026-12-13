% Sources : E/bfo_1, A/bfo_2, A/begrenzerverstaerker, A/trennschaerfe_2
% (traductions françaises du corpus 50ohm.de, CC BY 4.0), condensées.
% Tableau par classe d'émission (rubriques 4.1-4.2 du programme) : ajouté.

Le programme demande de connaître le récepteur de quatre classes d'émission (chapitre *Réglementation nationale*, pour leur désignation). Toutes se reçoivent sur un superhétérodyne ; ce qui change, c'est le **filtre FI**, le **démodulateur** et quelques étages propres au mode.

| l: Classe | l: Filtre FI | l: Démodulateur | l: Propre au mode |
| A1A, télégraphie | $\qty{250}{\hertz}$ à $\qty{500}{\hertz}$ | détecteur de produit | BFO décalé, CAG rapide |
| A3E, AM | $\qty{6}{\kilo\hertz}$ environ | détecteur d'enveloppe | BFO coupé |
| J3E, BLU | $\qty{2,4}{\kilo\hertz}$ à $\qty{2,7}{\kilo\hertz}$ | détecteur de produit | BFO sur la porteuse, CAG lente |
| F3E, FM | $\qty{12}{\kilo\hertz}$ environ | discriminateur ou PLL | limiteur, silencieux |
[table:harec_r_classes_recepteur:Le récepteur selon la classe d'émission]

Les démodulateurs eux-mêmes sont décrits au chapitre *Circuits*, section *Les détecteurs*.

---

**Le BFO.** [index:BFO] Le *beat frequency oscillator*, ou oscillateur de battement, fournit au détecteur de produit la porteuse qui manque au signal reçu.

* En **BLU**, la porteuse a été supprimée à l'émission : le BFO doit être **exactement** sur sa fréquence, dans la FI, sinon la voix sort trop aiguë ou trop grave.
* En **télégraphie**, la porteuse est entière mais muette : le BFO est **décalé** de quelques centaines de hertz, et la différence des deux fréquences donne la **note** entendue. Entre $\qty{600}{\hertz}$ et $\qty{900}{\hertz}$, elle est confortable ; un décalage d'environ $\qty{800}{\hertz}$ est courant.

<margin>
[picture:838:harec_r_bfo:Le BFO dans un récepteur superhétérodyne]
</margin>

Le BFO doit être très **stable** : un BFO qui dérive déforme la BLU et fait chanter la note de télégraphie. On le pilote **par quartz**.

<tip>
**Méthode — note de télégraphie.** La FI est de $\qty{9,000}{\mega\hertz}$ et le BFO est réglé sur $\qty{9,0008}{\mega\hertz}$. Un signal de télégraphie arrivant au centre de la FI donne une note de $\qty{9000,8}{\kilo\hertz} - \qty{9000}{\kilo\hertz} = \qty{800}{\hertz}$.
</tip>

---

**Le limiteur.** [index:Limiteur] En FM, l'information est dans la **fréquence** : les variations d'**amplitude** ne sont que du bruit et des parasites. Le **limiteur**, dans la partie FI, amplifie fortement le signal puis l'**écrête** à un niveau fixe. Il ne reste que les variations de fréquence, que le discriminateur convertit en BF. C'est ce qui rend la FM si peu sensible aux parasites d'allumage ou aux crachements.

<margin>
[picture:828:harec_r_limiteur:Effet d'un amplificateur limiteur]
</margin>
