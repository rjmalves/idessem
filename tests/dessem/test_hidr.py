from io import BytesIO
import struct
from unittest.mock import MagicMock, patch

import pandas as pd  # type: ignore
import pytest

from idessem.dessem.hidr import Hidr
from idessem.dessem.modelos.hidr import RegistroUHEHidr, RegistroUHEHidrF64
from tests.mocks.mock_open import mock_open


ARQ_TESTE = "./tests/mocks/arquivos/hidr.dat"
ARQ_TESTE_F64 = "./tests/mocks/arquivos/hidr_f64.dat"

# Os dois mocks são arquivos reais independentes, com quantidades de
# usinas diferentes: o mock f32 (hidr.dat) tem 600 registros e o mock
# f64 (hidr_f64.dat) tem 320.
NUM_REGISTROS_F32 = 600
NUM_REGISTROS_F64 = 320


def converte_arq_teste_para_f64() -> bytes:
    h = Hidr.read(ARQ_TESTE)
    h.converte_tamanho_registro("f64")
    buffer = BytesIO()
    h.write(buffer)
    return buffer.getvalue()


def test_registro_uhe_hidr():
    r = RegistroUHEHidr()
    with open(ARQ_TESTE, "rb") as fp:
        r.read(fp, storage="BINARY")

    assert len(r.data) == 111
    assert r.nome == "CAMARGOS"


def test_registro_uhe_hidr_f64():
    r = RegistroUHEHidrF64()
    with open(ARQ_TESTE_F64, "rb") as fp:
        r.read(fp, storage="BINARY")

    assert len(r.data) == 111
    assert r.nome == "CAMARGOS"
    assert r.posto == 1
    assert r.volume_minimo == pytest.approx(107.6, rel=1e-6)
    assert r.polinomio_volume_cota == pytest.approx(
        [893.0279, 0.06682515, -0.0001183834, 1.282643e-07, -5.560146e-11],
        rel=1e-12,
    )
    assert r.polinomio_cota_area == pytest.approx(
        [3211416.0, -10547.2, 11.54139, -0.004207735, 0.0],
        rel=1e-12,
        abs=1e-15,
    )
    assert r.canal_fuga_medio == pytest.approx(885.72906, rel=1e-6)
    assert r.data_referencia == "13-05-26"
    assert r.tipo_regulacao == "M"


def test_atributos_encontrados_hidr():
    h = Hidr.read(ARQ_TESTE)
    assert h.cadastro is not None


def test_atributos_encontrados_hidr_f64():
    h = Hidr.read(ARQ_TESTE_F64)
    assert h.cadastro is not None


def test_atributos_nao_encontrados_hidr():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        ad = Hidr.read(ARQ_TESTE)
        assert ad.cadastro is None


def test_atributos_nao_encontrados_hidr_f64():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        ad = Hidr.read(ARQ_TESTE_F64)
        assert ad.cadastro is None


def test_eq_hidr():
    h1 = Hidr.read(ARQ_TESTE)
    h2 = Hidr.read(ARQ_TESTE)
    assert h1 == h2


def test_eq_hidr_f64():
    h1 = Hidr.read(ARQ_TESTE_F64)
    h2 = Hidr.read(ARQ_TESTE_F64)
    assert h1 == h2


def test_neq_hidr():
    h1 = Hidr.read(ARQ_TESTE)
    h2 = Hidr.read(ARQ_TESTE)
    h2.cadastro.iloc[0, 0] = "TESTE"
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        h2.write(ARQ_TESTE)
        assert h1 != h2


def test_neq_hidr_f64():
    h1 = Hidr.read(ARQ_TESTE_F64)
    h2 = Hidr.read(ARQ_TESTE_F64)
    h2.cadastro.iloc[0, 0] = "TESTE"
    h2.write(BytesIO())
    assert h1 != h2


def test_deteccao_formato_792():
    # Mock f32 com 600 registros
    h = Hidr.read(ARQ_TESTE)
    assert h.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F32


def test_deteccao_formato_832():
    # Mock f64 com 320 registros
    h = Hidr.read(ARQ_TESTE_F64)
    assert h.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F64


def test_deteccao_formato_f32_320():
    # Os dois tamanhos de registro podem conter 320 ou 600 usinas. O
    # mock f32 tem 600 registros; truncamos para 320 para validar a
    # detecção do tamanho f32 menor.
    with open(ARQ_TESTE, "rb") as fp:
        conteudo = fp.read(NUM_REGISTROS_F64 * RegistroUHEHidr.TAMANHO_REGISTRO)
    h = Hidr.read(conteudo)
    assert h.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F64


