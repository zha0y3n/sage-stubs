from sage.rings.integer import Int, Integer
from sage.rings.rational import Rational

def bernmm_bern_rat(
    k: Int,
    num_threads: int = ...,
) -> Rational: ...
def bernmm_bern_modp(
    p: Int,
    k: Int,
) -> int: ...
