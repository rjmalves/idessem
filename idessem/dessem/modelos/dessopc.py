from cfinterface.components.block import Block
from cfinterface.components.line import Line
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.literalfield import LiteralField
from typing import Any, IO


class BlocoUctPar(Block):
    """
    Flag para definir o número de núcleos para processamento paralelo no
    DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^UCTPAR"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(6, 0),
                IntegerField(2, 7),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoUctPar):
            return False
        bloco: BlocoUctPar = o
        if not all(
            [
                isinstance(self.data, int),
                isinstance(o.data, int),
            ]
        ):
            return False
        else:
            return self.data == bloco.data

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["UCTPAR", self.data]))


class BlocoUcTerm(Block):
    """
    Flag para habilitar o unit commitment térmico e definir estratégia geral
    de consideração das restrições de UCT na resolução do problema no
    DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^UCTERM"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(6, 0),
                IntegerField(1, 7),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoUcTerm):
            return False
        bloco: BlocoUcTerm = o
        if not all(
            [
                isinstance(self.data, int),
                isinstance(o.data, int),
            ]
        ):
            return False
        else:
            return self.data == bloco.data

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["UCTERM", self.data]))


class BlocoPint(Block):
    """
    Flag para ativar a metodologia de Pontos Interiores no
    DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^PINT"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line([LiteralField(4, 0)])

    def __eq__(self, o: object) -> bool:
        return isinstance(o, BlocoPint)

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[0]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["PINT"]))


class BlocoRegraNPTV(Block):
    """
    Flag para definição de valores default para a função de produção
    hidráulica no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^REGRANPTV"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(9, 0),
                IntegerField(1, 10),
                IntegerField(2, 14),
                IntegerField(2, 18),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoRegraNPTV):
            return False
        if not all(
            [
                isinstance(self.data, list),
                isinstance(o.data, list),
            ]
        ):
            return False
        else:
            return all([x == y for x, y in zip(self.data, o.data)])

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1:]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["REGRANPTV"] + self.data))


class BlocoAvlCmo(Block):
    """
    Flag para habilitar a impressão dos arquivos de memória
    de cálculo do CMO no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^AVLCMO"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(6, 0),
                IntegerField(1, 7),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoAvlCmo):
            return False
        bloco: BlocoAvlCmo = o
        if not all(
            [
                isinstance(self.data, int),
                isinstance(o.data, int),
            ]
        ):
            return False
        else:
            return self.data == bloco.data

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["AVLCMO", self.data]))


class BlocoCplexLog(Block):
    """
    Flag para habilitar a impressão do arquivo de log do solver
    CPLEX no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^CPLEXLOG"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line([LiteralField(8, 0)])

    def __eq__(self, o: object) -> bool:
        return isinstance(o, BlocoCplexLog)

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[0]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["CPLEXLOG"]))


class BlocoUctBusLoc(Block):
    """
    Flag para habilitar a restrição de busca local
    no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^UCTBUSLOC"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line([LiteralField(9, 0)])

    def __eq__(self, o: object) -> bool:
        return isinstance(o, BlocoUctBusLoc)

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[0]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["UCTBUSLOC"]))


class BlocoUctHeurFp(Block):
    """
    Flag para ativar a metodologia Feasibility Pump com Busca Local
    e Fixação de Variáveis de Status no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^UCTHEURFP"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(9, 0),
                IntegerField(3, 10),
                IntegerField(3, 14),
                IntegerField(1, 18),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoUctHeurFp):
            return False
        if not all(
            [
                isinstance(self.data, list),
                isinstance(o.data, list),
            ]
        ):
            return False
        else:
            return all([x == y for x, y in zip(self.data, o.data)])

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1:]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["UCTHEURFP"] + self.data))


class BlocoConstDados(Block):
    """
    Flag para ativar a consistência de dados no DESSEM,
    existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^CONSTDADOS"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(10, 0),
                IntegerField(1, 11),
                IntegerField(1, 14),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoConstDados):
            return False
        if not all(
            [
                isinstance(self.data, list),
                isinstance(o.data, list),
            ]
        ):
            return False
        else:
            return all([x == y for x, y in zip(self.data, o.data)])

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1:]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["CONSTDADOS"] + self.data))


class BlocoAjusteFcf(Block):
    """
    Flag para habilitar o ajuste da função de custo futuro
    no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^AJUSTEFCF"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(9, 0),
                IntegerField(1, 10),
                IntegerField(1, 12),
                IntegerField(1, 14),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoAjusteFcf):
            return False
        if not all(
            [
                isinstance(self.data, list),
                isinstance(o.data, list),
            ]
        ):
            return False
        else:
            return all([x == y for x, y in zip(self.data, o.data)])

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1:]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["AJUSTEFCF"] + self.data))


