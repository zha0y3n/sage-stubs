from collections.abc import Sequence
from typing import Literal, overload

from sage.matrix.matrix import Matrix
from sage.modules.free_module_element import FreeModuleElement
from sage.quadratic_forms.quadratic_form import QuadraticForm
from sage.rings.finite_rings.integer_mod import IntegerMod_abstract
from sage.rings.integer import Int, Integer
from sage.structure.element import RingElement

def find_primitive_p_divisible_vector__random(
    self: QuadraticForm, p: Int
) -> FreeModuleElement[Integer]: ...

# quadratic_form__neighbors.py:55: None once the vectors are exhausted.
def find_primitive_p_divisible_vector__next(
    self: QuadraticForm, p: Int, v: FreeModuleElement[Integer] | None = None
) -> FreeModuleElement[Integer] | None: ...

# quadratic_form__neighbors.py:243-248: the neighbour, over the base ring of
# ``self``, or with ``return_matrix`` the transpose of its basis over QQ.
@overload
def find_p_neighbor_from_vec[S: RingElement](
    self: QuadraticForm[S],
    p: Int,
    y: FreeModuleElement[Integer],
    return_matrix: Literal[False] = False,
) -> QuadraticForm[S]: ...
@overload
def find_p_neighbor_from_vec(
    self: QuadraticForm,
    p: Int,
    y: FreeModuleElement[Integer],
    return_matrix: Literal[True],
) -> Matrix[RingElement]: ...

# quadratic_form__neighbors.py:251: the classes of the p-neighbour graph
# reached from the seeds, one form per class, each a neighbour of a seed.
def neighbor_iteration[S: RingElement](
    seeds: Sequence[QuadraticForm[S]],
    p: Int,
    mass: RingElement | None = None,
    max_classes: Int | None = None,
    algorithm: str | None = None,
    max_neighbors: Int = 1000,
    verbose: bool = False,
) -> list[QuadraticForm[S]]: ...

# quadratic_form__neighbors.py:379: representatives of the orbits of the
# automorphism group on the lines of (ZZ/pZZ)^n.
def orbits_lines_mod_p(
    self: QuadraticForm, p: Int
) -> list[FreeModuleElement[IntegerMod_abstract]]: ...
