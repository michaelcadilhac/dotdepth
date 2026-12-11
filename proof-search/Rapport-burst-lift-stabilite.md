# Expansion relationnelle stable et bornitude des automates de distance

**Note de travail — 4 décembre 2026**

Fixons un morphisme surjectif $\mu:A^*\to M$ et posons $\mathcal W=\mathrm{Pol}(\mathcal V)$. Notre question est de savoir si le correctif permet de retrouver l’ordre de preuve de la v1 : **construire une expansion correcte et stable, puis en déduire la complétude par le lemme 18**.

**Bilan.** On sait récupérer une expansion stable après le calcul des paires. Pour en faire un outil de preuve, il suffit de construire des séparateurs contre la table fournie par les tours sonores. La bornitude d’un automate de distance donne un test exact pour une observation finie fixée. À ce stade, elle simplifie le test d’un candidat. Elle ne dispense pas de démontrer qu’un candidat réussit.

## Où interviennent *burst* et *lift* ?

Dans la v1, ces opérations servent au **lemme de correction (lemme 22)**. Pour un mot $u$ sur les générateurs de l'étage $i$, on construit une seule source $\tau_i(u)$ sur l'alphabet de base $M_0$. Chaque valeur $m$ de la composante droite obtenue admet alors un témoin supérieur $u_m$ d'image $m$. La source est choisie avant $m$.

- **Burst synchronise à un étage.** Pour un générateur maximal idempotent $x$, chaque paire $(x,y)$ fournit ses propres témoins $u_{xy}\leq_{\mathcal V}v_{xy}$. Le produit des $u_{xy}^{\omega+1}$ a toujours pour valeur $x$ et réserve une occurrence utilisable pour chaque $y$.
- **Lift redescend d'un étage.** Pour chaque lettre $z\in M_{i+1}$, on choisit un mot $w\in K_i^+$ tel que $\triangleright_i(w)=z$. Ce choix de représentants s'étend aux mots. Deux factorisations d'un même élément peuvent donner des mots différents.
- **La composition construit le témoin de base.** On pose $\tau_0=\mathsf{burst}_0$ et $\tau_i=\tau_{i-1}\circ\mathsf{lift}_{i-1}\circ\mathsf{burst}_i$. La question de savoir si l'expansion finale contient toutes les paires est traitée ailleurs, par la voie de la stabilité. [V1, § VIII-A et lemme 22](https://arxiv.org/html/2501.14899v1)

