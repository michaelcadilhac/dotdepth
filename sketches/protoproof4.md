Voici un schéma de preuve partielle pour les demi niveau de la dotdepth.

On repard sur du draft d'Howard et moi qu'on peut trouver ici: 
    https://paperman.name/biblio/DotDepth_partial.pdf


Dans la suite je suppose qu'on a une variété V qui satisfait la propriété suivante:

Lemma (Substitution profinis). On pose x un mot profinis et v <=_V u.
    Alors phi: Profini(A*) -> Profini(A*) défini par prolongement par continuité de la fonction qui a une lettre "a => x"
    On a phi(v) <=_V phi(u)

Commentaire:
    Dans le cas général, c'est faux, mais si V est clos par concatenation, alors pour tout mot profinis u et v avec un nombre
    fini de "a" dedans, ça sera vrai. On peut alors sans doute prolonger cette propriété par continuité et compacité.

    Pour V qui est un membre de la dot-depth, ça semble juste vrai par induction sur la profondeur de point.


Pour le reste de la preuve: 

* M est un monoïde, je note pi_M: M* -> M le morphisme canonique et I ses idempotents.
* V est une variété qui satisfait la substitution profinis (probablement simplement close par concatenation, voire Lemma 1 du draft)
* W = Pol(Dual(V)).



Definitions:

    Une E-decomposition d'un mot u dans M* est une decomposition de la forme x1 e1 x2 e2 ... en xn avec ei dans E(M)
    et xi dans (M-E(M))*. Dans la suite, quand j'écrit un mot u = x1e1...xn, il s'agit toujours de sa E-decomposition.
    
    On fixe P un ensemble de pairs de M (i.e. un sous-monoïde de M^2) et pour x un élément de M, je note P(x) = { y |  (x, y) in E }.
    
    Le calcul naïf de K_E(M) du draft se résume en fait à regarder l'opération:
    
        mu_E: M^* -> 2^M tel que pour u avec x1 e1 x2e2... xn sa E-decomposition, on a mu_E(u) =  mu_E(x1 e1 x2 e2 ... xn) = pi_M(x1 E(e1) x2 E(e2) ... xn) 

     Dans la suite on suppose que E est un ensemble de Pol(Dual(V))-paires qui contient au moins l'identité.



On remarque que sans condition sur E, mu_E est toujours un morphisme car pi_M est un morphisme de monoïde et par définition 2^M en tant que monoïde. 
On pose K_E = Image(mu_E)

T = {(x^w, x^w y x^w) | (y,x) une V-paire}, on retrouve le calcul naïf des paires avec K_T du papier..

Fact. K_E est toujours un sous-monoïde de M^2 qui contient l'identité par hypothèse sur E.


Pour E un ensemeble de W-paire, un temoins de non-tightness de E est un quadruplet (e, u, v, w) tel que
    (e, u), (e, v) dans E, (w, e) une V-paire et (e, uwv) pas dans E.

On les notes NT(E)

Propriété. S'il existe un ensemble E de W-paires tel que NT(E) est vide, alors E est éxactement l'ensemble des W-paires.
Preuve.
    C'est la tightness du papier.

Remark. A priori on ne sait pas si (e, uwv) devrait être une paire ou non.

Theorem. Si K_E n'a pas de temoins de non-tightness alors il est "tight": alors K_E est exactement l'ensemble des W-paires.

On définit 

    h: M* -> M x 2^M 
    h(u) = (pi_M(u), mu_E(u))

Il s'agit d'un morphisme de monoïde.
On note M_E l'image de h.
On note psi: M_E -> M tel que  psi(x, E) = x.


Commentaires:
    M_E va "exploser" M: un élément m de M va être décomposer en toute les manières d'avoir des ensembles données.

Fact. Pour tout (x, X) dans M_E, on a x dans X car on peut prendre la E-decomposition de x et y mettre pour chaque idempotent lui même.

