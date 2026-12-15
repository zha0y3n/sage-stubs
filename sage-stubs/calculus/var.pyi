from collections.abc import Callable, Sequence
from typing import overload

from sage.symbolic.expression import Expression, SymbolicDomain
from sage.symbolic.function import FunctionCallable, SymbolicFunction


type VariableName = str | Sequence[str]
type VariableKeyword = str | SymbolicDomain | None
type SymbolicFunctionKeyword = (
    int
    | str
    | bool
    | dict[str, str]
    | FunctionCallable
    | Callable[..., str]
    | None
)


@overload
def var(
    name: str | Expression,
    /,
    **kwds: VariableKeyword,
) -> Expression: ...
@overload
def var(
    name1: str | Expression,
    name2: str | Expression,
    /,
    *names: VariableName | Expression,
    **kwds: VariableKeyword,
) -> tuple[Expression, ...]: ...
@overload
def var(
    names: list[str] | tuple[str, ...],
    /,
    *more: VariableName | Expression,
    **kwds: VariableKeyword,
) -> tuple[Expression, ...]: ...
@overload
def var(
    *args: VariableName | Expression,
    **kwds: VariableKeyword,
) -> Expression | tuple[Expression, ...]: ...
def function(
    s: VariableName,
    **kwds: SymbolicFunctionKeyword,
) -> SymbolicFunction | tuple[SymbolicFunction, ...]: ...
def clear_vars() -> None: ...
