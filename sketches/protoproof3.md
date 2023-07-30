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

Proposition. Si M est V-saturé et (u, e) une V-paire alors u, e se relève en s =>_V t = t^2 dans le profinis.
Preuve.
    Pour tout morphisme relationnel surjectif r: M -> N, il se factorise, ça donne un idempotent "commun" dans M* et un s qui le relève.
    On en extrait une suite qui va converger vers un idempotent.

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


# Def. M est V-saturé si pour tout morphisme relationnel surjectif r: M -> N, on a:
#    (u, e) est une V-paire avec e idempotent ss'il existe un idempotent e' dans r(e) et u' dans r(u) tel que (u', e') est une V-paire.



Commentaire:
    La version forte implique la faible et se comporte mieux : Si M est V-saturé alors toute les extensions de M sont V-saturé.
    Par contre, elle est plus a propager. 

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

On va construire une autre extension pour M en prenant E = NT l'ensemble de toute ses W-paires.


Pour x dans M, on note F(x) = { y | (y, x) est dans E } 

    (remarquez que c'est le dual de E(x) = { y | (x, y) est dans E} de l'expension d'avant).

On définit une congruence sur M* tel que F s'étend en un morphisme de F:M* -> 2^K et on considère le morphisme
    phi: M* ->> N inclus dans M x 2^M
    phi(u) = (pi_M(u), F(u)).

Claim.
    Si on a u = pvq  un élément de M* et phi(u) = (x, X), phi(p) = (a, A), phi(q) = (b, B) et phi(v) = (y, Y)
    alors X contient AYB.

Preuve.
    F(u) = F(pvq) = F(p)F(v)F(q) = 

On prend maintenant r: N -> Q un morphisme relationnel surjectif. Il se relève (voir MPRI.pdf) en un morphisme theta:M*->>Q
tel r = phi^{-1} o theta.

On prend (u', e') une W-paire de N et f un idempotent dans r(e').
On note par ailleurs u'=(u, _) et e'=(e, G).

On fixe un morphisme 

** Cas ou u est dans G.

Il existe v=x0...xn dans M* tel que phi(v) = e et theta(v) = e'.
Par ailleur v est idempotent pour N et pour Q.

On va s'intéresser à la suite des v_n = v^{n!} = y_0 .... y_{k_n}

Comme u est dans G, pour tout n, il existe z_{0, n} .... z _{k_n, n} dans M* tel que

(z_{i,n), y_i) soit une W-paires de M. On relève tout ça dans le profinis et on obtient:

Z_{i,n} =>_W Y_i et Y_0 .... Y_{kn}

on note U_i = Z_{0,n} ... Z_{k_n,n} et E_i = Y_0 .... Y_{kn}

et U une limite de U_i et E une limite de E_i.

On remarque que U =>_W E 




 dans tel que (yi, xi) est une W-paires de M et tel que 
 



on remarque que u appartient à phi(F(v^p)) pour tout p car v est idempotent.

Cela signifie qu'il existe: u_p = y_{0,p} .... y_{pn,p} la suite de E* qui correspond a v^p
tel que psi(u_p) =  x

Pour chaque paire x=(a, b) dans E, on choisit une paire arbitraire dans Profinis(M*) (u, v) tel que
u_x =>_V v_x

 














On regarde psi: E* ->> K inclus dans MxM avec le morphisme canonique psi((x,y)) = (x, y) 

Proj: K ->> M via la projection gauche et droite. 

Comme M est V-saturé  et que Proj^{-1} est un morphisme relationnel surjectif, on a que K est aussi V-saturé et on peut calculer
E' son ensemble de W-paire.
Pour x dans K, on note F(x) = { y | (y, x) est dans E' } 

    (remarquez que c'est le dual de E(x) = { y | (x, y) est dans E} de l'expension d'avant).

On définit une congruence sur E* tel que F s'étend en un morphisme de F:E* -> 2^K et on considère le morphisme
    phi: E* ->> N inclus dans K x 2^K
    phi(u) = (psi(u), F(u)).


On prend maintenant r: N -> Q un morphisme relationnel surjectif. Il se relève (voir MPRI.pdf) en un morphisme theta:E*->>Q
tel r = phi^{-1} o theta.

On prend (u, e) une W-paire de N et e' un idempotent dans r(e).

u = (x, X) dans K x 2^K

Il existe v=x0...xn dans E* tel que phi(v) = e et theta(v) = e'.
Par ailleur, v est idempotent pour N et pour Q.

on remarque que u appartient à phi(F(v^p)) pour tout p car v est idempotent.

Cela signifie qu'il existe: u_p = y_{0,p} .... y_{pn,p} la suite de E* qui correspond a v^p
tel que psi(u_p) =  x

Pour chaque paire x=(a, b) dans E, on choisit une paire arbitraire dans Profinis(M*) (u, v) tel que
u_x =>_V v_x

 

