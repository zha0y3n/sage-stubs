
from collections.abc import Callable

from sage.rings.commutative_ring import CommutativeRing
from sage.rings.integer import Int, Integer
from sage.structure.parent import Parent

from sage.modular.arithgroup.congruence_subgroup import CongruenceSubgroup
from sage.modular.dirichlet import DirichletCharacter
from sage.modular.modsym.ambient import ModularSymbolsAmbient
def canonical_parameters(
    group: int | CongruenceSubgroup | DirichletCharacter,
    weight: Int,
    sign: Int,
    base_ring: CommutativeRing | None,
) -> tuple[CongruenceSubgroup | tuple[DirichletCharacter, Parent], Integer, Integer, CommutativeRing]:

    ...

def ModularSymbols_clear_cache() -> None:

    ...

def ModularSymbols(
    group: int | CongruenceSubgroup | DirichletCharacter = 1,
    weight: Int = 2,
    sign: Int = 0,
    base_ring: CommutativeRing | None = None,
    use_cache: bool = True,
    custom_init: Callable[[ModularSymbolsAmbient], None] | None = None,
) -> ModularSymbolsAmbient:

    ...
