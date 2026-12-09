class Nil(Expression):
    """
    The 'nil' literal.
    """

    __slots__ = ()

    def eval(self) -> None:
        return None

    def __repr__(self) -> str:
        return "Nil()"

    def __str__(self) -> str:
        return "nil"


class String(Expression):
    """
    A wrapper for a string value.
    """

    __slots__ = ("value",)

    def __init__(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError(f"expected a string, got: {value!r}")

        self.value = value

    def eval(self) -> str:
        return self.value

    def __repr__(self) -> str:
        # Using !r to get the string with quotes and escaped characters.
        return f"String({self.value!r})"

    def __str__(self) -> str:
        return self.value

# Class Symbol?
# Class Keyword for named parameters? (:param value=42)

class And(Expression):
    """
    A binary AND operator.
    """

    __slots__ = ("left_child", "right_child")

    def __init__(self, left_child: Expression, right_child: Expression) -> None:
        self.left_child = left_child
        self.right_child = right_child