Proposition. Il existe une constante p < |M| tel que pour u=x1e1x2 ... xn in M* "assez grand" tel que h(u)=c alors il existe i_1 < i_2 .. <i_p
        tel que h(u) = h(pi_M(x_1 ... x_{i_1}) e_{i_1} pi_m(...) ...
Preuve: 
    Si on note h(u) = (x, E), alors on substitut séquentiellement les idempotent dans u en choisissant systematiquement les substitution
    qui font grossir l'ensemble. Au plus il y en a |E| qui est un sous ensemble de M. sur U pour obtenir un ensemble de la même taille.



On pose W = Pol(Dual(V)).

De manière général, si on une extension N de M et une V-paire (u, e) dans M, elle se releve en une paire (v, x) dans N et on ne sais pas
si x est idempotent ou non. Ce qui est très embêtant. Ici on montre que sous cette hypothèse, dans M_E, ça suffit à trouver des NT(E) qui sont des
W-paires.

Def. M est V-saturé si pour tout morphisme relationnel surjectif r: M -> N, on a:
   (u, e) est une V-paire avec e idempotent ssi pour tout idempotent e' dans r(e) il existe u' dans r(u) tel que (u', e') est une V-paire.

Proposition. M est V-saturé ssi pour tout (u, e) une V-paire, (u, e) se relève dans le profinis en s,t tel que s =>_V t = t^2.
Preuve.
    Pour tout morphisme relationnel surjectif r: M -> N, il se factorise, ça donne un idempotent "commun" dans M* et un s qui le relève.
    On en extrait une suite qui va converger vers un idempotent.

# Def. M est faiblement V-saturé si pour tout morphisme relationnel surjectif r: M -> N, on a:
#    (u, e) est une V-paire avec e idempotent ss'il existe un idempotent e' dans r(e) et u' dans r(u) tel que (u', e') est une V-paire.
#
#Commentaire:
#    La version forte implique la faible et se comporte mieux : Si M est V-saturé alors toute les extensions de M sont V-saturé.
#    Par contre, elle est plus a propager. Aussi, c'est facile de montrer que si M est V-saturé alors M est faiblement W-saturé (je crois).
#    La faible saturation est suffisante pour la proposition suivante. Ça devrait donner que s'il existe une expansion fortement saturé
#    pour Sigma_1 alors elle est faiblement saturé pour Sigma_2, on peut calculer les paires de Sigma_2 et donc résoudre la séparation pour Sigma_3
#    Bref, on peut escalader deux niveaux avec la forte-saturation. De même, s'il existe une expansion fortement saturé pour Sigma_2 alors on
#    grimpe à Sigma_4 séparation et donc décidabilité de Sigma_5. Ceci étant dit, j'espère que l'existence d'une expensions W-saturé marche.
#    Ça serait juste mieux :D

Proposition.
    Si M est V-saturé et E un ensemble de W-paires de M.
    Alors pour tout (e, u, v, w) dans NT(E), (e, uwv) est une W-paires de M.
Preuve.

    On considère le profinis sur M^* et on pose s et t deux mots profinis tel que:
        t <=_V s avec t^2 = t 

    On considère M_E et on va montrer qu'on peux construire t'^2 = t'<= s' et u', v'
    tq u' <=_W t', v' <=_W t' et u' s'envoie sur u et v sur v.

    On pose h(t) = e'.
        
    On fixe pour chaque W-paires (u, e) de E une paire profinis U <=_W E_u.

    On considère le morphisme profinis phi: Profinis(M*)->Profinis(M*)
    qui a un idempotent e de M associe  le produit E_{u1} .... E_{un}
        avec u1 ... un l'énumération de E(u) = {u | (u, e) est dans E}

    On remarque que par le Lemme de substitution profinis, t'=phi(t) <=_V phi(s)=s' et que
        phi(t^2) = phi(t)^2 = phi(t) 

    On pose Q_i une suite d'élément de M^* tel que h(Q_i) = e' et limit Q_i = t.

    Par la proposition précédante, on peut trouver une décomposition:

        Q_i = y1 f1^i y2 f1^i ... yp avec p < |M|.

   Tel que h(Q_i) = h(pi_M(y1) f1^i ...)

   Quitte à extraire une sous-séquence, on peut supposer qu'il existe (fj) tel que pour tout i fj^i = fj.

   Par ailleurs Qi se découpe en p morceaux Y^i_1 ... T^i_p qui par compacité converge vers Y_1 f1 Y_2 f2 ... Y_p = t

   Et on pose Qi' = phi(Qi) qui par continuité converge vers t'. Par construction, Qi' = Y_1' phi(f1)Y_2'...
   avec phi(f1) = F_u1 ... F_un relevement d'idempotent 
                   
   Par construction, il existe (fi, ai) et (fi, bi)  des paires de E tel que 

            u = pi_M(y1 ai y2 ... )
            v = pi_M(y1 bi y2 ... )

   Il existe par ailleurs Ai et Fi des relvement des paires de E avec Fi qui apparait dans phi(fi)=xi Fi yi.
   Donc:
        Qi' = Y_1' x1 F1 y1 Y_2' x2 F1 y2 ... >=_W Y_1' x1 A1 y1 Y_2' x2 A2 y2... = Ui 

    De même pour V, (fi, bi) se relève en deux mots profinis Gi <=_V Bi avec Gi qui apparait dans phi(fi)=pi Gi qi

       Qi' = .....      >=_W  Y_1' p1 G1 q1 Y_2' p2 G2 q2 ... = Vi

  On pose U[V] un point d'accumulation de Ui [Vi] et on remarque que:
    * par continuité de pi_M: pi_M(U) = u et pi_M(V) = v
    * t' =>_W U et t' =>_W V

  On peut tout assembler.

  On a t' idempotent et t' <=_V s' donc 
     Us'V  <=_W t' s' t' <=_W t'

  et donc la projection par (Pi_M(t'), Pi_M(Us'V)) = (e, uwv) est une W-Paire de M.
  (OUF)



Pour M un monoïde on construit une suite Ti comme suite:
    - T0 = T
    - T_{i+1} = cloture par produit de Ti et de NT(Ti)

Il existe un n tel que Tn = T_{n+1}. Dans la sutie on note NT = Tn

Fact. Si M est V-saturé, alors NT est exactement l'ensemble des W-paire de M.
Preuve.
    NT est toujours correct par induction:
        T0 est correct
        si T_{i} est correct alors T_{i+1} l'est via la construction de M_{T_i} et la propriété de saturation.

    Par ailleurs, NT(NT) est vide: il n'y a pas de paire de non-tightness dans NT par sa construction.
    Donc NT est bien les W-paires de M.


PART II.

On montre le résultat suivant:

Théorème: Pour M V-saturé, il existe une extension N tel que N est W-saturé.

Ce dernier résultat permet de conclure que pour une variété V saturable et dont la séparation est décidable, alors sa hiérarchie polynomiale est décidable.

On remarque que c'est le cas pour Sigma_0, la variété trivial car pour toute paire (u, e) se releve en une paire (u, x) dans tout morphisme relationnel
tel que x^w relève également e. Or (u, x^w) est également une paire (car tout est une paire.

On considère la congruence suivante sur M*. 
Pour un mot u de M* on lui associe une décomposition de la forme:

	u = x0 e0 v0 e0 x1 e1 v1 e1 x2... xn avec (vi, ei) une V-paire de M a 

A cette décomposition, on associe la valeur dans M: pi_M(x0 e_0 ... xn).
Autrement dit on écrase l'opération inverse de l'équation.

On associe a un mot l'ensemble des valeurs de toutes ses décompositions. On remarque qu'on
peut vérifier qu'un mot à une valeur donnée avec un NFA facilement et donc il existe une congruence
qui raffine M et la relation d'équivalence qui à un mot associe une valuer.

On Note phi:M* -> N0 le monoïde associé a cette congruence et son morphisme et pi:N0->M la projection..
Nous avons bien par définition que M est un quotient de N (il suffit d'oublier les valeurs).
Enfin, pour n dans N0, on note U(n) les valeurs de M associée à n par les décomposition.


Lemme. Si (u, v) est une T0 paire de N0 alors pi(u) est dans U(v).
Preuve.
	???? JE SAIS PAS ????

Lemme. Il existe p, fonction de M tel qu 'on peut supposer que chaque décomposition est de taille au plus p.
Preuve. 
	Simplement par pigeon hole.

On va montrer maintenant que N0 est W-saturé. On se donne:

r: N0 -> Q un morphisme relationnelle surjectif quelconque. Il se relève en psi:M*->Q telque
r = phi^{-1} o psi et e' dans r(e).

On suppose qu'il existe (u', x) une T0 W-paires de Q tel que x dans r(e).

Par construction des T0 W-paires, il existe un relevement profinis de u' et de x:

	U' = x0 e0       x1 e1       x2... xn
	X  = x0 e0 v0 e0 x1 e1 v1 e1 x2... xn 

avec xi des element profinis quelconque et ei <=_V vi.

Par ailleurs, on a que phi(X) = e. Par définition de X, X^w se décompose en
un nombre borné de morceau:

X^w = u0 f0 z0 f0 .... up tel que fi <=_V zi 

et tel que U' = u0 f0 u1 ... up vérifie phi(U) = u et X^w <= U'.

Donc, psi(X^w) = e' un idempotent de Q  et (u', e') est bien un relevement adéquat de (u, e).

On a donc montrer que pour tout (u, e) qui se relève en une T0-paire (u', x) dans Q, alors il existe (u'', e) une W-paire dans Q qui
releve (u, e)


On va réiterer une construction similaire pour les Ti-paires pour tout i. On le fait par induction.

On suppose qu'on a construit N_i qui nous donne que:

Pour tout morphisme relationne de N_i -> Q et 
pour tout (u, e) qui se relève en une Ti paire (u', x) dans Q, alors il existe (u'', e') dans Q qui relève (u, e).

On va réaliser une congruence 

	u = x0 u0 w0 v0 x1 u1 w1 v1 e1 x2 ... xn avec (ei, ui, vi, wi) une paire de non-tightness de T_{i+1} qui est pas dans T_i.

	on associe a cette décomposition le type:

	Pi_M(x0 e0 x1 .... xn) 

Comme pour la partie d'avant, on fixe M*-> N_{i+1} un raffinement de cette congruence et de la congruence induite par N_{i}.
On fixe r: N_{i+1} -> Q un morphisme relationnel surjectif quelconque et (u, e) une W-paire qui se relève (u', x) avec (u', x) une T_{i+1} paire de Q.


	U' = x0 e0       x1 e1       x2... xn
	X  = x0 u0 w0 v0 x1 u1 w1 v1 x2... xn 

Avec (ei, ui, wi, vi) des relevement profinis de (ei, ui), (ei, vi) en tant que Ti W-paire et wi =>_V ei.

Comme psi(X) = e on a que X^w se décompose en p morceaux:

X^w = y0 u0' w0' v0' ....

On pose U' = y0 u0' y1  .... et on a bien U' =>_W X^w avec U' -> u et X^w -> e




On relève (u, e) en deux mots profinis 

	- U = x0 e0 ... xn  
	- V = x0 u0 a0 v1 ... xn

 Et par construction, comme phi(v) est idempotent, il existe une décomposition de V ( fin de la preuve identique au paragraphe précédant...).

