% Sources : A/intermodulation_kreuzmodulation (traduction française du corpus
% 50ohm.de, CC BY 4.0), condensée. Le dessin 1095 et la méthode de
% l'atténuateur sont en I.3 (harec_voies_brouillage, harec_proteger_brouillages).

Un récepteur ne doit pas seulement entendre les signaux faibles : il doit aussi **supporter les forts**, ceux d'une station voisine ou d'un émetteur de radiodiffusion. Poussés au-delà de leur zone linéaire, ses étages d'entrée se comportent comme des **mélangeurs** et fabriquent des signaux qui n'existent pas sur l'antenne. Le **blocage**, ou saturation, est décrit au chapitre *Brouillages et protections* ; voici les deux autres effets.

**L'intermodulation.** [index:Intermodulation] Deux signaux forts $f_1$ et $f_2$ produisent, dans un étage non linéaire, des fréquences $\left| m f_1 \pm n f_2 \right|$. L'**ordre** du produit est $m + n$. Les produits du **troisième ordre**, $2 f_1 - f_2$ et $2 f_2 - f_1$, sont les plus gênants : ils tombent **tout près** des signaux d'origine, dans la bande même, où aucun filtre d'entrée ne peut plus les arrêter.

<tip>
**Méthode — produits du troisième ordre.** Deux stations fortes sur $\qty{7,050}{\mega\hertz}$ et $\qty{7,060}{\mega\hertz}$ donnent $2 \times \num{7,050} - \num{7,060} = \qty{7,040}{\mega\hertz}$ et $2 \times \num{7,060} - \num{7,050} = \qty{7,070}{\mega\hertz}$. Des signaux apparaissent sur ces deux fréquences, où personne n'émet : ils naissent **dans le récepteur**.
</tip>

**La transmodulation.** [index:Transmodulation] La **modulation** d'une station forte et voisine, en AM surtout, se reporte sur le signal qu'on écoute : on entend le voisin « par-dessus » son correspondant, même lorsqu'on est accordé ailleurs.

---

**Les remèdes.** On rend aux étages d'entrée leur fonctionnement linéaire :

* l'**atténuateur** d'entrée, qui affaiblit trois fois plus les produits du troisième ordre que le signal voulu (chapitre *Brouillages et protections*) ;
* la **présélection** et le **filtre de tête**, qui arrêtent tôt les signaux forts hors du canal ;
* un **circuit d'absorption** accordé sur la fréquence exacte d'un émetteur perturbateur, placé devant l'entrée ;
* la mise hors circuit du **préamplificateur**.

**Le point d'interception du troisième ordre.** [index:Point d'interception] La tenue aux signaux forts se chiffre par l'**IP3**. Quand le niveau d'entrée monte de $\qty{1}{\dB}$, les signaux utiles montent de $\qty{1}{\dB}$ à la sortie, mais les produits du troisième ordre montent de $\qty{3}{\dB}$. En prolongeant ces deux droites, on trouve le point où elles se croiseraient : c'est l'IP3. Il n'est jamais atteint en pratique, le récepteur saturant avant ; mais **plus il est élevé, meilleur est le récepteur**.

<margin>
[picture:1096:harec_r_ip3:Essai à deux tons avec puissance croissante]
</margin>
