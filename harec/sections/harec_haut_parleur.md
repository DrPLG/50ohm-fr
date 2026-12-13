% Sources : N/aufbau_empfaenger (traduction française du corpus 50ohm.de,
% CC BY 4.0) pour l'amplificateur BF. Haut-parleur et casque (thème de la
% banque d'examen, absent de l'annexe et du corpus) : écrit à neuf, à faire
% relire (Sylvain F6DBI).

**L'amplificateur BF.** [index:Amplificateur BF] Le détecteur rend un signal BF de quelques millivolts à quelques centaines de millivolts. L'**amplificateur BF** le porte à la puissance qu'exige le haut-parleur : quelques centaines de milliwatts à quelques watts suffisent en radio. La parole n'a besoin que de la bande de $\qty{300}{\hertz}$ à $\qty{3}{\kilo\hertz}$ environ ; au-delà, on n'ajouterait que du bruit. Beaucoup de récepteurs y ajoutent un **filtre BF**, étroit en télégraphie, ou un filtre *notch* qui creuse une fréquence gênante.

**Le haut-parleur.** [index:Haut-parleur] Le modèle courant est le **haut-parleur électrodynamique**. Une **bobine mobile**, collée à une **membrane**, est plongée dans l'entrefer d'un **aimant permanent**. Le courant BF qui la traverse la soumet à une force (loi de Laplace) qui change de sens au rythme du signal : la bobine va et vient, la membrane la suit et met l'air en vibration. Le haut-parleur convertit ainsi l'énergie électrique en énergie **acoustique**.

Son **impédance** est faible, le plus souvent $\qty{4}{\ohm}$ ou $\qty{8}{\ohm}$. L'étage de sortie doit lui être **adapté** : un amplificateur à tube, d'impédance élevée, attaque son haut-parleur par un **transformateur de sortie** (chapitre *Composants*, section *Le transformateur*).

<tip>
**Méthode — puissance dans un haut-parleur.** Une tension BF efficace de $\qty{4}{\volt}$ sur un haut-parleur de $\qty{8}{\ohm}$ y dissipe $P = U^2 / R = 16 / 8 = \qty{2}{\watt}$. À tension égale, un haut-parleur de $\qty{4}{\ohm}$ recevrait $\qty{4}{\watt}$.
</tip>

---

**Le casque.** Il isole l'opérateur du bruit ambiant et fait mieux entendre les signaux faibles. Les casques modernes ont une impédance basse, de quelques dizaines d'ohms. Le récepteur à galène, sans amplificateur, demande au contraire un écouteur à **haute impédance**, de quelques milliers d'ohms, qui ne consomme presque rien.

Le haut-parleur électrodynamique est **réversible** : une onde sonore qui fait bouger sa membrane induit une tension dans la bobine. C'est le principe du **microphone dynamique**, vu au chapitre *Émetteurs*.
