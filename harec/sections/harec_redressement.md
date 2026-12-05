% Sources : E/gleichrichter_1, A/gleichrichter_2, A/vollweggleichrichter,
% A/brueckengleichrichter, A/restwelligkeit (traductions françaises du corpus
% 50ohm.de, CC BY 4.0), condensées.

Une **alimentation** transforme les $\qty{230}{\volt}$ alternatifs du secteur en tension continue : un **transformateur** abaisse la tension, un **redresseur** ne garde qu'un sens du courant, un **condensateur** lisse, un **régulateur** stabilise.

**Simple alternance.** [index:Redressement] Une seule diode ne laisse passer que les alternances positives : la sortie est une suite de demi-sinusoïdes, une alternance sur deux est perdue.

<margin>
[picture:797:harec_simple_alternance:Redressement simple alternance]
</margin>

**Double alternance.** Les deux alternances sont utilisées, la seconde « retournée » :

* avec **deux diodes** et un transformateur à **point milieu** ;
* avec **quatre diodes** montées en **pont** (pont de Graetz), sans point milieu : la solution la plus courante.

<margin>
[picture:965:harec_pont_diodes:Redresseur en pont]
</margin>

---

**Filtrage.** Un **condensateur** placé en sortie se charge à la **valeur de crête** de la tension et alimente la charge entre deux crêtes. Il reste une petite **ondulation résiduelle** [index:Ondulation résiduelle], d'autant plus faible que le condensateur est gros et que la charge consomme peu. Sa fréquence est celle du secteur, $\qty{50}{\hertz}$, en simple alternance, et le **double**, $\qty{100}{\hertz}$, en double alternance — qui se filtre donc mieux. Une ondulation mal filtrée s'entend comme un **ronflement** sur l'émission.

<margin>
[picture:795:harec_filtrage_condensateur:Redressement simple alternance avec condensateur de filtrage]
</margin>

<tip>
**Méthode — tension après redressement.** Un transformateur de $\qty{12}{\volt}$ efficaces donne une crête de $12 \times \num{1,414} \approx \qty{17}{\volt}$. Le condensateur se charge à cette crête, moins le seuil des diodes : environ $\qty{16,3}{\volt}$ avec une diode, $\qty{15,6}{\volt}$ avec un pont, où le courant traverse deux diodes. Le condensateur et les diodes doivent tenir cette tension de crête, et chaque diode en inverse jusqu'au double en simple alternance avec condensateur.
</tip>
