from idessem.dessem.pdo_oper_usih import PdoOperUsih
import pandas as pd  # type: ignore
import pytest
from datetime import datetime
from tests.mocks.mock_open import mock_open
from unittest.mock import MagicMock, patch

from tests.mocks.arquivos.pdo_oper_usih import (
    MockPdoOperUsih,
    MockPdoOperUsih210201,
)

ARQ_TESTE = "./tests/__init__.py"

COLUNAS = [
    "estagio",
    "patamar",
    "codigo_usina",
    "nome_usina",
    "nome_submercado",
    "volume_util_inicial",
    "volume_util_inicial_p",
    "volume_util_final",
    "volume_util_final_p",
    "volume_util_maximo",
    "vazao_incremental_natural",
    "volume_incremental_natural",
    "vazao_retirada_para_usos_alternativos",
    "volume_retirado_para_usos_alternativos",
    "vazao_evaporada",
    "volume_evaporado",
    "vazao_montante",
    "volume_montante",
    "vazao_montante_periodos_passados",
    "volume_montante_periodos_passados",
    "vazao_turbinada",
    "vazao_turbinada_maxima",
    "engolimento_maximo",
    "volume_turbinado",
    "vazao_vertida",
    "volume_vertido",
    "vazao_desviada",
    "volume_desviado",
    "vazao_bombeada",
    "volume_bombeado",
    "taxa_enchimento_volume_morto",
    "volume_enchimento_volume_morto",
    "taxa_descarga_fundo",
    "volume_descaga_fundo",
    "geracao",
    "geracao_maxima",
    "geracao_minima",
    "potencia_instalada",
    "valor_agua",
    "pi_balanco_hidrico",
]


def test_atributos_encontrados_pdo_oper_usih():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE)
        assert pdo.versao is not None
        assert pdo.data_estudo is not None
        assert pdo.tabela is not None


def test_versao_pdo_oper_usih():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE)
        assert pdo.versao == "22.4.1"


def test_data_estudo_pdo_oper_usih():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE)
        assert pdo.data_estudo == datetime(year=2026, month=10, day=1)


def test_tabela_pdo_oper_usih():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE)

        assert list(pdo.tabela.columns) == COLUNAS
        assert pdo.tabela.at[0, "estagio"] == 1
        assert pdo.tabela.at[0, "patamar"] == 1
        assert pdo.tabela.at[0, "codigo_usina"] == 1
        assert pdo.tabela.at[0, "nome_usina"] == "CAMARGOS"
        assert pdo.tabela.at[0, "nome_submercado"] == "SE"
        assert pdo.tabela.at[0, "volume_util_inicial"] == 537.73
        assert pdo.tabela.at[0, "volume_util_inicial_p"] == 80.02
        assert pdo.tabela.at[0, "volume_util_final"] == 537.77
        assert pdo.tabela.at[0, "volume_util_final_p"] == 80.03
        assert pdo.tabela.at[0, "volume_util_maximo"] == 672.0
        assert pdo.tabela.at[0, "vazao_incremental_natural"] == 57.0
        assert pdo.tabela.at[0, "volume_incremental_natural"] == 0.1
        assert pdo.tabela.at[0, "vazao_retirada_para_usos_alternativos"] == 0.2
        assert pdo.tabela.at[0, "volume_retirado_para_usos_alternativos"] == 0.0
        assert pdo.tabela.at[0, "vazao_evaporada"] == 0.37
        assert pdo.tabela.at[0, "volume_evaporado"] == 0.0
        assert pdo.tabela.at[0, "vazao_montante"] == 0.0
        assert pdo.tabela.at[0, "volume_montante"] == 0.0
        assert pdo.tabela.at[0, "vazao_montante_periodos_passados"] == 0.0
        assert pdo.tabela.at[0, "volume_montante_periodos_passados"] == 0.0
        assert pdo.tabela.at[0, "vazao_turbinada"] == 34.01
        assert pdo.tabela.at[0, "vazao_turbinada_maxima"] == 107.0
        assert pdo.tabela.at[0, "engolimento_maximo"] == 107.65
        assert pdo.tabela.at[0, "volume_turbinado"] == 0.06
        assert pdo.tabela.at[0, "vazao_vertida"] == 0.0
        assert pdo.tabela.at[0, "volume_vertido"] == 0.0
        assert pdo.tabela.at[0, "vazao_desviada"] == 0.0
        assert pdo.tabela.at[0, "volume_desviado"] == 0.0
        assert pdo.tabela.at[0, "vazao_bombeada"] == 0.0
        assert pdo.tabela.at[0, "volume_bombeado"] == 0.0
        assert pdo.tabela.at[0, "taxa_enchimento_volume_morto"] is None
        assert pdo.tabela.at[0, "volume_enchimento_volume_morto"] is None
        assert pdo.tabela.at[0, "taxa_descarga_fundo"] is None
        assert pdo.tabela.at[0, "volume_descaga_fundo"] is None
        assert pdo.tabela.at[0, "geracao"] == 7.58
        assert pdo.tabela.at[0, "geracao_maxima"] == 23.0
        assert pdo.tabela.at[0, "geracao_minima"] == 0.0
        assert pdo.tabela.at[0, "potencia_instalada"] == 46.0
        assert pdo.tabela.at[0, "valor_agua"] == 118.8
        assert pdo.tabela.at[0, "pi_balanco_hidrico"] == 206.01


def test_tabela_ausente_pdo_oper_usih():
    cabecalho = MockPdoOperUsih[: MockPdoOperUsih.index("\n", 10)]
    m: MagicMock = mock_open(read_data="".join(cabecalho))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE)
        assert pdo.versao == "22.4.1"
        assert pdo.tabela is None


