# -*- coding: utf-8 -*-

#
# Copyright (c) Peter Slizik
# Licensed under the MIT License. See LICENSE for details.
#

from abc import ABC, abstractmethod

class Expression(ABC):
    """
    The common parent of all VPL expression types.

    The 'eval' and '__str__' methods are abstract,
    as there is no meaningful implementation.
    """

    __slots__ = ()

    @abstractmethod
    def eval(self) -> None:
        raise NotImplementedError(f"{self.__class__.__name__} must implement eval()")

    def __repr__(self):
        return "Expression()"

    @abstractmethod
    def __str__(self) -> str:
        raise NotImplementedError(f"{self.__class__.__name__} must implement __str__()")


class Bool(Expression):
    """
    A wrapper for a boolean value.
    """

    __slots__ = ("value",)

    def __init__(self, value: bool) -> None:
        if not isinstance(value, bool):
            # Doplnit niekam komentar, ze toto poukazuje na programatorske chyby a nie na pouzivatelske.
            # Preto vyhadzujeme vynimku a nevraciame Error object.
            raise TypeError(f"expected a boolean, got: {value!r}")

        self.value = value

    def eval(self) -> bool:
        return self.value

    def __repr__(self) -> str:
        return f"Bool({self.value!r})"

    def __str__(self) -> str:
        return "true" if self.value else "false"


class Int(Expression):
    """
    A wrapper for an integer value.
    """

    __slots__ = ("value",)

    def __init__(self, value: int) -> None:
        # isinstance(value, int) would return True for bool as well
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"expected an integer, got: {value!r}")

        self.value = value

    def eval(self) -> int:
        return self.value

    def __repr__(self) -> str:
        return f"Int({self.value!r})"

    def __str__(self) -> str:
        return str(self.value)


class Float(Expression):
    """
    A wrapper for a floating point value.
    """

    __slots__ = ("value",)

    def __init__(self, value: float) -> None:
        if not isinstance(value, float):
            raise TypeError(f"expected a float, got: {value!r}")

        self.value = value

    def eval(self) -> float:
        return self.value

    def __repr__(self) -> str:
        return f"Float({self.value!r})"

    def __str__(self) -> str:
        return str(self.value)