Dans le correctif, le **lemme 12 conserve le burst**. Pour calculer une entrée de projection, plusieurs tests donnent des sources $h_k$ distinctes. Le mot $x=(\prod_k h_k^{\omega+1})^\omega$ permet de traiter leurs demandes à une source commune. Le détail décisif est la liberté de changer les milieux : le burst réalise $J'=FJF$ et l'idempotence $F^2=F$ donne $F\cup FJ'F=F\cup FJF$. L'entrée demandée est ainsi préservée. [Correctif, § VII, équations (11)–(14)](https://chatgpt.com/library?file_id=libfile_0d9ec08167988191b9798495b7d45758&account_id=personal)

La section VII garde le titre *Burst and lift*. Ses sources sont déjà des mots sur le même alphabet $A$ à tous les tours. Le calcul passe d'une présentation de $P_n$ à celle de $P_{n+1}$ par les projections, l'appel aux paires de l'ancien niveau et la génération fermée. On peut parler d'un relèvement de l'information disponible à l'étage suivant. Le texte ne définit plus la substitution $\mathsf{lift}_i$ entre alphabets d'expansions successives. Le théorème 10 intervient séparément pour la complétude.

**Lien avec la bornitude.** Le burst permet de réunir des témoins profinis pour justifier un ajout. L'automate de distance demande si chaque mot d'une fibre est couvert par un monôme sûr avec un nombre uniformément borné de lettres marquées. Le nombre de blocs dans un burst ne borne pas ce coût sur tous les mots. Le pont proposé dans cette note passe par la compression du lemme 11.

## 1. Le changement entre la v1 et le correctif

| | Version originale | Correctif |
|---|---|---|
| Hypothèse | Oracle des $\mathcal V$-paires de monoïdes finis. | $X_e(\mathcal V)$ fournit la génération fermée et des tables de paires entre relations présentées, restreintes aux valeurs idempotentes. |
| Objet | Suite d’expansions $M_{i+1}=\langle\triangleright_i(K_i)\rangle$, où $K_i$ est l’ensemble des maximaux de $M_i$. | Relations $P_n$ entre mots profinis et enregistrements finis, accessibles par leurs projections. |
| Sandwich | La fibre $\rho(e)$ de chaque idempotent doit absorber $\rho(e)\eta(y)\rho(e)$ pour chaque $\mathcal V$-paire $(e,y)$. | À une source idempotente $h$ portant un enregistrement idempotent $(l,F)$, on ajoute, au même $h$, l’enregistrement $(l,F\cup FJF)$ pour les milieux admissibles à $h$. |
| Complétude | Le lemme 18 la déduit de la stabilité. La preuve du lemme 19 devait produire l’expansion stable. | Le théorème 10 remplace une source $x$ par une source $h\equiv_{\mathcal V}x$ portant toutes les entrées demandées de $D(x)$. |

Le *burst* et la synchronisation des témoins figurent déjà dans la v1. Deux distinctions sont importantes. Les maximaux de $M_i$ sont pris parmi tous ses éléments, ce qui diffère de la maximalité parmi les idempotents. Dans le correctif, la stationnarité des tours conserve la source lors d’un enrichissement. Le remplacement de source relève de la conclusion de complétude, équation (7).

## 2. Deux façons de récupérer une expansion

**L’expansion des profils simultanés.** Un élément $(s,F)$ exige $s\in F$ et une source unique d’image $s$ admettant un majorant pour $\mathcal W$ de chaque image dans $F$. Le produit est $(s,F)(t,H)=(st,FH)$. Le graphe donne les paires et les fibres conservent les demandes simultanées utiles au covering. La stabilité peut échouer : pour la base triviale et $\mu(a)=0$ dans $\{1,0\}$ avec zéro absorbant, la stabilité en $(1,\{1\})$ exigerait $0\in\{1\}$. La paire $(1,0)$ est néanmoins portée par $(1,\{1,0\})$.

**L’expansion issue d’une observation ordonnée.** Pour toute famille finie $\mathcal L\subseteq\mathcal W$, soit $\theta$ le produit de ses morphismes syntaxiques ordonnés, les ensembles acceptants étant croissants. Sur $N=\operatorname{im}(\mu,\theta)$, notons $\eta,q$ les projections et posons
$$
\rho(x)=\{\eta(z):q(x)\le q(z)\}.
$$
Réflexivité et compatibilité au produit donnent $\eta(x)\in\rho(x)$ et $\rho(x)\rho(y)\subseteq\rho(xy)$. Pour une $\mathcal V$-paire $(e,y)$ avec $e^2=e$, l’insertion donne $q(e)\le q(e)q(y)q(e)$. Pour $\alpha,\beta\in\rho(e)$, choisissons $z,z'$ d’images $\alpha,\beta$ dont les observations dominent $q(e)$. Alors $q(e)\le q(zyz')$, donc $\alpha\eta(y)\beta\in\rho(e)$. On a la stabilité originale. Pour les paires définies sur l’alphabet de l’expansion, le relèvement des lettres utilise la clôture par morphisme inverse du cadre de la v1. À alphabet fixé, le calcul établit la version relative à $(\mu,\theta)$.

La stabilité vaut pour toute $\mathcal L$. **C’est la correction du graphe qui dépend du choix des langages.** Une fois la table exacte connue, on peut prendre, pour chaque $s$, l’intersection de séparateurs de $\mu^{-1}(s)$ contre ses fibres interdites. Cela donne une expansion correcte et stable a posteriori.

## 3. Le critère qui évite d’invoquer la complétude au départ

Notons $S(s)$ la ligne calculée par les tours sonores pour les paires de $\mu$. Il suffirait de produire, pour chaque $s$, un $K_s\in\mathcal W$ vérifiant
$$
\mu^{-1}(s)\subseteq K_s\subseteq\mu^{-1}(S(s)). \tag{*}
$$
Prenons $\mathcal L=\{K_s:s\in M\}$. Si $\eta(x)=s$ et $q(x)\le q(z)$, un représentant de $x$ appartient à $K_s$, donc un représentant de $z$ aussi. Par $(*)$, $\eta(z)\in S(s)$. On obtient
$$
\operatorname{Graph}(N)\subseteq S\subseteq\mathrm{Pairs}_{\mathcal W}(\mu).
$$
La première inclusion utilise les langages construits, la seconde la sonorité. Dans le cadre original, le lemme 18 fournit l’inclusion inverse par stabilité. La difficulté est donc de produire les $K_s$ contre **la table sonore**, avant de connaître son exactitude.

