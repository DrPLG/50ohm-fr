# -*- coding: utf-8 -*-
r"""Source unique des deux examens blancs du manuel HAREC (partie III).

    python harec/examens.py             # écrit les fichiers ci-dessous
    python harec/examens.py --verifier  # rc=1 si un fichier ne correspond plus

Produit, à partir des 80 questions de ce fichier :
    questions/examens-blancs.json        (bonne réponse toujours en A)
    sections/harec_blanc{1,2}_*.md       (les appels de questions)
    sections/harec_corrige{1,2}_*.md     (grille et corrigé commenté)

NE PAS retoucher ces fichiers à la main : corriger ici, puis relancer.
La lettre du corrigé est recalculée avec le même tirage que
build_book.QuestionBuilder.build() ; le contrôle final reste la comparaison
avec corrige-HAREC.txt, que le moteur écrit à chaque génération.

Questions écrites pour ce manuel (feuille nº 13, D4). Aucune ne vient
d'Exam'1. La réglementation ne reprend que des règles déjà sourcées dans les
chapitres 1 à 5. Répartition par thème : parts du § 1 de MATRICE.md.

Une réponse réduite à « $\qty{…}$ » deviendrait une formule centrée : q()
écrit donc le nombre et l'unité dans deux formules, liées par une espace
insécable.
"""
import hashlib
import json
import random
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
NB = "\u00a0"


def q(nombre, unite):
    return rf"$\num{{{nombre}}}${NB}$\unit{{{unite}}}$"


