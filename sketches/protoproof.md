Voici un schéma de preuve partielle pour les demi niveau de la dotdepth.

On repard sur du draft d'Howard et moi qu'on peut trouver ici: 
    https://paperman.name/biblio/DotDepth_partial.pdf

On veut prouver le résultat suivant:
    Pour tout monoïde M il existe un monoïde N tel que N ->> M et E est V-tight.
    On dit alors que N est une extension V-tight.

On ne prouve pas ce résultat en tout généralité mais sous certaines hypothèses sur V que je vais décrire
un peu plus tard.


Pour M un monoïde, je note pi_M: M* -> M le morphisme canonique.
Une E-decomposition d'un mot u dans M* est une decomposition de la forme x1 e1 x2 e2 ... en xn avec ei dans E(M) (les idempotents de M) 
et xi dans (M-E(M))*. Dans la suite, quand j'écrit un mot u = x1e1...xn, il s'agit toujours de sa E-decomposition.

On fixe E un ensemble de pairs de M^2 (i.e. un sous-monoïde de M^2) et pour x un élément de M, je note E(x) = { y mid (y, x) in E }.

Le calcul naïf de K_V(M) du papier se résume en fait à regarder l'opération 
    mu_E: M^* -> 2^M tel que pour u avec x1 e1 x2e2... xn sa E-decomposition, on a mu(u) =  mu_E(x1 e1 x2 e2 ... xn) = pi_M(x1 e E(e1) e x2 e E(e2)e ... xn) 

(note, j'ai renomé K_E dans le papier en K_V).

On remarque mu_E est un morphisme car pi_M est un morphisme de monoïde et par définition 2^M en tant que monoïde. 
On a alors Image(mu_E) = K_V(M) par définition.


On rappel que la V-tigthness est propriété suivante: si E est les V-pairs de M, alors M est V-tight si
    pour tout (e, u), (e, v) dans K_V(M), et (w, e) dans E, on a (e, uwv) est dans K_V(M).

Si un M est V-tight, alors K_V(M) est l'ensemble des Pol(Dual(V))-pairs.

Si un monoïde n'est pas V-tight, alors cela signifie que:
    Il existe e, deux mots u=x1 e1 x2 ... xn, v=y1 f1 y2 ... ym (des E-décomposition de u et v) 
    tel que mu_E(u) w mu_E(v) ne soit pas dans Image(mu_E).
    
    Dans la suite on note (e, u, v, w) un temoin de non-tightness.

Quand un monoïde est non-tight on ne sait pas si  (e, uwv) devrait être une paire ou non. S'il existe une expansion
tight alors ce n'est en fait jamais une paire.
 

On va construire une V-extension pour M comme E_V(M) comme suit:
    On définit mu': M* -> M x 2^M tel que mu'(u) = (pi_M(u), mu_E(u))
    Il s'agit d'un morphisme de monoïde et on note E_V(M) l'image de mu' (qui est donc bien un monoïde, ou un semigroupe, mais ce n'est pas important, je crois).

Sanity check: une expension de M qui contient M ne peux pas être tight. Ici, M n'est **pas** un sous-monoïde naturel de E_V(M). 
On note psi: E_V(M) ->> M, le morphisme surjectif.

Fact. {(psi(x), psi(y)) | (x,y) in K_V(E_V(M)) } = K_V(M).
Intuition. Le calcul de K_V(E_V(M)) se projette sur le calcul de K_V(M).
Preuve.
    On prends (x,y) dans K_V(M). Il existe donc un E-decomposition x=x1e1 ... xn et une sequence de V-paires (w1, e1) ... (wn, en)
    tel que y = x1 e1 w1 e1 ... xn
    Pour chaque V-paire (wi, ei) il existe wi', ei' dans E_V(M) tel que (wi', ei') soit une V-paire de E_V(M).
    On fixe un relevement quelconque xi' pour xi et on obtient un relevement de x en x' et de y en y' qui marche.
    

Commentaires: E_V(M) va "exploser" M: un élément m de M va être décomposer en toute les manières d'avoir des polysequence pour M qui permette
    d'obtenir un ensemble de paire donnée.

Fact. Pour tout (x, X) dans E_V(M), on a x dans X car on peut prendre la E-decomposition de x et y mettre pour chaque idempotent lui même.

Fact. Pour tout (e', u') dans K_V(E_V(M)), avec e' = (e, X), on a que u' est dans X.
(à confirmer, mais semble pas dangereux).

Fact. e'=(e, X) dans E_V(M), alors X est un sous-semigroupe qui vérifie X^2 = X.

Fact. En posant e'=(e, X) et w'=(w, Y) dans E_V(M). Si (w', e') est une V-paire de E_V(M), alors XwX inclus dans Z = { z mid (e, z) dans K_V(M) }
Preuve. 
    On a (e', e'w'e') qui est une K_V(E_V(M)).
    (ewe, XwX) sont des paires.

    On pose u dans X et v dans X et on veut montrer que u w v est dans Z.
    Si on note x1 e1 ... xn la décomposition de e' alors il existe a1 ... an et b1 ... bn tel que (ai, e) et (bi, e) soit des V-paires de M et
    u = x1 e1 a x1 ... xn et v = x1 e1 b x1 ... xn

    En passant au profini (je sais pas faire sans???), on suppose si dessous que tous les mots sont profinis et que w>=e dans V et ai >= e et bi >=e

        (x1 e1 x2 .... xn)^w   (x1 e1^w x2 .... xn)^w  (x1 e1^w x2 .... xn)^w
        (x1 e1 x2 .... xn)^w            w              (x1 e1^w x2 .... xn)^w
               u                        w                       v                

Lemme Important. Si (e, u, v, w) est un temoin de non tightness, alors il n'existe pas (e', u', v', w') qui soit un temoin de non-tightness dans E_V(M)
    tel que psi(e') = e, psi(u') = u, psi(v') = v et psi(w') = w'.

Intuition: Le passage à l'extension "casse" par construction les temoins de non-tightness de M prouvant qu'ils en sont pas à condition ... qu'on calcul
correctement les paires dans E_V(M). Abstraitement, le passage à E_V(M) permet d'encoder une etape transitive du calcul des paires.

Preuve du lemme important.
    On pose (e', u', v', w') un temoin de non-tightness de E_V(M) et on montre que (e, u, v, w), sa projection par psi, n'est pas un temoin de non-tightness
    dans E_V(M).
    On sait que (w', e') est une V-paire donc (w, e) est une V-paire car les V-paires sont préservé par morphisme surjectif.

    On note:
        e' = (e, X) 
        u' = (u, U)
        v' = (v, V)
        w' = (w, W) 

    On a les fait suivant:
    
        - (e', u') et (e', v') sont dans K_V(E_V(M)) alors en particulier, u et v sont dans X. (Fact ci dessus).
        - e' w' e' = (ewe, XYX) par définition
        - w est dans Y (fact ci dessus).

    En particulier, on a uwv dans XYX et:
        - (e', e'w'e') est dans K_V(E_V(M)) par définition
        - donc XYX subseteq { z mid (e, z) in K_V(M) } **À reverifier, mais semble vraie**

    Donc on conclut car (e, uwv) est dans K_V(M) et donc (e', u', v', w') n'est pas une paire de non-tightness.

    