class BlocoTolerIlh(Block):
    """
    Flag para ativar tolerância nas equações de demanda por ilha
    no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^TOLERILH"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(8, 0),
                IntegerField(1, 9),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoTolerIlh):
            return False
        bloco: BlocoTolerIlh = o
        if not all(
            [
                isinstance(self.data, int),
                isinstance(o.data, int),
            ]
        ):
            return False
        else:
            return self.data == bloco.data

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["TOLERILH", self.data]))


class BlocoCrossover(Block):
    """
    Flag para ativar o crossover após a resolução de um PL
    por pontos interiores no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^CROSSOVER"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(9, 0),
                IntegerField(1, 10),
                IntegerField(1, 12),
                IntegerField(1, 14),
                IntegerField(1, 16),
                IntegerField(1, 18),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoCrossover):
            return False
        if not all(
            [
                isinstance(self.data, list),
                isinstance(o.data, list),
            ]
        ):
            return False
        else:
            return all([x == y for x, y in zip(self.data, o.data)])

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1:]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["CROSSOVER"] + self.data))


class BlocoEngolimento(Block):
    """
    Flag para habilitar a consideração do engolimento máximo
    no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^ENGOLIMENTO"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(11, 0),
                IntegerField(1, 12),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoEngolimento):
            return False
        bloco: BlocoEngolimento = o
        if not all(
            [
                isinstance(self.data, int),
                isinstance(o.data, int),
            ]
        ):
            return False
        else:
            return self.data == bloco.data

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["ENGOLIMENTO", self.data]))


class BlocoTrataInviabIlha(Block):
    """
    Flag para ativação do processo de tratamento de
    inviabilidades nas ilhas da rede elétrica
    no DESSEM, existente no `dessopc.dat`
    """

    BEGIN_PATTERN = r"^TRATA_INVIAB_ILHA"
    END_PATTERN = ""

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                LiteralField(17, 0),
                IntegerField(2, 18),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoTrataInviabIlha):
            return False
        bloco: BlocoTrataInviabIlha = o
        if not all(
            [
                isinstance(self.data, int),
                isinstance(o.data, int),
            ]
        ):
            return False
        else:
            return self.data == bloco.data

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        self.data = self.__linha.read(file.readline())[1]

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        file.write(self.__linha.write(["TRATA_INVIAB_ILHA", self.data]))


class _BlocoOpcaoFlagOuInt(Block):
    """
    Classe base para diretivas de uma linha que aceitam flag isolado
    ou um parâmetro inteiro opcional no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC: str = ""
    BEGIN_PATTERN = ""
    END_PATTERN = ""

    def __eq__(self, o: object) -> bool:
        return isinstance(o, self.__class__) and bool(self.data == o.data)

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        parts = file.readline().strip().split()
        if len(parts) >= 2:
            try:
                self.data = int(parts[1])
            except ValueError:
                self.data = self.MNEMONIC
        else:
            self.data = self.MNEMONIC

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        if isinstance(self.data, int) and not isinstance(self.data, bool):
            file.write(f"{self.MNEMONIC} {self.data}\n")
        else:
            file.write(f"{self.MNEMONIC}\n")


class _BlocoOpcaoInt(Block):
    """
    Classe base para diretivas de uma linha com parâmetro inteiro
    opcional no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC: str = ""
    BEGIN_PATTERN = ""
    END_PATTERN = ""

    def __eq__(self, o: object) -> bool:
        return isinstance(o, self.__class__) and bool(self.data == o.data)

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        parts = file.readline().strip().split()
        self.data = int(parts[1]) if len(parts) >= 2 else None

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        if self.data is not None:
            file.write(f"{self.MNEMONIC} {self.data}\n")
        else:
            file.write(f"{self.MNEMONIC}\n")


class BlocoZeraLimUh(_BlocoOpcaoFlagOuInt):
    """
    Flag para zerar limites hidráulicos conflitantes no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "ZERALIMUH"
    BEGIN_PATTERN = r"^ZERALIMUH(?:\s|$)"