# (énoncé, bonne réponse, trois fausses, corrigé, chapitre[, figure])
R1 = [
 ("Dans quel territoire se trouve une station dont l'indicatif commence par FR ?",
  "La Réunion", "La Guadeloupe", "La Martinique", "La Guyane",
  "La lettre placée après le F situe le territoire : R pour La Réunion, G pour la Guadeloupe, M pour la Martinique, Y pour la Guyane.", 2),
 ("Quel préfixe un radioamateur français place-t-il devant son indicatif lorsqu'il émet lors d'un court séjour en Suisse ?",
  "HB9", "HB0", "OE", "DL",
  "HB9 est le préfixe de la Suisse. HB0 est celui du Liechtenstein, OE de l'Autriche, DL de l'Allemagne.", 1),
 ("Que désigne un indicatif français dont le suffixe commence par la lettre K ?",
  "Un radio-club", "Une station répétitrice", "Un ressortissant de l'Union européenne installé en France", "Un satellite",
  "K désigne un radio-club, Z une station répétitrice ou une balise, et V un ressortissant de l'Union européenne. Les satellites français portent le préfixe FX.", 2),
 ("Quel préfixe porte l'indicatif spécial attribué pour un événement en France continentale ?",
  "TM", "TK", "TO", "TX",
  "TM est réservé à la France continentale. TK est celui de la Corse, TO et TX ceux de l'outre-mer.", 2),
 ("Quelle peine encourt une personne qui utilise une installation d'émission d'amateur sans posséder le certificat d'opérateur ?",
  "Six mois d'emprisonnement et 30 000 € d'amende", "Un an d'emprisonnement et 45 000 € d'amende", "Cinq ans d'emprisonnement et 300 000 € d'amende", "La seule suspension de l'indicatif",
  "C'est l'article L39-1 du CPCE. Un an et 45 000 € punissent l'interception de correspondances commise de mauvaise foi ; cinq ans et 300 000 €, la détention sans autorisation de certains appareils d'interception.", 2),
 ("Quel résultat faut-il obtenir pour réussir l'examen ?",
  "Au moins 10 sur 20 à chaque épreuve", "Une moyenne d'au moins 10 sur 20 sur les deux épreuves", "Au moins 12 sur 20 à chaque épreuve", "Au moins 15 sur 20 à une épreuve, au choix",
  "Les deux épreuves ne se compensent pas. En revanche, une épreuve réussie reste acquise un an.", 2),
 (r"Quelle largeur de bande occupée ne faut-il pas dépasser dans la bande de $\num{144}$ à $\qty{146}{\mega\hertz}$ ?",
  q("20", r"\kilo\hertz"), q("12", r"\kilo\hertz"), q("6", r"\kilo\hertz"), q("2,7", r"\kilo\hertz"),
  r"Le plafond est de $\qty{6}{\kilo\hertz}$ en dessous de $\qty{28}{\mega\hertz}$, de $\qty{12}{\kilo\hertz}$ jusqu'à $\qty{144}{\mega\hertz}$, de $\qty{20}{\kilo\hertz}$ jusqu'à $\qty{225}{\mega\hertz}$. La valeur de $\qty{2,7}{\kilo\hertz}$ est la largeur usuelle d'une BLU, pas un plafond.", 2),
 ("Quelle classe d'émission désigne la téléphonie en bande latérale unique à porteuse supprimée ?",
  "J3E", "A3E", "R3E", "F3E",
  "J pour la porteuse supprimée, 3 pour un signal analogique, E pour la téléphonie. A3E est la double bande latérale, R3E la BLU à porteuse réduite, F3E la modulation de fréquence.", 2),
 ("Que désigne la classe d'émission A1A ?",
  "La télégraphie Morse par tout ou rien, reçue à l'oreille", "La téléphonie en modulation d'amplitude", "La télégraphie automatique en modulation de fréquence", "La transmission de données en modulation de phase",
  "A pour l'amplitude, 1 pour un signal numérique sans sous-porteuse, puis A pour la télégraphie auditive.", 2),
 ("Que signifient les quatre premiers caractères de la désignation 2K70J3E ?",
  r"La largeur de bande nécessaire est de $\qty{2,7}{\kilo\hertz}$.", r"La largeur de bande nécessaire est de $\qty{270}{\kilo\hertz}$.", r"La fréquence d'émission est de $\qty{2,7}{\kilo\hertz}$.", r"La puissance d'émission est de $\qty{2,7}{\kilo\watt}$.",
  "La lettre tient lieu de virgule et donne l'unité : K pour kilohertz.", 2),
 ("Dans quel cas une station d'amateur peut-elle transmettre un message pour un tiers qui n'est pas radioamateur ?",
  "En situation d'urgence ou pour les secours en cas de catastrophe", "Chaque fois que le tiers en fait la demande", "Lorsque le message est gratuit", "Lorsque le message est transmis en Morse",
  "C'est la seule exception, au numéro 25.3 du RR comme dans la décision de l'ARCEP. La gratuité ou le mode n'y changent rien.", 2),
 ("Quel appareil la réglementation française impose-t-elle à toute station d'amateur ?",
  "Un indicateur de puissance", "Un ROS-mètre", "Une charge non rayonnante", "Un filtre secteur",
  "Depuis 2012, l'indicateur de puissance est le seul appareil obligatoire. Les trois autres restent utiles, et des documents anciens les disent encore exigés.", 2),
 (r"Un amplificateur porte la puissance de $\qty{5}{\watt}$ à $\qty{50}{\watt}$. Quel est son gain ?",
  q("10", r"\dB"), q("20", r"\dB"), q("45", r"\dB"), q("3", r"\dB"),
  r"Le rapport des puissances vaut 10, soit $\qty{10}{\dB}$. La réponse $\qty{20}{\dB}$ serait celle d'un rapport de tensions de 10.", 3),
 ("Quel filtre place-t-on à la sortie d'un émetteur d'ondes courtes pour affaiblir ses harmoniques ?",
  "Un filtre passe-bas", "Un filtre passe-haut", "Un filtre coupe-bande accordé sur la fréquence d'émission", "Un filtre secteur",
  "Les harmoniques sont au-dessus de la fréquence d'émission : le passe-bas les arrête et laisse passer le signal utile. Le passe-haut se place, lui, à l'entrée du téléviseur brouillé.", 3),
 (r"Une antenne purement résistive de $\qty{100}{\ohm}$ est raccordée à un câble de $\qty{50}{\ohm}$. Que vaut le ROS ?",
  r"$\num{2}$ environ", r"$\num{0,5}$ environ", r"$\num{1,5}$ environ", r"$\num{4}$ environ",
  "On divise la plus grande résistance par la plus petite : 100 ÷ 50 = 2. Un ROS n'est jamais inférieur à 1, ce qui élimine d'emblée une réponse.", 4),
 (r"Un émetteur délivre $\qty{50}{\watt}$ à un câble long de $\qty{20}{\meter}$, dont l'affaiblissement est de $\qty{15}{\dB}$ pour $\qty{100}{\meter}$. Quelle puissance parvient à l'antenne ?",
  q("25", r"\watt"), q("35", r"\watt"), q("47", r"\watt"), q("12,5", r"\watt"),
  r"Pertes : $15 \times 20 \div 100 = \qty{3}{\dB}$, soit la moitié de la puissance. On ne soustrait jamais des décibels à des watts : c'est l'erreur qui donne $\qty{47}{\watt}$.", 11),
 (r"Quelle est la longueur totale d'un dipôle demi-onde en fil, taillé pour $\qty{7,1}{\mega\hertz}$ ?",
  r"Environ $\qty{20}{\meter}$", r"Environ $\qty{10}{\meter}$", r"Environ $\qty{40}{\meter}$", r"Environ $\qty{5}{\meter}$",
  r"$\lambda = 300 \div \num{7,1} \approx \qty{42,3}{\meter}$, la demi-onde fait $\qty{21,1}{\meter}$, et le facteur $\num{0,95}$ la ramène à $\qty{20}{\meter}$. Un brin seul mesure $\qty{10}{\meter}$.", 4),
 ("Dans une antenne Yagi, quel élément est relié à la ligne d'alimentation ?",
  "Le radiateur", "Le réflecteur", "Le premier directeur", "Le dernier directeur",
  "Réflecteur et directeurs sont des éléments parasites : l'onde du radiateur y induit des courants, sans aucune liaison.", 4),
 ("Quel mot épelle-t-on « Mike Oscar Roméo Sierra Écho » ?",
  "MORSE", "NORSE", "MORTE", "MORUE",
  "M, O, R, S, E. N se dirait November, T Tango et U Uniform.", 5),
 ("Quelle question pose-t-on avec le code « QRM? » ?",
  "Êtes-vous brouillé ?", "Êtes-vous troublé par des parasites ?", "La force de mes signaux varie-t-elle ?", "Êtes-vous occupé ?",
  "Les trois autres questions sont, dans l'ordre, QRN, QSB et QRL. QRM vient d'une autre station, QRN de parasites.", 5),
]

