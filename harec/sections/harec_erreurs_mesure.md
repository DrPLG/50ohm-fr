% Source : A/strom_spannung_messung_3 (traduction française du corpus
% 50ohm.de, CC BY 4.0), condensée. Classe de précision des appareils à
% aiguille et parallaxe (rubrique 7.1, erreurs) : écrites à neuf, à faire
% relire (Sylvain F6DBI).

Aucune mesure n'est exacte. On distingue :

* la **résolution** [index:Résolution], plus petit écart que l'appareil sait afficher ;
* la **précision** [index:Précision], écart maximal entre la valeur affichée et la valeur vraie, par exemple $\pm\qty{2}{\percent}$. Un afficheur à quatre chiffres peut être très fin et pourtant faux.

**L'appareil perturbe le circuit.** Un voltmètre réel se comporte comme un voltmètre parfait avec une résistance en parallèle. Sur un circuit à forte résistance, il le **charge** et lit **trop bas**.

<margin>
[picture:1004:harec_m_voltmetre_reel:Schéma équivalent d'un voltmètre réel]
</margin>

<tip>
**Méthode — effet du voltmètre.** Deux résistances de $\qty{100}{\kilo\ohm}$ partagent $\qty{10}{\volt}$ : chacune a $\qty{5}{\volt}$. Un voltmètre de $\qty{100}{\kilo\ohm}$ placé sur l'une la ramène à $\qty{50}{\kilo\ohm}$ : il affiche $10 \times 50 \div 150 \approx \qty{3,3}{\volt}$. Un multimètre numérique de $\qty{10}{\mega\ohm}$ affiche $\qty{4,98}{\volt}$.
</tip>

---

**L'appareil à aiguille.** Sa précision se donne par une **classe** [index:Classe de précision], en pourcentage de la **pleine échelle**, et non de la lecture. En classe 2, sur le calibre $\qty{30}{\volt}$, l'erreur peut atteindre $\qty{0,6}{\volt}$ partout sur l'échelle : c'est $\qty{2}{\percent}$ d'une lecture de $\qty{30}{\volt}$, mais $\qty{10}{\percent}$ d'une lecture de $\qty{6}{\volt}$. On choisit donc le calibre qui place l'aiguille dans le **dernier tiers**. On lit bien en face, pour éviter l'erreur de **parallaxe** ; le miroir de certains cadrans sert à cela.

**Les erreurs se combinent.** Quand on multiplie deux mesures, leurs erreurs relatives s'**ajoutent**, à très peu près. Si la tension et le courant sont tous deux lus $\qty{5}{\percent}$ trop bas, la puissance calculée vaut $\num{0,95} \times \num{0,95} \approx \num{0,90}$ fois la vraie : elle est environ $\qty{10}{\percent}$ trop basse. De même, une erreur de $\qty{5}{\percent}$ sur la tension en donne environ $\qty{10}{\percent}$ sur $P = U^2 / R$.