def test_deteccao_formato_f64_600():
    # Converte o mock f32 (600 registros) para f64, obtendo um conteúdo
    # de 600 registros de 832 bytes, e valida a detecção desse formato.
    h32 = Hidr.read(ARQ_TESTE)
    h32.converte_tamanho_registro("f64")
    buffer = BytesIO()
    h32.write(buffer)
    h = Hidr.read(buffer.getvalue())
    assert h.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F32


def test_leitura_com_versao_explicita():
    h32 = Hidr.read(ARQ_TESTE, version="f32")
    assert h32.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    h64 = Hidr.read(ARQ_TESTE_F64, version="f64")
    assert h64.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO


def test_escrita_mantem_formato_f64():
    h64 = Hidr.read(ARQ_TESTE_F64)
    buffer = BytesIO()
    h64.write(buffer)
    assert (
        len(buffer.getvalue())
        == NUM_REGISTROS_F64 * RegistroUHEHidrF64.TAMANHO_REGISTRO
    )


def test_conversao_para_f64():
    conteudo = converte_arq_teste_para_f64()
    assert (
        len(conteudo) == NUM_REGISTROS_F32 * RegistroUHEHidrF64.TAMANHO_REGISTRO
    )
    h32 = Hidr.read(ARQ_TESTE)
    h64 = Hidr.read(conteudo)
    assert h64.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO
    pd.testing.assert_frame_equal(h32.cadastro, h64.cadastro)


def test_conversao_para_f32():
    h64 = Hidr.read(ARQ_TESTE_F64)
    h32 = Hidr.read(ARQ_TESTE_F64)
    h32.converte_tamanho_registro("f32")
    buffer = BytesIO()
    h32.write(buffer)
    assert (
        len(buffer.getvalue())
        == NUM_REGISTROS_F64 * RegistroUHEHidr.TAMANHO_REGISTRO
    )
    relido = Hidr.read(buffer.getvalue())
    assert relido.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    # A conversão para f32 perde precisão nos coeficientes dos
    # polinômios, então a comparação é aproximada
    pd.testing.assert_frame_equal(
        h64.cadastro, relido.cadastro, check_exact=False, rtol=1e-6
    )


def test_conversao_ida_e_volta_preserva_valores():
    h1 = Hidr.read(ARQ_TESTE)
    h2 = Hidr.read(ARQ_TESTE)
    h2.converte_tamanho_registro("f64")
    h2.converte_tamanho_registro("f32")
    assert h2.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    assert h1 == h2


def test_conversao_precisao_invalida():
    h = Hidr.read(ARQ_TESTE)
    with pytest.raises(ValueError, match="Precisão inválida: 'f16'"):
        h.converte_tamanho_registro("f16")


def test_conversao_para_mesmo_formato_e_noop():
    # Converter para o formato já vigente não altera os registros
    h = Hidr.read(ARQ_TESTE)
    h.converte_tamanho_registro("f32")
    assert h.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO
    assert len(h.cadastro) == NUM_REGISTROS_F32


def test_tamanho_registro_arquivo_vazio():
    # Sem registros, a propriedade retorna o tamanho padrão (792 bytes)
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        h = Hidr.read(ARQ_TESTE)
    assert h.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO


def test_deteccao_formato_desconhecido():
    # 82368 bytes não corresponde a 320 nem a 600 registros de 792 ou
    # 832 bytes, então o tamanho não é reconhecido: a leitura emite um
    # aviso e assume o formato f32 (792 bytes).
    with open(ARQ_TESTE, "rb") as fp:
        conteudo = fp.read(82368)
    with pytest.warns(UserWarning, match="não corresponde a nenhum formato"):
        h = Hidr.read(conteudo)
    assert h.tamanho_registro == RegistroUHEHidr.TAMANHO_REGISTRO


def test_leitura_escrita_hidr():
    h1 = Hidr.read(ARQ_TESTE)
    m_escrita: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m_escrita):
        h1.write(ARQ_TESTE)
        # Recupera o que foi escrito
        chamadas = m_escrita.mock_calls
        linhas_escritas = [
            chamadas[i].args[0] for i in range(1, len(chamadas) - 1)
        ]
    m_releitura: MagicMock = mock_open(read_data=b"".join(linhas_escritas))
    with patch("builtins.open", m_releitura):
        h2 = Hidr.read(ARQ_TESTE)
        assert h1 == h2


