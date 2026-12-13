% Sources : A/leistungsvertaerker, A/parasitaere_schwingungen (traductions
% françaises du corpus 50ohm.de, CC BY 4.0), condensées. L'encart France de
% A sur les plafonds de puissance n'est pas repris : I.2 les traite.

L'**amplificateur de puissance** [index:Amplificateur de puissance] (PA), ou étage final, porte le signal à la puissance d'émission. Ses classes de fonctionnement et leurs rendements sont au chapitre *Circuits* : un PA **linéaire**, classe A ou AB, pour la BLU et l'AM ; la classe C suffit pour la télégraphie et la FM, dont l'amplitude ne porte pas d'information.

**Large bande ou sélectif.** Un **PA à large bande** amplifie à peu près également toute une gamme, par exemple de $\qty{1,8}{\mega\hertz}$ à $\qty{30}{\mega\hertz}$, sans aucun réglage. On le reconnaît à ses **transformateurs** de liaison, sans circuit accordé ; il est souvent monté en **push-pull**, deux transistors travaillant chacun sur une alternance. Il amplifie aussi les harmoniques : un filtre passe-bas commuté par bande le suit obligatoirement. Un **PA sélectif** porte des **circuits accordés** dans le trajet du signal et ne travaille que sur une bande.

<margin>
[picture:491:harec_e_pa_large_bande:PA à large bande en push-pull]
[picture:778:harec_e_pa_selectif:PA sélectif à circuits accordés]
</margin>

---

**L'adaptation d'impédance.** Un transistor de puissance a une impédance de sortie de quelques ohms seulement ; l'antenne et le câble attendent $\qty{50}{\ohm}$. Entre les étages et à la sortie, l'impédance doit donc être **transformée**, pour obtenir le gain maximal, le moins de distorsion et le meilleur rendement. On le fait :

* en large bande, par un **transformateur** de rapport convenable : le rapport des impédances est le carré du rapport des nombres de spires ;
* sur une bande, par un circuit accordé à prise, ou par un **filtre en** $\pi$ : deux condensateurs vers la masse encadrant une bobine. Le rapport des deux capacités fixe la transformation d'impédance, la bobine avec elles la fréquence ; c'est aussi un **passe-bas** qui arrête les harmoniques. Son schéma est au chapitre *Antennes et lignes*, section *La boîte d'accord*.

<tip>
**Méthode — transformateur d'adaptation.** Pour passer de $\qty{50}{\ohm}$ à $\qty{12,5}{\ohm}$, le rapport des impédances vaut $50 \div \num{12,5} = 4$ ; le rapport des spires vaut $\sqrt{4} = 2$ : deux spires au primaire pour une au secondaire.
</tip>

**Le point de fonctionnement.** Chaque transistor reçoit une petite tension continue de polarisation (*bias*), réglée par un diviseur de tension et un potentiomètre ajustable. Pour calculer cette tension, on raisonne **en continu** : condensateurs ouverts, bobines et enroulements de transformateur en court-circuit, et le courant de grille d'un FET nul.

**Le découplage.** Chaque étage reçoit son alimentation à travers une bobine d'arrêt en série et des condensateurs vers la masse : ce **passe-bas** laisse passer le continu et arrête la HF, qui sinon passerait d'un étage à l'autre. On associe des condensateurs de valeurs et de types différents, car un gros condensateur électrolytique n'est plus efficace en HF.

**Les oscillations parasites.** [index:Oscillations parasites] Un couplage indésirable, capacité ou inductance parasite, peut faire osciller un étage final sur une fréquence **sans rapport** avec la fréquence de travail. Signe : une puissance de sortie qui saute ou fluctue pendant les réglages. On les supprime par des **perles de ferrite** au plus près des électrodes du transistor, en VHF, ou par une résistance qui **amortit** le transformateur, dans les PA décamétriques à large bande.
