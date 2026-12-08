import pytest
from main import anonimizar_relato, validar_entrada


def test_anonimizacao_remove_cpf_data_telefone():
    texto_com_dados = "Aluno CPF 123.456.789-00, nascido em 15/04/2016, tel (11) 98765-4321."
    resultado = anonimizar_relato(texto_com_dados)
    assert "123.456.789-00" not in resultado
    assert "15/04/2016" not in resultado
    assert "(11) 98765-4321" not in resultado
    assert "[CPF REMOVIDO]" in resultado
    assert "[DATA REMOVIDA]" in resultado
    assert "[TELEFONE REMOVIDO]" in resultado


def test_validacao_aceita_relato_valido():
    entrada = "Estudante do 3o ano apresenta agitacao motora e dispersao em atividades escritas."
    assert validar_entrada(entrada) == entrada


def test_validacao_falha_entrada_vazia():
    with pytest.raises(ValueError, match="entrada está vazia"):
        validar_entrada("   ")


def test_validacao_falha_relato_muito_curto():
    with pytest.raises(ValueError, match="muito curto"):
        validar_entrada("Aluno agitado")