T1 = [
 ("Quelle région de l'ionosphère absorbe, de jour, les fréquences les plus basses des ondes courtes ?",
  "La région D", "La région E", "La région F1", "La région F2",
  r"La région D disparaît la nuit : les bandes des $\num{160}$ et $\qty{80}{\meter}$ s'ouvrent alors aux grandes distances.", 11),
 (r"Quelle longueur donne-t-on à un quart d'onde de câble coaxial, de coefficient de vélocité $\num{0,66}$, à $\qty{50}{\mega\hertz}$ ?",
  q("0,99", r"\meter"), q("1,50", r"\meter"), q("1,98", r"\meter"), q("2,27", r"\meter"),
  r"$\lambda = 300 \div 50 = \qty{6}{\meter}$, le quart fait $\qty{1,50}{\meter}$, et $\num{1,50} \times \num{0,66} = \qty{0,99}{\meter}$. Diviser par $\num{0,66}$ au lieu de multiplier donne $\qty{2,27}{\meter}$ : or un câble est toujours plus court que la valeur dans le vide.", 11),
 ("En espace libre, de combien augmente l'affaiblissement quand la distance est multipliée par quatre ?",
  q("12", r"\dB"), q("6", r"\dB"), q("4", r"\dB"), q("40", r"\dB"),
  r"Chaque doublement de la distance ajoute $\qty{6}{\dB}$, et multiplier par quatre, c'est doubler deux fois.", 11),
 (r"Le primaire d'un transformateur compte 1000 spires et reçoit $\qty{230}{\volt}$. Quelle tension délivre à vide un secondaire de 60 spires ?",
  q("13,8", r"\volt"), q("3,8", r"\volt"), q("23", r"\volt"), q("60", r"\volt"),
  r"Les tensions sont dans le rapport des spires : $230 \times 60 \div 1000 = \qty{13,8}{\volt}$.", 7),
 (r"Un filtre passe-bas est formé d'une résistance de $\qty{1}{\kilo\ohm}$ et d'un condensateur de $\qty{100}{\nano\farad}$. Quelle est sa fréquence de coupure ?",
  r"Environ $\qty{1,6}{\kilo\hertz}$", r"Environ $\qty{10}{\kilo\hertz}$", r"Environ $\qty{160}{\hertz}$", r"Environ $\qty{16}{\kilo\hertz}$",
  r"$f_\mathrm{c} = 1 \div (2\pi R C)$, avec $R C = 1000 \times \num{1e-7} = \num{1e-4}$. Oublier le $2\pi$ donne $\qty{10}{\kilo\hertz}$.", 8),
 (r"Une bobine de $\qty{1}{\micro\henry}$ et un condensateur de $\qty{25}{\pico\farad}$ forment un circuit résonant. Quelle est sa fréquence de résonance ?",
  r"Environ $\qty{32}{\mega\hertz}$", r"Environ $\qty{3,2}{\mega\hertz}$", r"Environ $\qty{200}{\mega\hertz}$", r"Environ $\qty{320}{\mega\hertz}$",
  r"Formule de Thomson : $L C = \num{2,5e-17}$, sa racine vaut $\num{5e-9}$, et $f_0 = 1 \div (2\pi \times \num{5e-9}) \approx \qty{31,8}{\mega\hertz}$. Oublier le $2\pi$ donne $\qty{200}{\mega\hertz}$.", 8),
 (r"Quelle puissance dissipe une résistance de $\qty{60}{\ohm}$ soumise à une tension continue de $\qty{12}{\volt}$ ?",
  q("2,4", r"\watt"), q("0,2", r"\watt"), q("5", r"\watt"), q("720", r"\watt"),
  r"$P = U^2 \div R = 144 \div 60 = \qty{2,4}{\watt}$. La valeur $\num{0,2}$ est celle du courant, en ampères.", 6),
 (r"Combien de temps une batterie de $\qty{7}{\ampere\hour}$ peut-elle alimenter, en théorie, un récepteur qui consomme $\qty{350}{\milli\ampere}$ ?",
  q("20", r"\hour"), q("2", r"\hour"), q("2,45", r"\hour"), q("50", r"\hour"),
  r"On divise la capacité par le courant, exprimé en ampères : $7 \div \num{0,35} = \qty{20}{\hour}$.", 6),
 (r"Un générateur a une tension à vide de $\qty{9}{\volt}$ et une résistance interne de $\qty{1}{\ohm}$. Quelle tension trouve-t-on aux bornes d'une charge de $\qty{8}{\ohm}$ ?",
  q("8", r"\volt"), q("9", r"\volt"), q("7,2", r"\volt"), q("1", r"\volt"),
  r"Le courant vaut $9 \div (1 + 8) = \qty{1}{\ampere}$. La résistance interne en retient $\qty{1}{\volt}$, il reste $\qty{8}{\volt}$ à la charge.", 6),
 ("Sur le synoptique d'émetteur de la figure [ref:harec_x_synoptique], quel est le rôle de l'étage 7 ?",
  "Affaiblir les harmoniques produites par l'amplificateur HF", "Produire la porteuse", "Imprimer le signal BF sur la porteuse", "Amplifier le signal du microphone",
  "L'étage 7 est le filtre passe-bas de sortie. La porteuse vient de l'oscillateur (4), la modulation se fait en 3, et l'amplificateur BF porte le numéro 2.", 10,
  "[picture:735:harec_x_synoptique:Synoptique d'un émetteur, question TE110]"),
 (r"Un récepteur superhétérodyne reçoit $\qty{7,1}{\mega\hertz}$ avec une fréquence intermédiaire de $\qty{9}{\mega\hertz}$. Quelle fréquence peut avoir son oscillateur local ?",
  q("16,1", r"\mega\hertz"), q("9", r"\mega\hertz"), q("7,1", r"\mega\hertz"), q("25,1", r"\mega\hertz"),
  r"La fréquence intermédiaire est l'écart entre l'oscillateur et la fréquence reçue : $\num{16,1} - \num{7,1} = \qty{9}{\mega\hertz}$. La valeur $\qty{25,1}{\mega\hertz}$ est celle de la fréquence image.", 9),
 (r"Quelle est la réactance d'un condensateur de $\qty{100}{\pico\farad}$ à $\qty{3,2}{\mega\hertz}$ ?",
  r"Environ $\qty{500}{\ohm}$", r"Environ $\qty{50}{\ohm}$", r"Environ $\qty{3100}{\ohm}$", r"Environ $\qty{5000}{\ohm}$",
  r"$X_C = 1 \div (2\pi f C) = 1 \div (2\pi \times \num{3,2e6} \times \num{1e-10}) \approx \qty{497}{\ohm}$. Oublier le $2\pi$ donne environ $\qty{3100}{\ohm}$.", 7),
 (r"Trois condensateurs de $\qty{30}{\nano\farad}$ sont montés en série. Quelle est la capacité de l'ensemble ?",
  q("10", r"\nano\farad"), q("30", r"\nano\farad"), q("90", r"\nano\farad"), q("270", r"\nano\farad"),
  r"En série, des condensateurs identiques se divisent : $30 \div 3 = \qty{10}{\nano\farad}$. C'est en parallèle qu'ils s'ajoutent.", 8),
 (r"On alimente sous $\qty{5}{\volt}$ une diode électroluminescente dont la tension de seuil est de $\qty{2}{\volt}$. Quelle résistance placer en série pour un courant de $\qty{20}{\milli\ampere}$ ?",
  q("150", r"\ohm"), q("250", r"\ohm"), q("100", r"\ohm"), q("350", r"\ohm"),
  r"La résistance ne reçoit que $5 - 2 = \qty{3}{\volt}$ : $3 \div \num{0,02} = \qty{150}{\ohm}$. Oublier la tension de la diode donne $\qty{250}{\ohm}$.", 7),
 (r"Un transistor a un gain en courant $B = 100$. Son courant de base est de $\qty{0,2}{\milli\ampere}$. Que vaut son courant de collecteur ?",
  q("20", r"\milli\ampere"), q("2", r"\milli\ampere"), q("200", r"\milli\ampere"), q("0,002", r"\milli\ampere"),
  r"$I_\mathrm{C} = B \cdot I_\mathrm{B} = 100 \times \num{0,2} = \qty{20}{\milli\ampere}$.", 7),
 ("Quel est le rôle de la commande automatique de gain (CAG) d'un récepteur ?",
  "Garder un volume à peu près constant quand la force du signal varie", "Garder l'oscillateur local sur sa fréquence", "Couper le bruit lorsque aucun signal n'est reçu", "Limiter la puissance de l'étage final",
  "Elle réduit le gain des étages HF et FI quand le signal se renforce. Couper le bruit est le rôle du silencieux ; limiter la puissance d'un émetteur, celui de l'ALC.", 9),
 (r"Une tension sinusoïdale a une valeur de crête de $\qty{325}{\volt}$. Quelle est sa valeur efficace ?",
  r"Environ $\qty{230}{\volt}$", r"Environ $\qty{163}{\volt}$", r"Environ $\qty{460}{\volt}$", r"Environ $\qty{650}{\volt}$",
  r"$325 \div \num{1,414} \approx \qty{230}{\volt}$ : c'est la tension du secteur. $\qty{650}{\volt}$ est la valeur crête à crête.", 6),
 (r"Sur un oscilloscope réglé à $\qty{5}{\micro\second}$ par division, une période occupe quatre divisions. Quelle est la fréquence du signal ?",
  q("50", r"\kilo\hertz"), q("200", r"\kilo\hertz"), q("20", r"\kilo\hertz"), q("5", r"\kilo\hertz"),
  r"La période dure $4 \times 5 = \qty{20}{\micro\second}$, et $f = 1 \div T = \qty{50}{\kilo\hertz}$.", 12),
 (r"Deux résistances de $\qty{100}{\ohm}$ sont en parallèle, et l'ensemble est en série avec une résistance de $\qty{50}{\ohm}$. Quelle est la résistance totale ?",
  q("100", r"\ohm"), q("250", r"\ohm"), q("40", r"\ohm"), q("33", r"\ohm"),
  r"Les deux résistances en parallèle valent $100 \div 2 = \qty{50}{\ohm}$, auxquels s'ajoutent les $\qty{50}{\ohm}$ en série.", 8),
 ("Les anneaux d'une résistance sont, dans l'ordre, jaune, violet, rouge et or. Quelle est sa valeur ?",
  r"$\qty{4,7}{\kilo\ohm}$ à 5 % près", r"$\qty{47}{\kilo\ohm}$ à 5 % près", r"$\qty{4,7}{\kilo\ohm}$ à 10 % près", r"$\qty{470}{\ohm}$ à 10 % près",
  r"Jaune 4, violet 7, rouge $\times 100$ : $47 \times 100 = \qty{4700}{\ohm}$. L'or donne une tolérance de 5 %, l'argent de 10 %.", 7),
]

