from idessem.dessem.modelos.operut import (
    BlocoInitUT,
    BlocoOper,
    BlocoUctPar,
    BlocoUcTerm,
    BlocoPint,
    BlocoRegraNPTV,
    BlocoAvlCmo,
    BlocoCplexLog,
    BlocoUctBusLoc,
    BlocoUctHeurFp,
    BlocoConstDados,
    BlocoAjusteFcf,
    BlocoTolerIlh,
    BlocoCrossover,
    BlocoEngolimento,
    BlocoTrataInviabIlha,
    BlocoZeraLimUh,
    BlocoDeficit,
    BlocoPeninte,
    BlocoSolverTd,
    BlocoPrsvlPlFinal,
    BlocoElimCortes,
    BlocoTrataTermTon,
    BlocoNumRestSeg,
    BlocoRestSegTetoIter,
    BlocoRestSegLimInf,
    BlocoRestSegIper,
    BlocoUctEsperto,
    BlocoUchEsperto,
    BlocoMilpIn,
    BlocoCpxPreslv,
)

from cfinterface.files.blockfile import BlockFile
from typing import Any, TypeVar, Optional, List, Union
import pandas as pd  # type: ignore


class Operut(BlockFile):
    """
    Armazena os dados de entrada do DESSEM referentes às
    configurações da operação das usinas térmelétricas.

    """

    T = TypeVar("T")

    BLOCKS = [
        BlocoUctPar,
        BlocoUcTerm,
        BlocoPint,
        BlocoRegraNPTV,
        BlocoAvlCmo,
        BlocoCplexLog,
        BlocoUctBusLoc,
        BlocoUctHeurFp,
        BlocoConstDados,
        BlocoAjusteFcf,
        BlocoTolerIlh,
        BlocoCrossover,
        BlocoEngolimento,
        BlocoTrataInviabIlha,
        BlocoZeraLimUh,
        BlocoDeficit,
        BlocoPeninte,
        BlocoSolverTd,
        BlocoPrsvlPlFinal,
        BlocoElimCortes,
        BlocoTrataTermTon,
        BlocoNumRestSeg,
        BlocoRestSegTetoIter,
        BlocoRestSegLimInf,
        BlocoRestSegIper,
        BlocoUctEsperto,
        BlocoUchEsperto,
        BlocoMilpIn,
        BlocoCpxPreslv,
        BlocoInitUT,
        BlocoOper,
    ]

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)

    @property
    def condicoes_iniciais(self) -> Optional[pd.DataFrame]:
        """
        Tabela com as condições iniciais das UTEs.

        - codigo_usina (`int`)
        - nome_usina (`str`)
        - indice_unidade_geradora (`int`)
        - estado (`int`)
        - geracao_inicial (`float`)
        - tempo_permanencia_estado (`int`)
        - meia_hora (`int`)
        - rampa_acionamento_desligamento (`int`)
        - titulacao_inicial (`int`)
        - inflexibilidade_titulacao (`float`)

        :return: A tabela como um DataFrame
        :rtype: pd.DataFrame | None
        """
        b = self.data.get_blocks_of_type(BlocoInitUT)
        if isinstance(b, BlocoInitUT):
            return b.data[1]
        return None

    @condicoes_iniciais.setter
    def condicoes_iniciais(self, valor: pd.DataFrame) -> None:
        b = self.data.get_blocks_of_type(BlocoInitUT)
        if isinstance(b, BlocoInitUT):
            b.data[1] = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def limites_e_condicoes_operativas(self) -> Optional[pd.DataFrame]:
        """
        Tabela com os limites e condições oeprativas das unidades.

        - codigo_usina (`int`)
        - nome_usina (`str`)
        - indice_unidade_geradora (`int`)
        - dia_inicial (`int`)
        - hora_inicial (`int`)
        - meia_hora_inicial (`int`)
        - dia_final (`int`|`str`)
        - hora_final (`int`)
        - meia_hora_final (`int`)
        - geracao_minima (`float`)
        - geracao_maxima (`float`)
        - custo (`float`)

        :return: A tabela como um DataFrame
        :rtype: pd.DataFrame | None
        """
        b = self.data.get_blocks_of_type(BlocoOper)
        if isinstance(b, BlocoOper):
            return b.data[1]
        return None

    @limites_e_condicoes_operativas.setter
    def limites_e_condicoes_operativas(self, valor: pd.DataFrame) -> None:
        b = self.data.get_blocks_of_type(BlocoOper)
        if isinstance(b, BlocoOper):
            b.data[1] = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def uctpar(self) -> Optional[int]:
        """
        Número de threads utilizadas para o processamento paralelo.

        :return: O valor do flag
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoUctPar)
        if isinstance(b, BlocoUctPar):
            return b.data
        return None

    @uctpar.setter
    def uctpar(self, valor: int) -> None:
        b = self.data.get_blocks_of_type(BlocoUctPar)
        if isinstance(b, BlocoUctPar):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def ucterm(self) -> Optional[int]:
        """
        Metodologia de solução para inclusão de rede e UCT.

        :return: O valor do flag
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoUcTerm)
        if isinstance(b, BlocoUcTerm):
            return b.data
        return None

    @ucterm.setter
    def ucterm(self, valor: int) -> None:
        b = self.data.get_blocks_of_type(BlocoUcTerm)
        if isinstance(b, BlocoUcTerm):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def pint(self) -> Optional[str]:
        """
        Flag para ativar metodologia de pontos interiores.

        :return: O flag
        :rtype: str | None
        """
        b = self.data.get_blocks_of_type(BlocoPint)
        if isinstance(b, BlocoPint):
            return "PINT"
        return None

    @property
    def regranptv(self) -> Optional[List[int]]:
        """
        Definição de valores default para a função de produção
        hidráulica.

        :return: Lista com os flag
        :rtype: list | None
        """
        b = self.data.get_blocks_of_type(BlocoRegraNPTV)
        if isinstance(b, BlocoRegraNPTV):
            return b.data
        return None

    @regranptv.setter
    def regranptv(self, valor: List[int]) -> None:
        b = self.data.get_blocks_of_type(BlocoRegraNPTV)
        if isinstance(b, BlocoRegraNPTV):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def avlcmo(self) -> Optional[int]:
        """
        Impressão dos arquivos de avalição de CMO.

        :return: O valor do flag
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoAvlCmo)
        if isinstance(b, BlocoAvlCmo):
            return b.data
        return None

    @avlcmo.setter
    def avlcmo(self, valor: int) -> None:
        b = self.data.get_blocks_of_type(BlocoAvlCmo)
        if isinstance(b, BlocoAvlCmo):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def cplexlog(self) -> Optional[str]:
        """
        Flag para habilitar a impressão de arquivo log do CPLEX.

        :return: O flag
        :rtype: str | None
        """
        b = self.data.get_blocks_of_type(BlocoCplexLog)
        if isinstance(b, BlocoCplexLog):
            return "CPLEXLOG"
        return None

    @property
    def uctbusloc(self) -> Optional[str]:
        """
        Flag para habilitar a busca local.

        :return: O flag
        :rtype: str | None
        """
        b = self.data.get_blocks_of_type(BlocoUctBusLoc)
        if isinstance(b, BlocoUctBusLoc):
            return "UCTBUSLOC"
        return None

    @property
    def uctheurfp(self) -> Optional[List[int]]:
        """
        Metodologia Feasibility Pump com Busca Local
        e Fixação de Variáveis de Status.

        :return: Lista com os flag
        :rtype: list | None
        """
        b = self.data.get_blocks_of_type(BlocoUctHeurFp)
        if isinstance(b, BlocoUctHeurFp):
            return b.data
        return None

    @uctheurfp.setter
    def uctheurfp(self, valor: List[int]) -> None:
        b = self.data.get_blocks_of_type(BlocoUctHeurFp)
        if isinstance(b, BlocoUctHeurFp):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def constdados(self) -> Optional[List[int]]:
        """
        Consistência de dados.

        :return: Lista com os flag
        :rtype: list | None
        """
        b = self.data.get_blocks_of_type(BlocoConstDados)
        if isinstance(b, BlocoConstDados):
            return b.data
        return None

    @constdados.setter
    def constdados(self, valor: List[int]) -> None:
        b = self.data.get_blocks_of_type(BlocoConstDados)
        if isinstance(b, BlocoConstDados):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def ajustefcf(self) -> Optional[List[int]]:
        """
        Ajuste da função de custo futuro.

        :return: Lista com os flag
        :rtype: list | None
        """
        b = self.data.get_blocks_of_type(BlocoAjusteFcf)
        if isinstance(b, BlocoAjusteFcf):
            return b.data
        return None

    @ajustefcf.setter
    def ajustefcf(self, valor: List[int]) -> None:
        b = self.data.get_blocks_of_type(BlocoAjusteFcf)
        if isinstance(b, BlocoAjusteFcf):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def tolerilh(self) -> Optional[int]:
        """
        Tolerância nas equações de demanda por ilha.

        :return: O valor do flag
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoTolerIlh)
        if isinstance(b, BlocoTolerIlh):
            return b.data
        return None

    @tolerilh.setter
    def tolerilh(self, valor: int) -> None:
        b = self.data.get_blocks_of_type(BlocoTolerIlh)
        if isinstance(b, BlocoTolerIlh):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def crossover(self) -> Optional[List[int]]:
        """
        Metodologia Feasibility Pump com Busca Local
        e Fixação de Variáveis de Status.

        :return: Lista com os flag
        :rtype: list | None
        """
        b = self.data.get_blocks_of_type(BlocoCrossover)
        if isinstance(b, BlocoCrossover):
            return b.data
        return None

    @crossover.setter
    def crossover(self, valor: List[int]) -> None:
        b = self.data.get_blocks_of_type(BlocoCrossover)
        if isinstance(b, BlocoCrossover):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def engolimento(self) -> Optional[int]:
        """
        Consideração do engolimento máximo.

        :return: O valor do flag
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoEngolimento)
        if isinstance(b, BlocoEngolimento):
            return b.data
        return None

    @engolimento.setter
    def engolimento(self, valor: int) -> None:
        b = self.data.get_blocks_of_type(BlocoEngolimento)
        if isinstance(b, BlocoEngolimento):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def tratainviabilha(self) -> Optional[int]:
        """
        Tratamento automático de inviabilidades de ilha elétrica.

        :return: O valor do flag
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoTrataInviabIlha)
        if isinstance(b, BlocoTrataInviabIlha):
            return b.data
        return None

    @tratainviabilha.setter
    def tratainviabilha(self, valor: int) -> None:
        b = self.data.get_blocks_of_type(BlocoTrataInviabIlha)
        if isinstance(b, BlocoTrataInviabIlha):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def zeralimuh(self) -> Optional[Union[str, int]]:
        """
        Flag para zerar limites hidráulicos conflitantes.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoZeraLimUh)
        if isinstance(b, BlocoZeraLimUh):
            return b.data
        return None

    @zeralimuh.setter
    def zeralimuh(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoZeraLimUh)
        if isinstance(b, BlocoZeraLimUh):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def deficit(self) -> Optional[Union[str, int]]:
        """
        Flag para habilitação/configuração do déficit.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoDeficit)
        if isinstance(b, BlocoDeficit):
            return b.data
        return None

    @deficit.setter
    def deficit(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoDeficit)
        if isinstance(b, BlocoDeficit):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def peninte(self) -> Optional[float]:
        """
        Fator de penalidade de intercâmbio (PENINTE).

        :return: O valor do fator
        :rtype: float | None
        """
        b = self.data.get_blocks_of_type(BlocoPeninte)
        if isinstance(b, BlocoPeninte):
            return b.data
        return None

    @peninte.setter
    def peninte(self, valor: float) -> None:
        b = self.data.get_blocks_of_type(BlocoPeninte)
        if isinstance(b, BlocoPeninte):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def solvertd(self) -> Optional[Union[str, int]]:
        """
        Flag para tratamento de soleira de vertedouro.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoSolverTd)
        if isinstance(b, BlocoSolverTd):
            return b.data
        return None

    @solvertd.setter
    def solvertd(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoSolverTd)
        if isinstance(b, BlocoSolverTd):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def prsvlplfinal(self) -> Optional[Union[str, int]]:
        """
        Flag para preservação de solução no PL final.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoPrsvlPlFinal)
        if isinstance(b, BlocoPrsvlPlFinal):
            return b.data
        return None

    @prsvlplfinal.setter
    def prsvlplfinal(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoPrsvlPlFinal)
        if isinstance(b, BlocoPrsvlPlFinal):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def elimcortes(self) -> Optional[Union[str, int]]:
        """
        Flag para eliminação de cortes redundantes da FCF.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoElimCortes)
        if isinstance(b, BlocoElimCortes):
            return b.data
        return None

    @elimcortes.setter
    def elimcortes(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoElimCortes)
        if isinstance(b, BlocoElimCortes):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def tratatermton(self) -> Optional[Union[str, int]]:
        """
        Flag para tratamento de tempo mínimo ligado térmico (TON).

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoTrataTermTon)
        if isinstance(b, BlocoTrataTermTon):
            return b.data
        return None

    @tratatermton.setter
    def tratatermton(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoTrataTermTon)
        if isinstance(b, BlocoTrataTermTon):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def numrestseg(self) -> Optional[int]:
        """
        Número máximo de iterações de restrições de segurança.

        :return: O valor do parâmetro
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoNumRestSeg)
        if isinstance(b, BlocoNumRestSeg):
            return b.data
        return None

    @numrestseg.setter
    def numrestseg(self, valor: int) -> None:
        b = self.data.get_blocks_of_type(BlocoNumRestSeg)
        if isinstance(b, BlocoNumRestSeg):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def restsegtetoiter(self) -> Optional[Union[str, int]]:
        """
        Flag para ativar teto de iterações das restrições de segurança.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoRestSegTetoIter)
        if isinstance(b, BlocoRestSegTetoIter):
            return b.data
        return None

    @restsegtetoiter.setter
    def restsegtetoiter(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoRestSegTetoIter)
        if isinstance(b, BlocoRestSegTetoIter):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def restsegliminf(self) -> Optional[Union[str, int]]:
        """
        Flag para considerar limite inferior nas restrições de segurança.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoRestSegLimInf)
        if isinstance(b, BlocoRestSegLimInf):
            return b.data
        return None

    @restsegliminf.setter
    def restsegliminf(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoRestSegLimInf)
        if isinstance(b, BlocoRestSegLimInf):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def restsegiper(self) -> Optional[int]:
        """
        Estágio inicial das restrições de segurança.

        :return: O valor do parâmetro
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoRestSegIper)
        if isinstance(b, BlocoRestSegIper):
            return b.data
        return None

    @restsegiper.setter
    def restsegiper(self, valor: int) -> None:
        b = self.data.get_blocks_of_type(BlocoRestSegIper)
        if isinstance(b, BlocoRestSegIper):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def uctesperto(self) -> Optional[Union[str, int]]:
        """
        Flag para habilitar o modo UCTESPERTO.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoUctEsperto)
        if isinstance(b, BlocoUctEsperto):
            return b.data
        return None

    @uctesperto.setter
    def uctesperto(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoUctEsperto)
        if isinstance(b, BlocoUctEsperto):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def uchesperto(self) -> Optional[Union[str, int]]:
        """
        Flag para habilitar o modo UCHESPERTO.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoUchEsperto)
        if isinstance(b, BlocoUchEsperto):
            return b.data
        return None

    @uchesperto.setter
    def uchesperto(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoUchEsperto)
        if isinstance(b, BlocoUchEsperto):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def milpin(self) -> Optional[Union[str, int]]:
        """
        Flag para habilitar a opção MILPIN.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoMilpIn)
        if isinstance(b, BlocoMilpIn):
            return b.data
        return None

    @milpin.setter
    def milpin(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoMilpIn)
        if isinstance(b, BlocoMilpIn):
            b.data = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def cpxpreslv(self) -> Optional[Union[str, int]]:
        """
        Flag para habilitar o presolve do CPLEX.

        :return: O valor do flag
        :rtype: str | int | None
        """
        b = self.data.get_blocks_of_type(BlocoCpxPreslv)
        if isinstance(b, BlocoCpxPreslv):
            return b.data
        return None

    @cpxpreslv.setter
    def cpxpreslv(self, valor: Union[str, int]) -> None:
        b = self.data.get_blocks_of_type(BlocoCpxPreslv)
        if isinstance(b, BlocoCpxPreslv):
            b.data = valor
        else:
            raise ValueError("Campo não lido")
