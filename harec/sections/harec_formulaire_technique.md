% Rappel de formules déjà données dans les chapitres 3, 4 et 6 à 12.
% Rien de neuf ici : corriger d'abord la section d'origine, puis ce rappel.

Toutes les formules s'emploient avec les **unités de base** : volts, ampères, ohms, watts, hertz, henrys, farads, mètres, secondes. On convertit donc d'abord : $\qty{100}{\pico\farad}$ s'écrit $\num{100e-12}$ sur la calculatrice.

| X: Électricité | X: Formule |
| loi d'Ohm | $U = R \cdot I$ |
| puissance | $\vphantom{\Bigg(}P = U \cdot I = \dfrac{U^2}{R} = R \cdot I^2$ |
| énergie, quantité d'électricité | $W = P \cdot t \qquad Q = I \cdot t$ |
| tension d'une source en charge | $U_\mathrm{k} = U_\mathrm{q} - R_\mathrm{i} \cdot I$ |
| résistances en série | $R = R_1 + R_2$ |
| deux résistances en parallèle | $\vphantom{\Bigg(}R = \dfrac{R_1 \cdot R_2}{R_1 + R_2}$ |
| diviseur de tension | $\vphantom{\Bigg(}U_2 = U \cdot \dfrac{R_2}{R_1 + R_2}$ |
| rendement | $\vphantom{\Bigg(}\eta = \dfrac{P_\mathrm{sortie}}{P_\mathrm{entree}}$ |
[table:harec_f_electricite:Électricité et circuits de résistances]

| X: Courant alternatif | X: Formule |
| fréquence et période | $\vphantom{\Bigg(}f = \dfrac{1}{T}$ |
| valeur efficace | $\vphantom{\Bigg(}U_\mathrm{eff} = \dfrac{\hat{U}}{\sqrt{2}}$ |
| puissance, valeur de crête connue | $\vphantom{\Bigg(}P = \dfrac{\hat{U}^2}{2R}$ |
| réactance d'une bobine | $X_L = 2 \pi f L$ |
| réactance d'un condensateur | $\vphantom{\Bigg(}X_C = \dfrac{1}{2 \pi f C}$ |
| impédance en série | $Z = \sqrt{R^2 + (X_L - X_C)^2}$ |
| transformateur | $\vphantom{\Bigg(}\dfrac{N_\mathrm{P}}{N_\mathrm{S}} = \dfrac{U_\mathrm{P}}{U_\mathrm{S}} = \dfrac{I_\mathrm{S}}{I_\mathrm{P}} = \sqrt{\dfrac{Z_\mathrm{P}}{Z_\mathrm{S}}}$ |
[table:harec_f_alternatif:Courant alternatif]

| X: Circuits | X: Formule |
| fréquence de résonance (Thomson) | $\vphantom{\Bigg(}f_0 = \dfrac{1}{2 \pi \sqrt{L C}}$ |
| facteur de qualité | $\vphantom{\Bigg(}Q = \dfrac{f_0}{B}$ |
| coupure d'un filtre $RC$ | $\vphantom{\Bigg(}f_\mathrm{c} = \dfrac{1}{2 \pi R C}$ |
| constante de temps | $\tau = R \cdot C$ |
| transistor bipolaire | $I_\mathrm{C} = B \cdot I_\mathrm{B}$ |
| ampli op inverseur | gain $\vphantom{\Bigg(}-\dfrac{R_2}{R_1}$ |
| ampli op non inverseur | gain $\vphantom{\Bigg(}1 + \dfrac{R_2}{R_1}$ |
| fréquence intermédiaire | $f_\mathrm{FI} = \lvert f_\mathrm{e} - f_\mathrm{o} \rvert$ |
| produits du troisième ordre | $2 f_1 - f_2 \qquad 2 f_2 - f_1$ |
[table:harec_f_circuits:Circuits, récepteurs et émetteurs]

| X: Antennes, lignes et ondes | X: Formule |
| longueur d'onde, en mètres | $\vphantom{\Bigg(}\lambda = \dfrac{300}{f}$, avec $f$ en $\unit{\mega\hertz}$ |
| longueur d'onde dans une ligne | $\lambda_\mathrm{ligne} = k_\mathrm{v} \cdot \lambda$ |
| gain en puissance | $\vphantom{\Bigg(}g = 10 \cdot \log_{10}\left(\dfrac{P_2}{P_1}\right)$ |
| gain en tension | $\vphantom{\Bigg(}g = 20 \cdot \log_{10}\left(\dfrac{U_2}{U_1}\right)$ |
| isotrope et dipôle | $g_\mathrm{i} = g_\mathrm{d} + \qty{2,15}{\dB}$ |
| PIRE et PAR | $P_\mathrm{PIRE} = \num{1,64} \cdot P_\mathrm{PAR}$ |
| ROS, par les puissances | $\vphantom{\Bigg(}s = \dfrac{\sqrt{P_\mathrm{d}} + \sqrt{P_\mathrm{r}}}{\sqrt{P_\mathrm{d}} - \sqrt{P_\mathrm{r}}}$ |
| ligne quart d'onde | $Z = \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}$ |
| fréquence maximale utilisable | $\vphantom{\Bigg(}\mathrm{MUF} \approx \dfrac{f_\mathrm{c}}{\sin(\alpha)}$ |
[table:harec_f_antennes:Antennes, lignes et propagation]