R2 = [
 ("Quel chiffre porte un nouvel indicatif personnel délivré aujourd'hui en France continentale ?",
  "Le 4", "Le 0", "Le 1", "Le 7",
  "Depuis avril 2012, tout nouvel indicatif personnel est en F4 suivi de trois lettres. Le 0 est celui de l'ex-classe 3, le 1 celui de l'ex-classe 2, le 7 est en réserve.", 2),
 ("Quel pays emploie le préfixe ON ?",
  "La Belgique", "Les Pays-Bas", "La Norvège", "L'Autriche",
  "Les Pays-Bas ont PA, la Norvège LA, l'Autriche OE.", 1),
 ("Que signifient les lettres /MM ajoutées à un indicatif ?",
  "La station est mobile maritime, hors des eaux territoriales.", "La station est mobile terrestre.", "La station est portable, hors de l'adresse déclarée.", "La station est exploitée par deux opérateurs.",
  "/M désigne la station mobile terrestre, /P la station portable.", 2),
 ("Un radioamateur d'un autre pays de l'Union européenne s'installe en France pour plus de trois mois. Par quelle lettre commence le suffixe de son indicatif français ?",
  "V", "W", "K", "Z",
  "V pour l'Union européenne, et W pour les pays liés à la France par un accord de réciprocité. K désigne un radio-club, Z un relais ou une balise.", 2),
 ("Quelle est la durée maximale de la suspension d'un indicatif prononcée comme sanction ?",
  "Trois ans", "Un an", "Deux ans", "Dix ans",
  "Dix ans est la durée maximale de la suspension demandée par le titulaire lui-même. La sanction la plus lourde est la révocation.", 2),
 ("Quel délai doit s'écouler avant de se représenter après un échec à l'examen ?",
  "Deux mois", "Quinze jours", "Six mois", "Un an",
  "C'est l'article 2 de l'arrêté du 21 septembre 2000 modifié. Un an est la durée pendant laquelle une épreuve réussie reste acquise.", 2),
 (r"Deux signaux forts sont présents sur $\num{144,300}$ et $\qty{144,350}{\mega\hertz}$. Sur quelles fréquences tombent les produits d'intermodulation du troisième ordre les plus gênants ?",
  r"$\num{144,250}$ et $\qty{144,400}{\mega\hertz}$", r"$\num{144,200}$ et $\qty{144,450}{\mega\hertz}$", r"$\num{144,325}$ et $\qty{144,375}{\mega\hertz}$", r"$\num{0,050}$ et $\qty{288,650}{\mega\hertz}$",
  r"$2 f_1 - f_2$ et $2 f_2 - f_1$ : les produits encadrent les deux signaux, à la distance qui les sépare, ici $\qty{50}{\kilo\hertz}$. La différence et la somme sont des produits du deuxième ordre, loin de la bande.", 3),
 ("Quelle classe d'émission désigne la téléphonie en modulation de fréquence ?",
  "F3E", "A3E", "G3E", "F1B",
  "F pour la fréquence, 3 pour un signal analogique, E pour la téléphonie. G3E est la modulation de phase, et F1B une télégraphie automatique.", 2),
 ("Dans une classe d'émission, que décrit le deuxième caractère, le chiffre ?",
  "La nature du signal qui module la porteuse", "Le type de modulation de la porteuse", "Le type d'information transmise", "La largeur de bande nécessaire",
  "La première lettre décrit la modulation, la seconde lettre l'information transmise. La largeur de bande se note devant la classe.", 2),
 (r"Quelle puissance maximale est autorisée en France continentale dans la bande de $\num{14000}$ à $\qty{14350}{\kilo\hertz}$ ?",
  r"$\qty{500}{\watt}$ en crête, à la sortie de l'émetteur", r"$\qty{250}{\watt}$ en crête, à la sortie de l'émetteur", r"$\qty{120}{\watt}$ en crête, à la sortie de l'émetteur", r"$\qty{500}{\watt}$ en puissance rayonnée (PIRE)",
  r"$\qty{250}{\watt}$ vaut pour la bande des $\qty{28}{\mega\hertz}$, $\qty{120}{\watt}$ à partir de $\qty{50}{\mega\hertz}$. La limite ne s'exprime en PIRE que sur trois bandes : $\qty{137}{\kilo\hertz}$, $\qty{472}{\kilo\hertz}$ et $\qty{5}{\mega\hertz}$.", 2),
 ("Que prévoit la réglementation sur le codage des transmissions entre stations d'amateur ?",
  "Il est interdit de coder pour obscurcir le sens du message.", "Tout codage est interdit, y compris le Morse.", "Le codage est libre, quel qu'il soit.", "Le chiffrement est permis si les deux stations ont la même clé.",
  "Ce qui est interdit, c'est de cacher le sens. Le Morse, le code Q et les modes numériques à spécification publique restent licites, puisque chacun peut les décoder.", 2),
 (r"Une station fixe a un émetteur de $\qty{20}{\watt}$, un câble qui perd $\qty{3}{\dB}$ et une antenne de $\qty{0}{\dBd}$. Quelle est sa PAR, et que faut-il en faire ?",
  r"$\qty{10}{\watt}$ : la station est déclarée à l'ANFR dans les deux mois.", r"$\qty{10}{\watt}$ : aucune déclaration n'est nécessaire.", r"$\qty{40}{\watt}$ : la station est déclarée à l'ANFR dans les deux mois.", r"$\qty{17}{\watt}$ : aucune déclaration n'est nécessaire.",
  r"Perdre $\qty{3}{\dB}$, c'est perdre la moitié. Le seuil de déclaration d'une station fixe est une PAR de $\qty{5}{\watt}$ : il est dépassé.", 2),
 (r"À quel rapport de puissance correspond un gain de $\qty{23}{\dB}$ ?",
  r"$\num{200}$ environ", r"$\num{23}$ environ", r"$\num{60}$ environ", r"$\num{2000}$ environ",
  r"$23 = 20 + 3$, soit $100 \times 2 = 200$.", 3),
 (r"À quelle gamme appartient la fréquence $\qty{145}{\mega\hertz}$ ?",
  "VHF, ondes métriques", "HF, ondes décamétriques", "UHF, ondes décimétriques", "SHF, ondes centimétriques",
  r"Les VHF vont de $\num{30}$ à $\qty{300}{\mega\hertz}$, soit de $\num{10}$ à $\qty{1}{\meter}$ de longueur d'onde. À $\qty{145}{\mega\hertz}$, elle est d'environ $\qty{2}{\meter}$.", 6),
 (r"On mesure une puissance directe de $\qty{100}{\watt}$ et une puissance réfléchie de $\qty{4}{\watt}$. Que vaut le ROS ?",
  r"$\num{1,5}$ environ", r"$\num{1,04}$ environ", r"$\num{5}$ environ", r"$\num{25}$ environ",
  r"On prend les racines : $(10 + 2) \div (10 - 2) = \num{1,5}$. Diviser directement les puissances donne 25, qui n'a pas de sens ici.", 4),
 (r"Quelle doit être l'impédance caractéristique d'une ligne quart d'onde qui adapte une antenne de $\qty{200}{\ohm}$ à un câble de $\qty{50}{\ohm}$ ?",
  q("100", r"\ohm"), q("125", r"\ohm"), q("150", r"\ohm"), q("250", r"\ohm"),
  r"C'est la moyenne géométrique : $\sqrt{50 \times 200} = \sqrt{10000} = \qty{100}{\ohm}$. La moyenne ordinaire, $\qty{125}{\ohm}$, est le piège.", 4),
 (r"Une antenne de $\qty{10}{\dBi}$ reçoit $\qty{100}{\watt}$. Quelle est la PIRE ?",
  q("1000", r"\watt"), q("1640", r"\watt"), q("610", r"\watt"), q("110", r"\watt"),
  r"$\qty{10}{\dB}$, c'est un facteur 10. Le gain est déjà en $\unit{\dBi}$, il n'y a donc rien à convertir : $\qty{1640}{\watt}$ serait la PIRE pour un gain de $\qty{10}{\dBd}$, et $\qty{610}{\watt}$ est la PAR.", 4),
 ("Quelle est l'impédance d'une antenne ground-plane dont les radians sont horizontaux ?",
  r"Environ $\qty{37}{\ohm}$", r"Environ $\qty{75}{\ohm}$", r"Environ $\qty{300}{\ohm}$", r"Environ $\qty{2500}{\ohm}$",
  r"C'est la moitié de celle du dipôle. Incliner les radians d'environ $\qty{45}{\degree}$ la porte vers $\qty{50}{\ohm}$. $\qty{300}{\ohm}$ correspond au dipôle replié, $\qty{2500}{\ohm}$ au demi-onde alimenté en bout.", 4),
 ("Comment épelle-t-on le mot QUAI ?",
  "Québec Uniform Alfa India", "Québec Union Alfa Italie", "Quintal Uniform Alfa India", "Québec Uniform Anatole India",
  "Union, Italie, Quintal et Anatole ne sont pas dans la table d'épellation de l'examen.", 5),
 ("Par quel code demande-t-on à un correspondant de diminuer sa puissance d'émission ?",
  "QRP", "QRO", "QRT", "QRX",
  "QRO demande de l'augmenter, QRT de cesser la transmission, et QRX annonce l'heure à laquelle on rappellera.", 5),
]

