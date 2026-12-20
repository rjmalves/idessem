import typing

import idessem
from idessem import dessem
from idessem.dessem.modelos.respot import LM
from idessem.dessem.respot import Respot
from idessem.libs.modelos.usinas_hidreletricas import (
    HidreletricaVazaoJusanteInfluenciaPosto,
)


def test_public_exports():
    assert hasattr(idessem, "libs")
    assert hasattr(dessem, "PdoCmosist")
    assert hasattr(dessem, "PdoElev")
    assert hasattr(dessem, "PdoOperUsih")


def test_typing_annotations():
    lm_hints = typing.get_type_hints(Respot.lm)
    assert LM in typing.get_args(lm_hints["return"])
    prop_hints = typing.get_type_hints(
        HidreletricaVazaoJusanteInfluenciaPosto.codigo_usina_influenciadora.fget
    )
    assert int in typing.get_args(prop_hints["return"])
