% Sources : E/trennschaerfe_1, A/trennschaerfe_2, A/snr_rauschzahl,
% A/rauschen (traductions françaises du corpus 50ohm.de, CC BY 4.0),
% condensées. Canal adjacent, facteur de forme, définition de la
% sensibilité et stabilité (rubrique 4.4 du programme) : ajoutés, à faire
% relire (Sylvain F6DBI).

**La sélectivité.** [index:Sélectivité] C'est l'aptitude du récepteur à recevoir le signal voulu en écartant les signaux voisins. Dans un superhétérodyne, elle est fixée par les **filtres FI**. Leur largeur de bande doit être celle du signal reçu, pas davantage : environ $\qty{2,7}{\kilo\hertz}$ en BLU, $\qty{500}{\hertz}$ en télégraphie et en RTTY, $\qty{12}{\kilo\hertz}$ en FM. Les flancs les plus raides et les bandes les plus étroites sont ceux des **filtres à quartz**, puis des filtres **céramiques** ; les filtres $LC$ sont plus larges et plus mous ; les filtres $RC$ ne servent pas en HF.

Un bon filtre est **rectangulaire** : il passe tout dans sa bande et coupe net à côté. Son **facteur de forme** compare sa largeur à $\qty{-60}{\dB}$ à sa largeur à $\qty{-6}{\dB}$ : plus il est proche de 1, plus les flancs sont raides.

**Le canal adjacent.** [index:Canal adjacent] Sur une bande découpée en canaux, en FM par exemple, la **sélectivité vis-à-vis du canal adjacent** dit de combien de décibels le récepteur affaiblit une station du canal voisin. Un filtre trop large laisse passer le voisin ; trop étroit, il mutile le signal voulu.

---

**Le bruit.** [index:Bruit] Tout récepteur entend du bruit : celui que capte l'antenne et celui de ses propres composants. La puissance de bruit est **proportionnelle à la largeur de bande** : doubler la bande double le bruit, soit $\qty{3}{\dB}$.

$\Delta P_\mathrm{bruit} = 10 \cdot \log_{10}\left(\dfrac{B_1}{B_2}\right)\,\mathrm{dB}$

<tip>
**Méthode — bruit et largeur de bande.** Passer d'un filtre de $\qty{2,7}{\kilo\hertz}$ à un filtre de $\qty{500}{\hertz}$ divise la bande par $2700 \div 500 = \num{5,4}$ ; le bruit baisse de $10 \cdot \log_{10}(\num{5,4}) \approx \qty{7,3}{\dB}$. Le signal de télégraphie, lui, passe entier : il ressort d'autant mieux.
</tip>

Le **rapport signal sur bruit** [index:Rapport signal sur bruit] (*SNR*), exprimé en décibels, dit de combien le signal voulu dépasse le bruit. Tout étage ajoute un peu de bruit et le dégrade : son **facteur de bruit** $F$ est le rapport du SNR d'entrée au SNR de sortie. Un facteur de bruit $F = 2$ s'écrit $\qty{3}{\dB}$ ; un étage parfait aurait $\qty{0}{\dB}$. C'est le **premier étage** qui compte le plus : son bruit est amplifié par tous les autres.

<margin>
[picture:1097:harec_r_snr:Rapport signal sur bruit]
</margin>

---

**La sensibilité.** [index:Sensibilité] C'est le plus faible signal que le récepteur rend utilisable, avec un rapport signal sur bruit donné, souvent $\qty{10}{\dB}$. Elle s'exprime en microvolts à l'entrée : plus le chiffre est **petit**, plus le récepteur est sensible. Elle est limitée par le bruit, et donc par le facteur de bruit du premier étage et par la largeur de bande. En ondes décamétriques, le bruit de l'antenne domine : un récepteur plus sensible n'y gagne rien. En VHF et au-delà, le bruit propre du récepteur compte, et un préamplificateur à faible bruit y est utile.

**La stabilité.** [index:Stabilité] Un récepteur stable reste sur la fréquence où on l'a réglé. Les oscillateurs **dérivent** surtout avec la température, pendant la mise en chauffe. La BLU et la télégraphie, qui demandent un réglage à quelques dizaines de hertz près, y sont les plus sensibles. Oscillateurs à **quartz**, quartz compensé en température et **synthétiseurs** à boucle à verrouillage de phase en sont les remèdes.
