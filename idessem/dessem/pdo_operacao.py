from idessem.dessem.modelos.pdo_operacao import (
    BlocoCustos,
    BlocoCortesAtivos,
    BlocoDiscretizacaoTempo,
)
from idessem.dessem.modelos.arquivos.arquivocsv import (
    DataEstudo,
    VersaoModelo,
)
from cfinterface.files.blockfile import BlockFile
from typing import Any, Optional, Type, TypeVar
from datetime import datetime
import pandas as pd  # type: ignore
from cfinterface.components.block import Block


class PdoOperacao(BlockFile):
    """
    Armazena os dados de operação do DESSEM.

    Essa classe lida com as informações de saída fornecidas pelo arquivo PDO_OPERACAO.
    """

    BLOCKS = [
        VersaoModelo,
        DataEstudo,
        BlocoDiscretizacaoTempo,
        BlocoCustos,
        BlocoCortesAtivos,
    ]
    ENCODING = "iso-8859-1"
    T = TypeVar("T")

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)
        self.__custos_operacao = None
        self.__cortes_ativos: Optional[pd.DataFrame] = None

    def __concatena_blocos(self, bloco: Type[T]) -> Optional[pd.DataFrame]:
        """
        Adiciona uma coluna com o estágio de cada bloco.
        :param bloco: O tipo de bloco
        :type bloco: Type[T]
        :return: O DataFrame com os estágios
        :rtype: pd.DataFrame
        """
        df = None
        for i, b in enumerate(self.data.of_type(bloco)):
            if not isinstance(b, Block):
                continue
            df_estagio = b.data
            if df is None:
                df = df_estagio
            else:
                df = pd.concat([df, df_estagio], ignore_index=True)
        if df is not None:
            return df
        return None

    @property
    def versao(self) -> Optional[str]:
        """
        A versão do modelo utilizada para executar o caso.

        :return: A versão do modelo
        :rtype: str | None
        """
        b = self.data.get_blocks_of_type(VersaoModelo)
        if isinstance(b, VersaoModelo):
            return b.data
        return None

    @property
    def data_estudo(self) -> Optional[datetime]:
        """
        A data base utilizada na configuração do estudo.

        :return: A data como objeto
        :rtype: datetime | None
        """
        b = self.data.get_blocks_of_type(DataEstudo)
        if isinstance(b, DataEstudo):
            return b.data
        return None

    @property
    def discretizacao(self) -> pd.DataFrame:
        """
        Obtém tabela com informações referentes a discretização
        de tempo do estudo.

        - estagio (`int`)
        - data_inicial (`datetime`)
        - data_final (`datetime`)
        - duracao (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        b = self.data.get_blocks_of_type(BlocoDiscretizacaoTempo)
        if isinstance(b, BlocoDiscretizacaoTempo):
            return b.data
        return None

    @property
    def custos_operacao(self) -> pd.DataFrame:
        """
        Obtém tabela com informações referentes aos custos de operação.

        - estagio (`int`)
        - custo_presente (`float`)
        - custo_futuro (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        if self.__custos_operacao is None:
            self.__custos_operacao = self.__concatena_blocos(BlocoCustos)
        return self.__custos_operacao

    def __concatena_cortes_ativos(self) -> Optional[pd.DataFrame]:
        dfs: list[pd.DataFrame] = []
        for i, b in enumerate(self.data.of_type(BlocoCortesAtivos), start=1):
            if not isinstance(b, BlocoCortesAtivos) or b.data is None:
                continue
            estagio = i
            prev = b.previous
            while prev is not None:
                if (
                    isinstance(prev, BlocoCustos)
                    and prev.data is not None
                    and not prev.data.empty
                ):
                    estagio = int(prev.data["estagio"].iloc[0])
                    break
                prev = prev.previous
            df_estagio = b.data.copy()
            df_estagio.insert(0, "estagio", estagio)
            dfs.append(df_estagio)
        if dfs:
            return pd.concat(dfs, ignore_index=True)
        return None

    @property
    def cortes_ativos(self) -> Optional[pd.DataFrame]:
        """
        Obtém tabela com informações referentes aos multiplicadores dos
        cortes.

        - estagio (`int`)
        - indice_corte (`int`)
        - multiplicador (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        if self.__cortes_ativos is None:
            self.__cortes_ativos = self.__concatena_cortes_ativos()
        return self.__cortes_ativos
