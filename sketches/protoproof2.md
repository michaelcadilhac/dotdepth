Voici un schéma de preuve partielle pour les demi niveau de la dotdepth.

On repard sur du draft d'Howard et moi qu'on peut trouver ici: 
    https://paperman.name/biblio/DotDepth_partial.pdf

Je change des définitions.

Sanity Check:
    Donc si on pose phi: A* -> Profinis(A*) tel que phi(a) = A avec A un mot profinis et a une lettre.
    on peut définir phi_n(a) = An avec An une suite qui tend vers A.
    Si pour deux mots u <= v on a phi_n(u) <= phi_n(v) alors par passage a la limite
    phi(u) <= phi(v).


Pour M un monoïde, je note pi_M: M* -> M le morphisme canonique et E(M) ses idempotents.
Une E-decomposition d'un mot u dans M* est une decomposition de la forme x1 e1 x2 e2 ... en xn avec ei dans E(M)
et xi dans (M-E(M))*. Dans la suite, quand j'écrit un mot u = x1e1...xn, il s'agit toujours de sa E-decomposition.

On fixe P un ensemble de pairs de M (i.e. un sous-monoïde de M^2) et pour x un élément de M, je note P(x) = { y |  (x, y) in E }.

Le calcul naïf de K_E(M) du draft se résume en fait à regarder l'opération:

    mu_E: M^* -> 2^M tel que pour u avec x1 e1 x2e2... xn sa E-decomposition, on a mu_E(u) =  mu_E(x1 e1 x2 e2 ... xn) = pi_M(x1 E(e1) x2 E(e2) ... xn) 
    Dans la suite on suppose que E est un ensemble de Pol(Dual(V))-paires qui contient au moins l'identité.



On remarque que sans condition sur E, mu_E est toujours un morphisme car pi_M est un morphisme de monoïde et par définition 2^M en tant que monoïde. 
On pose K_E(M) = Image(mu_E)
En posant T(M) = {(x^w, x^w y x^w) | (y,x) une V-paire}, on retrouve le calcul naïf des paires avec K_T(M)(M).

Pour alleger les notations, je note K_T(M) pour K_{T(M)}(M) et K_E(M).

Fact. K_E est toujours un sous-monoïde de M^2 qui contient l'identité par hypothèse sur E.

On rappel que la V-tigthness est propriété suivante: On pose E un sous ensemble des Pol(Dual(V))-paires qui contient au moins T(M)
    alors K_E(M) est tight si pour tout (e, u), (e, v) dans K_E(M), et (w, e) une V-paires, on a (e, uwv) est dans K_E(M).

Theorem. Si K_E(M) est V-tight alors K_E(M) est exactement l'ensemble des Pol(Dual(V))-paires.

Si E n'est pas V-tight, alors cela signifie que:
    Il existe e, deux mots u=x1 e1 x2 ... xn, v=y1 f1 y2 ... ym (des E-décomposition de u et v) 
    tel que mu_E(u) w mu_E(v) ne soit pas dans Image(mu_E).
    
    Dans la suite on note (e, u, v, w) un temoin de non-tightness.

Remark. Quand un monoïde est non-tight on ne sait pas si  (e, uwv) devrait être une paire ou non.

On définit h: M* -> M x 2^M tel que h(u) = (pi_M(u), mu_E(u))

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

Proposition.
    On pose (e, u, v, w) tel que (e, u) et (e, v) dans T tel qu'il existe un relevement (w', e') de (w, e) qui est une V-paire de M_T avec e' idempotent.
    Alors (e, uwv) est une W-paires de M, avec psi(e') = e, psi(u'w'v') = uvw.