T2 = [
 (r"La fréquence critique de la région F2 est de $\qty{6}{\mega\hertz}$. Quelle est la MUF pour un angle de rayonnement de $\qty{45}{\degree}$ ?",
  r"Environ $\qty{8,5}{\mega\hertz}$", r"Environ $\qty{4,2}{\mega\hertz}$", r"Environ $\qty{6}{\mega\hertz}$", r"Environ $\qty{12}{\mega\hertz}$",
  r"$6 \div \sin(\qty{45}{\degree}) = 6 \div \num{0,707} \approx \qty{8,5}{\mega\hertz}$, calculatrice en degrés. La MUF est toujours supérieure à la fréquence critique : $\qty{4,2}{\mega\hertz}$ est exclu d'emblée.", 11),
 ("Qu'appelle-t-on zone de silence ?",
  "La zone trop éloignée pour l'onde de sol et trop proche pour l'onde d'espace", "La zone où l'émission radio est interdite", "La zone située au-delà du premier saut", "La zone d'ombre située derrière une antenne directive",
  "On n'y entend rien, alors que des stations plus proches et des stations plus lointaines reçoivent le signal.", 11),
 ("Que trouve-t-on aux extrémités d'un dipôle demi-onde à la résonance ?",
  "Un courant nul et une tension maximale", "Un courant maximal et une tension nulle", "Un courant et une tension maximaux", "Un courant et une tension nuls",
  "Le courant ne peut pas aller plus loin que le bout du fil. Au centre, c'est l'inverse : courant maximal, tension minimale, donc impédance basse.", 11),
 (r"Un amplificateur opérationnel est monté en inverseur, avec une résistance d'entrée de $\qty{1}{\kilo\ohm}$ et une résistance de contre-réaction de $\qty{22}{\kilo\ohm}$. Quelle est la tension de sortie pour $\qty{+10}{\milli\volt}$ à l'entrée ?",
  q("-220", r"\milli\volt"), q("+220", r"\milli\volt"), q("+230", r"\milli\volt"), q("-22", r"\milli\volt"),
  r"Le gain est $-22 \div 1 = -22$. Le montage non inverseur donnerait $1 + 22 = 23$, soit $\qty{+230}{\milli\volt}$.", 8),
 (r"Un circuit accordé sur $\qty{14}{\mega\hertz}$ a une bande passante de $\qty{280}{\kilo\hertz}$. Quel est son facteur de qualité ?",
  r"$\num{50}$ environ", r"$\num{5}$ environ", r"$\num{20}$ environ", r"$\num{392}$ environ",
  r"$Q = f_0 \div B$, dans la même unité : $14000 \div 280 = 50$.", 8),
 (r"Quel rapport de spires doit avoir un transformateur qui adapte $\qty{200}{\ohm}$ à $\qty{50}{\ohm}$ ?",
  "2 pour 1", "4 pour 1", "8 pour 1", "16 pour 1",
  "Les impédances sont dans le rapport 4, et le rapport des spires en est la racine carrée : 2.", 7),
 (r"Un émetteur consomme $\qty{20}{\ampere}$ sous $\qty{13,8}{\volt}$ et délivre $\qty{110}{\watt}$. Quelle puissance dissipe-t-il en chaleur ?",
  q("166", r"\watt"), q("276", r"\watt"), q("386", r"\watt"), q("40", r"\watt"),
  r"Il absorbe $\num{13,8} \times 20 = \qty{276}{\watt}$ et en rend 110 : le reste, $\qty{166}{\watt}$, chauffe. Son rendement est d'environ 40 %.", 3),
 (r"Un cordon d'alimentation a une résistance totale de $\qty{50}{\milli\ohm}$. Quelle tension y perd-on quand il est parcouru par $\qty{20}{\ampere}$ ?",
  q("1", r"\volt"), q("0,1", r"\volt"), q("2,5", r"\volt"), q("0,4", r"\volt"),
  r"$U = R \cdot I = \num{0,05} \times 20 = \qty{1}{\volt}$. Sous $\qty{13,8}{\volt}$, l'émetteur n'en reçoit donc plus que $\num{12,8}$.", 6),
 (r"Un courant de $\qty{2}{\ampere}$ circule pendant 30 minutes. Quelle quantité d'électricité a-t-il transportée ?",
  r"$\qty{1}{\ampere\hour}$, soit $\qty{3600}{\coulomb}$", r"$\qty{1}{\ampere\hour}$, soit $\qty{60}{\coulomb}$", r"$\qty{4}{\ampere\hour}$, soit $\qty{14400}{\coulomb}$", r"$\qty{60}{\ampere\hour}$, soit $\qty{3600}{\coulomb}$",
  r"$Q = I \cdot t$ : $2 \times \num{0,5} = \qty{1}{\ampere\hour}$, ou $2 \times 1800 = \qty{3600}{\coulomb}$, le temps étant alors en secondes.", 6),
 (r"Le récepteur de la figure [ref:harec_x_superheterodyne] est accordé sur $\qty{7,000}{\mega\hertz}$. Quelle est sa fréquence image ?",
  q("7,910", r"\mega\hertz"), q("7,455", r"\mega\hertz"), q("6,090", r"\mega\hertz"), q("6,545", r"\mega\hertz"),
  r"L'oscillateur variable travaille au-dessus de la fréquence reçue, à $\qty{7,455}{\mega\hertz}$. L'image est de l'autre côté de l'oscillateur, à deux fois la fréquence intermédiaire : $\num{7,000} + 2 \times \num{0,455} = \qty{7,910}{\mega\hertz}$.", 9,
  "[picture:913:harec_x_superheterodyne:Récepteur superhétérodyne, question TE210]"),
 (r"Un oscillateur de $\qty{24}{\mega\hertz}$ est suivi d'un doubleur, puis d'un tripleur. Quelle fréquence obtient-on ?",
  q("144", r"\mega\hertz"), q("120", r"\mega\hertz"), q("72", r"\mega\hertz"), q("48", r"\mega\hertz"),
  r"Les facteurs se multiplient, ils ne s'ajoutent pas : $24 \times 2 \times 3 = \qty{144}{\mega\hertz}$.", 10),
 (r"Quelle est la réactance d'une bobine de $\qty{10}{\micro\henry}$ à $\qty{16}{\mega\hertz}$ ?",
  r"Environ $\qty{1}{\kilo\ohm}$", r"Environ $\qty{160}{\ohm}$", r"Environ $\qty{100}{\ohm}$", r"Environ $\qty{10}{\kilo\ohm}$",
  r"$X_L = 2\pi f L = 2\pi \times \num{16e6} \times \num{1e-5} \approx \qty{1005}{\ohm}$. Oublier le $2\pi$ donne $\qty{160}{\ohm}$.", 7),
 (r"Quelle est la constante de temps d'une résistance de $\qty{10}{\kilo\ohm}$ et d'un condensateur de $\qty{100}{\micro\farad}$ ?",
  q("1", r"\second"), q("0,1", r"\second"), q("10", r"\second"), q("1", r"\milli\second"),
  r"$R \cdot C = \num{1e4} \times \num{1e-4} = \qty{1}{\second}$. Au bout de ce temps, le condensateur est chargé à environ 63 %.", 7),
 ("Quelle classe d'amplification ne convient pas à un signal BLU ?",
  "La classe C", "La classe A", "La classe AB", "La classe B en push-pull",
  "La BLU demande un amplificateur linéaire. La classe C déforme l'enveloppe : elle est réservée aux signaux d'amplitude constante, comme la FM ou la télégraphie.", 8),
 ("Quel montage à transistor a une impédance d'entrée élevée, une impédance de sortie faible et un gain en tension voisin de 1 ?",
  "Le collecteur commun", "L'émetteur commun", "La base commune", "Le push-pull de classe C",
  "On l'appelle aussi émetteur suiveur : il sert à adapter une haute impédance à une basse.", 7),
 ("De quoi a besoin le détecteur de produit d'un récepteur BLU ?",
  "D'un oscillateur (BFO) qui remplace la porteuse supprimée", "D'un limiteur d'amplitude", "D'un discriminateur de Foster-Seeley", "D'une simple diode suivie d'un condensateur",
  "Le limiteur et le discriminateur servent à la FM. La diode suivie d'un condensateur est le détecteur d'enveloppe de l'AM.", 9),
 (r"Une résistance de $\qty{30}{\ohm}$ est en série avec une réactance inductive de $\qty{40}{\ohm}$. Quelle est l'impédance de l'ensemble ?",
  q("50", r"\ohm"), q("70", r"\ohm"), q("10", r"\ohm"), q("35", r"\ohm"),
  r"$Z = \sqrt{30^2 + 40^2} = \sqrt{2500} = \qty{50}{\ohm}$. Une résistance et une réactance ne s'additionnent pas directement, car leurs tensions sont déphasées de $\qty{90}{\degree}$.", 7),
 (r"Une tension sinusoïdale de $\qty{100}{\volt}$ en valeur de crête est appliquée à une résistance de $\qty{50}{\ohm}$. Quelle puissance y est dissipée ?",
  q("100", r"\watt"), q("200", r"\watt"), q("50", r"\watt"), q("141", r"\watt"),
  r"$P = \hat{U}^2 \div (2R) = 10000 \div 100 = \qty{100}{\watt}$. Prendre la valeur de crête pour une valeur efficace donne le double, $\qty{200}{\watt}$.", 6),
 (r"Deux résistances en série, $R_1 = \qty{1}{\kilo\ohm}$ et $R_2 = \qty{3}{\kilo\ohm}$, sont alimentées sous $\qty{12}{\volt}$. Quelle tension mesure-t-on aux bornes de $R_2$ ?",
  q("9", r"\volt"), q("3", r"\volt"), q("4", r"\volt"), q("8", r"\volt"),
  r"$U_2 = 12 \times 3 \div (1 + 3) = \qty{9}{\volt}$. La plus grande résistance prend la plus grande part de la tension ; $\qty{3}{\volt}$ est la tension aux bornes de $R_1$.", 8),
 (r"Quels sont les trois premiers anneaux d'une résistance de $\qty{220}{\ohm}$ ?",
  "Rouge, rouge, marron", "Rouge, rouge, rouge", "Rouge, rouge, noir", "Rouge, noir, marron",
  r"$220 = 22 \times 10$ : rouge 2, rouge 2, marron $\times 10$. Un troisième anneau rouge donnerait $\qty{2,2}{\kilo\ohm}$, un noir $\qty{22}{\ohm}$.", 7),
]

