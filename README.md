# BioSeq Explorer

Projeto introdutório desenvolvido por **Linda Sales e Lorena Reinaldo** no âmbito do **PyLadies Bioinformática**. O pacote reúne funções simples para validar e analisar sequências de DNA.

## Funcionalidades

| Função | Descrição |
| --- | --- |
| `validar_dna(dna)` | Confere se a sequência não está vazia e contém apenas A, T, C e G. |
| `contar_nucleotideos(dna)` | Conta cada nucleotídeo da sequência. |
| `calcular_gc(dna)` | Calcula a porcentagem de G e C em relação ao total de bases. |
| `complementar_dna(dna)` | Obtém a fita complementar por pareamento A–T e C–G. |

As funções aceitam letras maiúsculas e as quatro bases convencionais do DNA (`A`, `T`, `C` e `G`). Entradas vazias, que não sejam texto ou que contenham outros caracteres são rejeitadas: `validar_dna` retorna `False`, e as funções de contagem, percentual GC e complementaridade retornam `None`. A complementaridade mantém a ordem das posições da sequência de entrada; portanto, o resultado não é o reverso-complementar escrito no sentido 5′→3′.

## Instalação e uso

Requer Python 3.8 ou superior. As funcionalidades do pacote não têm dependências de execução. Na pasta do repositório, instale o pacote em modo editável:

```bash
python -m pip install -e ".[test]"
```

O extra `test` instala o pytest para executar a suíte automatizada. Para usar as funções do pacote:

```python
from bioseq_explorer import (
    validar_dna,
    contar_nucleotideos,
    calcular_gc,
    complementar_dna,
)

sequencia = "ATGCCGTA"

print(validar_dna(sequencia))
print(contar_nucleotideos(sequencia))
print(calcular_gc(sequencia))
print(complementar_dna(sequencia))
```

Saída:

```text
True
{'A': 2, 'T': 2, 'C': 2, 'G': 2}
50.0
TACGGCAT
```

## Testes automatizados

A suíte em `tests/test_bioseq_functions.py` cobre sequências válidas de diferentes composições e comprimentos, entradas vazias, bases inválidas, letras minúsculas e valores que não são texto. Também verifica os resultados das quatro funcionalidades: validação, contagem, percentual GC e complementaridade.

Execute os testes na raiz do repositório:

```bash
pytest -v
```

O resumo e a cobertura dos testes realizados para o segundo checkpoint estão em [`evidencias/checkpoint_2/README.md`](evidencias/checkpoint_2/README.md).

## Limitações e próximos passos

Esta versão não lê arquivos FASTA, consulta bancos de dados, alinha sequências ou analisa variantes. Também não interpreta códigos de ambiguidade de nucleotídeos. Transcrição, tradução e interface gráfica são possibilidades futuras, mas não fazem parte desta versão.

## Autoria

**Linda Sales e Lorena Reinaldo**, dupla participante do PyLadies Bioinformática.

## Referências

- [Documentação oficial do Python](https://docs.python.org/3/)
- [NCBI](https://www.ncbi.nlm.nih.gov/) — referência para exploração futura de sequências biológicas.