Preuve.

    On considère le profinis sur M^* et on pose s et t deux mots profinis tel que:
        t <=_V s avec t^2 = t tel que h(t) = e' et h(s) = w'.

    Par construction du Clopen(h^{-1}(e')), il existe une suite Q_i d'élément de M^* tel que
    - h(Q_i) = e' et
    - lim Q_i = t.

        Q_i = x1 e1 ...  xn,

    Par la proposition précédante, on peut trouver une décomposition:

        Q_i = y1 f1 y2 ... yp avec p < |M|.

    Tel que h(Q_i) = h(pi_M(y1) f1 ...)

   Quitte à extraire une sous-séquence, on peut supposer que la séquence des (fj) est fixée pour tous les Q_i.

   Par ailleurs Qi se découpe en p morceaux Y^i_1 ... T^i_p qui par compacité converge vers Y_1 f1 Y_2 f2 ... Y_p = t
   Par le Lemme 1 du Draft, on sait qu'il existe S_1, S_2, ..., S_p tel que s = S_1 f1 S_2 ... fp S_p et tel que
        Y_i <= S_i.
                   
   Par construction, il existe (ai, fi) et (bi, fi)  des V-paires tel que 

            u = pi_M(y1 fi ai fi y2 ... )
            v = pi_M(y1 fi bi fi y2 ... )

   On peut relever ai et fi en deux mots profinis Ai <=_V Fi  et on a:

       y1 F1^w A1 F1^w G1^w y2 F2^w A2 F2^w G2^w y2 ... yp <=_W y1 F1^w G1^w y2 ... yp = Qi'        Note: ici on utilise l'apériodicité, mais c'est sans doute pas crucial?

   On note Ui la partie gauche de l'inégalitée

   On peut relever bi et fi en deux mots profinis Ai <=_V Gi et on a:

       y1 F1^w G1^w B1 G1^w y2 F1^w G2^w B2 G2^W ... yp <=_W y1 F1^w G1^w y2 ... yp  = Qi'

   On note Vi la partie gauche de l'inégalitée

   On va substituer dans s et t les f1 par les F1^wG1^w:

   Qi' converge par construction vers t' = Y_1 F1^wG1^w Y_2 ... Y_p et comme Y_i <=_W S_i

       t' <=_V S_1 F1^w G1^w S_2 ... S_p = s'

    Par ailleurs, on a Ui [Vi] converge vers un U = Y1 F1^w A1 F1^wG1^w ... Yp [ V = Y1 F1^w G1^w B1 G2^w Y2 ... YP] 
    et par continuité de pi_M:
    
        pi_M(U) = u.
        pi_M(V) = v

    Finalement, on a
        - t' <=_V s' avec pi_M(s') = w et pi_M(t') = e
        - t' =>_W U
        - t' =>_W V

    /!!!\ Attention, t' doit être un idempotent du profinis !!

    Par application des inégalité on a:

         U s' V   <=_W t' s' t' <=_W t'

    et donc la projection par (Pi_M(t'), Pi_M(Us'V)) = (e, uwv) est une W-Paire de M.

    (OUF)

Pour M un monoïde on note NT(M) les paires par saturation via:
    - partant de l'identité
    - ajoutant (e, eue) pour (u,e) une V-paire
    - ajoutant (e, uvw) si (e, u), (e, v) sont dans l'ensemble et (w, e) une V-paire
    - la cloture par produit.

On stratifie le calcul de NT(M) en T0(M)=T(M) puis ajout des nouvelles paires puis T1(M) etc..
Pour éviter la lourdeur des notation, je note T(M)=T0(M)=T0, T1(M)=T1, etC..

Fact. (M, NT(M)) est tight.

Notation: Pour r un morphisme relationnel surjectif (voir Chaptire XVI https://www.liafa.jussieu.fr/~jep/PDF/MPRI/MPRI.pdf) 
    on etend r sur les ensembles de pairs avec r(E) = {(x',y') | x' in r(x), y' in r(y) et (x,y) in E}

Def. M est V-saturé si pour tout morphisme relationnel surjectif r: M -> N, on a:
   (u, e) est une V-paire avec e idempotent ss'il existe un idempotent e' dans r(e) et u' dans r(u) tel que (u', e') est une V-paire.


Propriété. Si M est V-saturé alors T1 est un ensemble de W-paire.
Preuve.
    On utilise le Lemme technique puisque V-saturé signifie juste qu'on peut relever les paires en des paires ce qui est exactement la condition
    d'application du lemme.


Proposition. Si M est V-saturé et Ti un ensemble de W-paires, alors T_{i+1} est un ensemble de W-paire.
Preuve.
    On etudie M_{Ti}. Il est V-saturé donc T1(M_Ti) est un ensemble de W-paires.
    En plissant les yeux, on voit qu'il s'agit exactement par projection des T_{i+1} paires.
    A revérifier formellement.


Corollaire: Si M est V-saturé alors NT(M) est exactement l'ensemble des W-paires.

Proposition. Si M est V-saturé alors M_{NT(M)} est W-saturé.
Preuve.

    On note E = NT(M) et N = M_E.
    On note Q un monoïde quelconque tel que r:N->Q est un morphisme relationnel surjectif.
    On remarque que Q est également V-saturé et donc NT(Q) est son ensemble de W-paires.

    On prend (u, e) dans NT(M) et e' un idempotent dans r(e) et on veut montrer qu'il existe u' tel
    que (u', e') est une W-paire (et donc appartient à NT(Q).

    Cas (u, e) dans T0.
        On écrit u = x0 e0 ... xn et e = x0 e0 a0 e0 ... avec (ai, ei) une V-paire.

        Comme u,v est dans M_{NT(M)}

     