SERIES = [("RE1", R1, "blanc1_reglementation", "corrige1_reglementation"),
          ("TE1", T1, "blanc1_technique", "corrige1_technique"),
          ("RE2", R2, "blanc2_reglementation", "corrige2_reglementation"),
          ("TE2", T2, "blanc2_technique", "corrige2_technique")]

INTRO = {
 "R": "**20 questions, 15 minutes.** Une seule réponse est juste. Une bonne réponse vaut 1 point ; une mauvaise réponse et une absence de réponse valent 0. Il faut au moins 10 sur 20.",
 "T": "**20 questions, 30 minutes.** Même règle : une seule réponse juste, 1 point par bonne réponse, aucun point retiré. Il faut au moins 10 sur 20, sans compensation avec l'autre épreuve.",
}
ENTETE = "% Fichier PRODUIT par harec/examens.py : ne pas modifier ici.\n\n"


def lettre(numero):
    """Même tirage que build_book.QuestionBuilder.build() (v0.34)."""
    ordre = [0, 1, 2, 3]
    random.Random(hashlib.sha256(numero.encode("utf-8")).hexdigest()).shuffle(ordre)
    return "ABCD"[ordre.index(0)]


def produire():
    fichiers, epreuves = {}, []
    for prefixe, serie, blanc, corrige in SERIES:
        assert len(serie) == 20, (prefixe, len(serie))
        numeros = [f"{prefixe}{i:02d}" for i in range(1, 21)]
        questions, md, comm = [], [INTRO[prefixe[0]]], []
        for n, item in zip(numeros, serie):
            enonce, a, b, c, d, texte, chapitre = item[:7]
            assert len({a, b, c, d}) == 4, f"{n} : réponses en double"
            questions.append({"number": n, "class": "HAREC", "question": enonce,
                              "answer_a": a, "answer_b": b, "answer_c": c, "answer_d": d})
            if len(item) > 7:
                md.append(f"<margin>\n{item[7]}\n</margin>")
            md.append(f"[question:{n}]")
            comm.append(f"**{n} — {lettre(n)}.** {texte} *(chapitre{NB}{chapitre})*")
        epreuves.append({"title": f"Examen blanc {prefixe}", "questions": questions})
        fichiers[f"sections/harec_{blanc}.md"] = ENTETE + "\n\n".join(md) + "\n"
        grille = ["| c: Question | c: Réponse | c: Question | c: Réponse |"]
        for i in range(10):
            grille.append(f"| {numeros[i]} | **{lettre(numeros[i])}** "
                          f"| {numeros[i + 10]} | **{lettre(numeros[i + 10])}** |")
        nom = {"R": "réglementation", "T": "technique"}[prefixe[0]]
        grille.append(f"[table:harec_grille_{prefixe.lower()}:Examen blanc {prefixe[2]}, {nom} — grille des réponses]")
        fichiers[f"sections/harec_{corrige}.md"] = (
            ENTETE + "\n".join(grille) + "\n\n" + "\n\n".join(comm) + "\n")
    fichiers["questions/examens-blancs.json"] = json.dumps(
        {"sections": [{"title": "Examens blancs", "sections": epreuves}]},
        ensure_ascii=False, indent=1) + "\n"
    return fichiers


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ecarts = 0
    for nom, texte in produire().items():
        chemin = ICI / nom
        if "--verifier" in sys.argv:
            if not chemin.exists() or chemin.read_text(encoding="utf-8") != texte:
                ecarts += 1
                print(f"!! {nom} ne correspond plus à examens.py")
        else:
            chemin.write_text(texte, encoding="utf-8", newline="\n")
            print(f"écrit : {nom}")
    for prefixe, *_ in SERIES:
        s = "".join(lettre(f"{prefixe}{i:02d}") for i in range(1, 21))
        print(prefixe, s, {c: s.count(c) for c in "ABCD"})
    sys.exit(1 if ecarts else 0)


if __name__ == "__main__":
    main()
