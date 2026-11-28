import pytest

from bioseq_explorer import (
    calcular_gc,
    complementar_dna,
    contar_nucleotideos,
    validar_dna,
)


@pytest.mark.parametrize("sequencia", ["A", "ATGC", "GGCC", "ATGCCGTA"])
def test_validar_dna_aceita_sequencias_canonicas(sequencia):
    assert validar_dna(sequencia) is True


@pytest.mark.parametrize(
    "sequencia",
    ["", "ATGX", "ATGU", "atgc", "ATGC 1", None, 123, ["ATGC"]],
)
def test_validar_dna_rejeita_sequencias_invalidas(sequencia):
    assert validar_dna(sequencia) is False


@pytest.mark.parametrize(
    ("sequencia", "esperado"),
    [
        ("A", 0.0),
        ("G", 100.0),
        ("ATGC", 50.0),
        ("GCGC", 100.0),
        ("ATAT", 0.0),
        ("AAGC", 50.0),
        ("ATG", pytest.approx(100 / 3)),
    ],
)
def test_calcular_gc_em_diferentes_composicoes(sequencia, esperado):
    assert calcular_gc(sequencia) == esperado


@pytest.mark.parametrize("sequencia", ["", "ATGX", "atgc", None, 123])
def test_calcular_gc_rejeita_entradas_invalidas(sequencia):
    assert calcular_gc(sequencia) is None


@pytest.mark.parametrize(
    ("sequencia", "esperado"),
    [
        ("ATGCCGTA", {"A": 2, "T": 2, "C": 2, "G": 2}),
        ("AAAA", {"A": 4, "T": 0, "C": 0, "G": 0}),
        ("GGCC", {"A": 0, "T": 0, "C": 2, "G": 2}),
    ],
)
def test_contar_nucleotideos(sequencia, esperado):
    assert contar_nucleotideos(sequencia) == esperado


@pytest.mark.parametrize("sequencia", ["", "ATGX", "atgc", None, 123])
def test_contar_nucleotideos_rejeita_entradas_invalidas(sequencia):
    assert contar_nucleotideos(sequencia) is None


@pytest.mark.parametrize(
    ("sequencia", "esperado"),
    [
        ("ATGCCGTA", "TACGGCAT"),
        ("AAAA", "TTTT"),
        ("GGCC", "CCGG"),
        ("ATGC", "TACG"),
    ],
)
def test_complementar_dna_preserva_a_ordem(sequencia, esperado):
    assert complementar_dna(sequencia) == esperado


@pytest.mark.parametrize("sequencia", ["", "ATGX", "atgc", None, 123])
def test_complementar_dna_rejeita_entradas_invalidas(sequencia):
    assert complementar_dna(sequencia) is None
