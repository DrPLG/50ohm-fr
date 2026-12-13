% Sources : N/aufbau_sender, E/transverter_1 (traductions françaises du
% corpus 50ohm.de, CC BY 4.0), condensées. Émetteurs avec et sans changement
% de fréquence, étage séparateur et excitateur (rubriques 5.1-5.3) : ajoutés.

Un émetteur fabrique un signal HF sur la fréquence voulue, y imprime l'information, l'amplifie jusqu'à la puissance voulue et le débarrasse de ce qui ne doit pas être rayonné. Son **synoptique** se lit, comme celui du récepteur, bloc par bloc.

<margin>
[picture:735:harec_e_synoptique:Synoptique d'un émetteur simple]
</margin>

1. le **microphone**, ou la sortie son d'un ordinateur, fournit le signal BF ;
2. l'**amplificateur BF** le porte au niveau qu'attend le modulateur ;
3. le **modulateur** imprime la BF sur la porteuse ;
4. l'**oscillateur** produit la porteuse, par exemple sur $\qty{29,5}{\mega\hertz}$ ;
5. un **filtre passe-bande** retire les produits indésirables du modulateur ;
6. l'**amplificateur HF** porte le signal à la puissance d'émission ;
7. un **filtre passe-bas** retire les harmoniques de l'amplificateur ;
8. l'**antenne** rayonne le signal.

---

**Les étages de la chaîne HF.** Entre l'oscillateur et l'antenne, on trouve, selon les émetteurs :

* l'**oscillateur** [index:Oscillateur], qui fixe la fréquence : VFO, quartz ou synthétiseur (chapitre *Circuits*) ;
* l'**étage séparateur** [index:Étage séparateur], ou tampon : un amplificateur à faible gain, souvent en collecteur commun, qui isole l'oscillateur des étages suivants. Sans lui, la moindre variation de charge, à la manipulation par exemple, ferait glisser la fréquence ;
* le **multiplicateur de fréquence**, s'il faut monter en fréquence (section suivante) ;
* l'**excitateur** [index:Excitateur], ou étage pilote (*driver*), qui fournit à l'étage final la puissance d'attaque dont il a besoin ;
* l'**amplificateur de puissance** (PA, *power amplifier*), ou étage final ;
* le **filtre de sortie**, passe-bas ou filtre en $\pi$, qui adapte l'impédance et arrête les harmoniques.

**Avec ou sans changement de fréquence.** Dans l'émetteur le plus simple, l'oscillateur travaille directement sur la fréquence d'émission, ou sur une sous-multiple que l'on multiplie. Les émetteurs modernes travaillent **avec changement de fréquence** : le signal modulé est produit sur une **fréquence fixe**, souvent celle du filtre à quartz de la BLU, puis un **mélangeur** et un VFO le transposent sur la fréquence d'émission. C'est le superhétérodyne à l'envers (chapitre *Récepteurs*), et dans un émetteur-récepteur les deux chaînes partagent oscillateurs et filtres. Un filtre passe-bande après le mélangeur ne garde que le produit voulu.

<tip>
**Méthode — émetteur à changement de fréquence.** Le signal BLU est produit sur $\qty{9}{\mega\hertz}$. Pour émettre sur $\qty{14,2}{\mega\hertz}$, le VFO se place sur $\num{14,2} - 9 = \qty{5,2}{\mega\hertz}$ (on garde la somme) ou sur $\num{14,2} + 9 = \qty{23,2}{\mega\hertz}$ (on garde la différence). Le filtre après le mélangeur élimine l'autre produit, $\qty{3,8}{\mega\hertz}$ ou $\qty{32,2}{\mega\hertz}$.
</tip>