**Piste par compression.** Par l’équation (10) et la compacité des fibres, on peut choisir une observation finie $\gamma$ de $\mathcal V$ pour laquelle les tours relâchés et les tours réels ont les mêmes lignes non vides au dernier tour. L’idée est de munir chaque morceau d’une forêt de Simon d’un langage $H$ et d’un certificat $\mu(H)\subseteq F$. Deux intervalles d’un même type entourant un milieu non vide de bonne observation $p$ peuvent être couverts par $H L_p H$, où $L_p=\{w:p\le\gamma(w)\}$. L’image de ce langage est contenue dans $F\mu(L_p)F$, le sandwich autorisé à l’observation $p$. Pour des intervalles adjacents, on utilise $HH$. Cette adaptation esquissée du lemme 11 requiert le contrôle des certificats aux feuilles et aux produits, et de la finitude des types à chaque hauteur. Elle conserve l’argument de compression.

## 4. Ce que décide la bornitude

Fixons $\gamma$ et son treillis fini $\mathcal C_\gamma$. Pour un bloc $u$, soit $L(u)$ le plus petit langage du treillis contenant $u$. Sur un mot de $\mu^{-1}(s)$, l’automate choisit une factorisation $u_0a_1u_1\cdots a_ku_k$. Elle est acceptante lorsque le monôme $L(u_0)a_1L(u_1)\cdots a_kL(u_k)$ a toute son image dans $S(s)$. Le coût est $k$. L’état mémorise l’observation du bloc courant et l’ensemble des images déjà accumulées dans $M$.

**Équivalence démontrée.** Un langage $K_s\in\mathrm{Pol}(\mathcal C_\gamma)$ satisfait $(*)$ si et seulement si l’automate accepte toute la fibre et si les coûts minimaux sur cette fibre sont uniformément bornés. Un séparateur fournit une borne par le degré maximal de ses monômes : rétrécir chaque bloc à $L(u_i)$ garde le mot couvert. Réciproquement, il n’existe qu’un nombre fini de monômes de degré borné sur le treillis fini. Réunir ceux dont l’image est autorisée donne $K_s$.

La totalité sur la fibre se vérifie par inclusion de langages réguliers. Le théorème de Hashiguchi décide la bornitude sur le domaine accepté. Les deux vérifications sont nécessaires : un coût borné sur le domaine accepté laisse ouverte la possibilité que certains mots de la fibre soient rejetés.

## 5. Ce qui reste à démontrer

La formulation précise du raccourci recherché est la suivante : **pour une observation assez fine, les fermetures imposées par les tours sonores entraînent que chaque automate couvre sa fibre entière avec un coût borné**. La borne sur les tours compte des enrichissements d’enregistrements. Celle de l’automate compte des lettres marquées dans des mots de longueur arbitraire. Le théorème de bornitude décide la seconde propriété pour un candidat ; il ne déduit pas son succès de la première.

Pour le manuscrit, la construction par observation ordonnée peut déjà être présentée comme un corollaire algébrique. La voie par automate devient une simplification de la preuve si l’on établit cette implication plus directement que par le lemme 11. Sa portée actuelle concerne les paires ordinaires d’un morphisme fixé. Les cibles arbitraires et les projections à valeurs nécessaires à la propagation de $X$ demandent un argument supplémentaire.

## Textes de référence

- [Barloy, Cadilhac, Paperman et Straubing, v1](https://arxiv.org/html/2501.14899v1), définition 14, lemmes 18–19 et section VIII-A. [Notice de retrait](https://arxiv.org/abs/2501.14899).
- [Correctif communiqué le 4 décembre 2026](https://chatgpt.com/library?file_id=libfile_0d9ec08167988191b9798495b7d45758&account_id=personal), sections IV–VIII, théorème 10, lemmes 11–12 et corollaire 16.
- [K. Hashiguchi, *Limitedness theorem on finite automata with distance functions*, 1982](https://www.sciencedirect.com/science/article/pii/0022000082900514).