class BlocoDeficit(_BlocoOpcaoFlagOuInt):
    """
    Flag para habilitação/configuração do déficit no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "DEFICIT"
    BEGIN_PATTERN = r"^DEFICIT(?:\s|$)"


class BlocoSolverTd(_BlocoOpcaoFlagOuInt):
    """
    Flag para habilitar tratamento de soleira de vertedouro no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "SOLVERTD"
    BEGIN_PATTERN = r"^SOLVERTD(?:\s|$)"


class BlocoPrsvlPlFinal(_BlocoOpcaoFlagOuInt):
    """
    Flag para preservação de solução no PL final do DESSEM
    (aceita o alias legado `PRSLVPLFINAL`), existente no
    `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "PRSVLPLFINAL"
    BEGIN_PATTERN = r"^PRS(?:VL|LV)PLFINAL(?:\s|$)"


class BlocoElimCortes(_BlocoOpcaoFlagOuInt):
    """
    Flag para eliminação de cortes redundantes da FCF no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "ELIMCORTES"
    BEGIN_PATTERN = r"^ELIMCORTES(?:\s|$)"


class BlocoTrataTermTon(_BlocoOpcaoFlagOuInt):
    """
    Flag para tratamento de tempo mínimo ligado térmico (TON) no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "TRATA_TERM_TON"
    BEGIN_PATTERN = r"^TRATA_TERM_TON(?:\s|$)"


class BlocoRestSegTetoIter(_BlocoOpcaoFlagOuInt):
    """
    Flag para ativar teto de iterações das restrições de segurança
    no DESSEM, existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "RESTSEGTETOITER"
    BEGIN_PATTERN = r"^RESTSEGTETOITER(?:\s|$)"


class BlocoRestSegLimInf(_BlocoOpcaoFlagOuInt):
    """
    Flag para considerar limite inferior nas restrições de segurança
    no DESSEM, existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "RESTSEGLIMINF"
    BEGIN_PATTERN = r"^RESTSEGLIMINF(?:\s|$)"


class BlocoUctEsperto(_BlocoOpcaoFlagOuInt):
    """
    Flag para habilitar o modo UCTESPERTO no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "UCTESPERTO"
    BEGIN_PATTERN = r"^UCTESPERTO(?:\s|$)"


class BlocoUchEsperto(_BlocoOpcaoFlagOuInt):
    """
    Flag para habilitar o modo UCHESPERTO no DESSEM
    (aceita `UCH_ESPERTO`), existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "UCHESPERTO"
    BEGIN_PATTERN = r"^UCH_?ESPERTO(?:\s|$)"


class BlocoMilpIn(_BlocoOpcaoFlagOuInt):
    """
    Flag para habilitar a opção MILPIN no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "MILPIN"
    BEGIN_PATTERN = r"^MILPIN(?:\s|$)"


class BlocoCpxPreslv(_BlocoOpcaoFlagOuInt):
    """
    Flag para habilitar o presolve do CPLEX no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "CPXPRESLV"
    BEGIN_PATTERN = r"^CPXPRESLV(?:\s|$)"


class BlocoNumRestSeg(_BlocoOpcaoInt):
    """
    Número máximo de iterações de restrições de segurança no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "NUMRESTSEG"
    BEGIN_PATTERN = r"^NUMRESTSEG(?:\s|$)"


class BlocoRestSegIper(_BlocoOpcaoInt):
    """
    Estágio inicial das restrições de segurança no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    MNEMONIC = "RESTSEGIPER"
    BEGIN_PATTERN = r"^RESTSEGIPER(?:\s|$)"


class BlocoPeninte(Block):
    """
    Fator de penalidade de intercâmbio (PENINTE) no DESSEM,
    existente no `dessopc.dat` / `operut.dat`.
    """

    BEGIN_PATTERN = r"^PENINTE(?:\s|$)"
    END_PATTERN = ""

    def __eq__(self, o: object) -> bool:
        return isinstance(o, BlocoPeninte) and bool(self.data == o.data)

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        parts = file.readline().strip().split()
        if len(parts) >= 2:
            self.data = float(parts[1].replace(",", "."))
        else:
            self.data = None

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        if self.data is not None:
            file.write(f"PENINTE {self.data}\n")
        else:
            file.write("PENINTE\n")