def test_leitura_escrita_hidr_f64():
    h1 = Hidr.read(ARQ_TESTE_F64)
    buffer = BytesIO()
    h1.write(buffer)
    h2 = Hidr.read(buffer.getvalue())
    assert h2.tamanho_registro == RegistroUHEHidrF64.TAMANHO_REGISTRO
    assert h1 == h2


def test_hidr_preserva_bytes_opacos_e_latin1_f32():
    with open(ARQ_TESTE, "rb") as fp:
        raw = bytearray(fp.read(RegistroUHEHidr.TAMANHO_REGISTRO))
    raw[0:12] = "SÃO SIMÃO".ljust(12).encode("latin-1")
    raw[196:200] = struct.pack("<f", 123.45)
    raw[748:787] = "OBSERVAÇÃO ÚNICA".ljust(39).encode("latin-1")
    h = Hidr.read(bytes(raw), version="f32")
    assert h.cadastro.iloc[0]["nome_usina"] == "SÃO SIMÃO"
    assert h.cadastro.iloc[0]["observacao"] == "OBSERVAÇÃO ÚNICA"
    buf = BytesIO()
    h.write(buf)
    out = buf.getvalue()
    assert len(out) == RegistroUHEHidr.TAMANHO_REGISTRO
    assert out[0:12] == bytes(raw[0:12])
    assert out[196:496] == bytes(raw[196:496])
    assert out[748:787] == bytes(raw[748:787])


def test_hidr_preserva_bytes_opacos_e_latin1_f64():
    with open(ARQ_TESTE_F64, "rb") as fp:
        raw = bytearray(fp.read(RegistroUHEHidrF64.TAMANHO_REGISTRO))
    raw[0:12] = "SÃO SIMÃO".ljust(12).encode("latin-1")
    raw[236:240] = struct.pack("<f", 123.45)
    raw[788:827] = "OBSERVAÇÃO ÚNICA".ljust(39).encode("latin-1")
    h = Hidr.read(bytes(raw), version="f64")
    assert h.cadastro.iloc[0]["nome_usina"] == "SÃO SIMÃO"
    assert h.cadastro.iloc[0]["observacao"] == "OBSERVAÇÃO ÚNICA"
    buf = BytesIO()
    h.write(buf)
    out = buf.getvalue()
    assert len(out) == RegistroUHEHidrF64.TAMANHO_REGISTRO
    assert out[0:12] == bytes(raw[0:12])
    assert out[236:536] == bytes(raw[236:536])
    assert out[788:827] == bytes(raw[788:827])

    with open(ARQ_TESTE, "rb") as fp:
        raw_f32 = bytearray(fp.read(RegistroUHEHidr.TAMANHO_REGISTRO))
    raw_f32[196:200] = struct.pack("<f", 456.78)
    h32 = Hidr.read(bytes(raw_f32), version="f32")
    h32.converte_tamanho_registro("f64")
    buf_conv = BytesIO()
    h32.write(buf_conv)
    out_conv = buf_conv.getvalue()
    assert len(out_conv) == RegistroUHEHidrF64.TAMANHO_REGISTRO
    assert out_conv[236:536] == bytes(raw_f32[196:496])


def test_hidr_atualiza_maquinas_conjunto_na_escrita():
    with open(ARQ_TESTE, "rb") as fp:
        raw = fp.read(RegistroUHEHidr.TAMANHO_REGISTRO)
    h1 = Hidr.read(raw, version="f32")
    orig = int(h1.cadastro.loc[1, "maquinas_conjunto_1"])
    h1.cadastro.loc[1, "maquinas_conjunto_1"] = orig + 5
    buf = BytesIO()
    h1.write(buf)
    h2 = Hidr.read(buf.getvalue(), version="f32")
    assert int(h2.cadastro.loc[1, "maquinas_conjunto_1"]) == orig + 5


def test_hidr_rejeita_texto_fora_de_latin1_na_escrita():
    import pytest

    with open(ARQ_TESTE, "rb") as fp:
        raw = fp.read(RegistroUHEHidr.TAMANHO_REGISTRO)
    h = Hidr.read(raw, version="f32")
    h.cadastro.loc[1, "nome_usina"] = "USINA €"
    with pytest.raises(UnicodeEncodeError):
        h.write(BytesIO())