def test_eq_pdo_oper_usih():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih))
    with patch("builtins.open", m):
        pdo1 = PdoOperUsih.read(ARQ_TESTE)
        pdo2 = PdoOperUsih.read(ARQ_TESTE)
        assert pdo1 == pdo2


def test_neq_pdo_oper_usih():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih))
    with patch("builtins.open", m):
        pdo1 = PdoOperUsih.read(ARQ_TESTE)
        pdo2 = PdoOperUsih.read(ARQ_TESTE)
        pdo1.tabela.iloc[0, 0] = -1
        assert pdo1 != pdo2


@pytest.mark.parametrize("versao", ["22.3.0", "22.4.1", "23"])
def test_read_version_pdo_oper_usih_le_pi_balanco_hidrico(versao):
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE, version=versao)
        assert list(pdo.tabela.columns) == COLUNAS
        assert pdo.tabela.at[0, "pi_balanco_hidrico"] == 206.01


def test_atributos_encontrados_pdo_oper_usih_210201():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih210201))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE, version="21.2.1")
        assert pdo.versao is not None
        assert pdo.data_estudo is not None
        assert pdo.tabela is not None


def test_versao_pdo_oper_usih_210201():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih210201))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE, version="21.2.1")
        assert pdo.versao == "21.2.1"


def test_data_estudo_pdo_oper_usih_210201():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih210201))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE, version="21.2.1")
        assert pdo.data_estudo == datetime(year=2025, month=11, day=18)


def test_tabela_pdo_oper_usih_210201():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih210201))
    with patch("builtins.open", m):
        pdo = PdoOperUsih.read(ARQ_TESTE, version="21.2.1")

        assert list(pdo.tabela.columns) == COLUNAS
        assert pdo.tabela.at[0, "estagio"] == 1
        assert pdo.tabela.at[0, "patamar"] == 1
        assert pdo.tabela.at[0, "codigo_usina"] == 1
        assert pdo.tabela.at[0, "nome_usina"] == "CAMARGOS"
        assert pdo.tabela.at[0, "nome_submercado"] == "SE"
        assert pdo.tabela.at[0, "volume_util_inicial"] == 345.0
        assert pdo.tabela.at[0, "volume_util_inicial_p"] == 51.34
        assert pdo.tabela.at[0, "volume_util_final"] == 345.01
        assert pdo.tabela.at[0, "volume_util_final_p"] == 51.34
        assert pdo.tabela.at[0, "volume_util_maximo"] == 672.0
        assert pdo.tabela.at[0, "vazao_incremental_natural"] == 50.0
        assert pdo.tabela.at[0, "volume_incremental_natural"] == 0.09
        assert pdo.tabela.at[0, "vazao_retirada_para_usos_alternativos"] == 0.2
        assert pdo.tabela.at[0, "volume_retirado_para_usos_alternativos"] == 0.0
        assert pdo.tabela.at[0, "vazao_evaporada"] == 0.08
        assert pdo.tabela.at[0, "volume_evaporado"] == 0.0
        assert pdo.tabela.at[0, "vazao_montante"] == 0.0
        assert pdo.tabela.at[0, "volume_montante"] == 0.0
        assert pdo.tabela.at[0, "vazao_montante_periodos_passados"] == 0.0
        assert pdo.tabela.at[0, "volume_montante_periodos_passados"] == 0.0
        assert pdo.tabela.at[0, "vazao_turbinada"] == 46.64
        assert pdo.tabela.at[0, "vazao_turbinada_maxima"] == 214.0
        assert pdo.tabela.at[0, "engolimento_maximo"] == 209.49
        assert pdo.tabela.at[0, "volume_turbinado"] == 0.08
        assert pdo.tabela.at[0, "vazao_vertida"] == 0.0
        assert pdo.tabela.at[0, "volume_vertido"] == 0.0
        assert pdo.tabela.at[0, "vazao_desviada"] == 0.0
        assert pdo.tabela.at[0, "volume_desviado"] == 0.0
        assert pdo.tabela.at[0, "vazao_bombeada"] == 0.0
        assert pdo.tabela.at[0, "volume_bombeado"] == 0.0
        assert pdo.tabela.at[0, "taxa_enchimento_volume_morto"] is None
        assert pdo.tabela.at[0, "volume_enchimento_volume_morto"] is None
        assert pdo.tabela.at[0, "taxa_descarga_fundo"] is None
        assert pdo.tabela.at[0, "volume_descaga_fundo"] is None
        assert pdo.tabela.at[0, "geracao"] == 9.07
        assert pdo.tabela.at[0, "geracao_maxima"] == 46.0
        assert pdo.tabela.at[0, "geracao_minima"] == 0.0
        assert pdo.tabela.at[0, "potencia_instalada"] == 46.0
        assert pdo.tabela.at[0, "valor_agua"] == 668.85
        assert pd.isna(pdo.tabela.at[0, "pi_balanco_hidrico"])


def test_eq_pdo_oper_usih_210201():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih210201))
    with patch("builtins.open", m):
        pdo1 = PdoOperUsih.read(ARQ_TESTE, version="21.2.1")
        pdo2 = PdoOperUsih.read(ARQ_TESTE, version="21.2.1")
        assert pdo1 == pdo2


def test_neq_pdo_oper_usih_210201():
    m: MagicMock = mock_open(read_data="".join(MockPdoOperUsih210201))
    with patch("builtins.open", m):
        pdo1 = PdoOperUsih.read(ARQ_TESTE, version="21.2.1")
        pdo2 = PdoOperUsih.read(ARQ_TESTE, version="21.2.1")
        pdo1.tabela.iloc[0, 0] = -1
        assert pdo1 != pdo2
