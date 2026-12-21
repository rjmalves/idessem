from typing import Optional

from cfinterface.components.field import Field


class RawBytesField(Field):
    """
    Campo binário opaco que preserva exatamente os bytes lidos sem
    decodificação textual.
    """

    __slots__ = []

    def __init__(
        self,
        size: int,
        starting_position: int = 0,
        value: Optional[bytes] = None,
    ) -> None:
        super().__init__(size, starting_position, value)

    def _binary_read(self, line: bytes) -> bytes:
        return line[self._starting_position : self._ending_position]

    def _textual_read(self, line: str) -> str:
        raise NotImplementedError("Textual files not supported for this field")

    def _binary_write(self) -> bytes:
        if isinstance(self._value, (bytes, bytearray)):
            return bytes(self._value[: self._size]).ljust(self._size, b"\x00")
        return b"\x00" * self._size

    def _textual_write(self) -> str:
        raise NotImplementedError("Textual files not supported for this field")

    @property
    def value(self) -> Optional[bytes]:
        return self._value

    @value.setter
    def value(self, val: bytes) -> None:
        self._value = val


class Latin1LiteralField(Field):
    """
    Campo textual com suporte a leitura e escrita em codificação `latin-1`
    para arquivos binários legados.

    Aplica `strip()` na leitura e preenchimento à direita com espaços na
    escrita (mesma convenção de `LiteralField`). Caracteres fora de `latin-1`
    levantam `UnicodeEncodeError` explicitamente na escrita binária.
    """

    __slots__ = []

    def __init__(
        self,
        size: int = 80,
        starting_position: int = 0,
        value: Optional[str] = None,
    ) -> None:
        super().__init__(size, starting_position, value)

    def _binary_read(self, line: bytes) -> str:
        return (
            line[self._starting_position : self._ending_position]
            .decode("latin-1")
            .strip()
        )

    def _textual_read(self, line: str) -> str:
        return line[self._starting_position : self._ending_position].strip()

    def _binary_write(self) -> bytes:
        if isinstance(self._value, str):
            return self._value[: self._size].ljust(self._size).encode("latin-1")
        return b" " * self._size

    def _textual_write(self) -> str:
        if self._value is None:
            return "".ljust(self._size)
        return str(self._value).ljust(self._size)

    @property
    def value(self) -> Optional[str]:
        return self._value

    @value.setter
    def value(self, val: str) -> None:
        self._value = val
