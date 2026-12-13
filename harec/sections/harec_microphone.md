% Sources : N/aufbau_sender, E/ssb_2, A/ssb_3 (égaliseur) (traductions
% françaises du corpus 50ohm.de, CC BY 4.0). Types de microphones (thème de
% la banque d'examen, absent de l'annexe et du corpus) : écrits à neuf, à
% faire relire (Sylvain F6DBI).

Le **microphone** [index:Microphone] convertit les ondes sonores en tension BF. C'est le premier étage de l'émetteur de phonie, et sa qualité s'entend jusqu'à l'autre bout de la liaison.

| l: Type | l: Principe |
| dynamique | bobine mobile, aimant |
| à électret | condensateur chargé en permanence |
| piézoélectrique | cristal déformé |
[table:harec_e_microphones:Les principaux types de microphones]

Le **microphone dynamique** [index:Microphone dynamique] , robuste et sans alimentation, est un haut-parleur à l'envers : la voix fait vibrer une membrane solidaire d'une bobine, qui se déplace dans l'entrefer d'un aimant ; une tension y est **induite** (chapitre *Récepteurs*, section *L'amplificateur BF et le haut-parleur*). Le **microphone à électret** [index:Microphone à électret] est un microphone à condensateur : la voix fait varier l'écartement des armatures, donc la capacité, et la tension à ses bornes. Il contient un petit transistor à effet de champ, que l'émetteur alimente par le cordon du micro : petit, sensible, c'est le plus courant aujourd'hui. Le **microphone piézoélectrique**, à cristal, a une impédance très élevée ; on ne le trouve plus que sur des appareils anciens.

---

**Le niveau et l'impédance** du microphone doivent convenir à l'entrée de l'émetteur : on utilise le micro prévu par le constructeur, ou l'on vérifie qu'un autre lui est compatible. Le **gain micro** se règle à l'écoute d'un correspondant ou sur l'indicateur d'ALC (section *ALC et transverteur*) :

* **trop fort**, il sature les étages, élargit le signal (*splatter*) et gêne les voisins ;
* **trop faible**, il module peu l'émetteur, qui délivre moins de puissance.

On parle à quelques centimètres du micro, un peu de côté pour éviter les souffles. Un **égaliseur** rehausse les aigus et atténue les graves, qui ne servent pas l'intelligibilité. Un **compresseur de dynamique** relève les passages faibles de la voix pour augmenter la puissance moyenne, sans dépasser la PEP ; trop poussé, il ajoute du bruit et de la distorsion.

**Ne pas laisser entrer la HF.** Un cordon de micro peut capter la HF de l'antenne voisine : la BF ronfle ou siffle, la modulation se déforme. Cordon blindé, tores de ferrite et bonne terre HF y remédient (chapitre *Brouillages et protections*).
