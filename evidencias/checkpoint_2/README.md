# Evidências do segundo checkpoint

## Escopo

Suíte automatizada com pytest para validar as funcionalidades de DNA já implementadas no pacote:

- validação de sequências;
- contagem de nucleotídeos;
- cálculo do percentual GC;
- geração da fita complementar, mantendo a ordem das bases.

## Cenários cobertos

Os testes incluem sequências de diferentes comprimentos e composições, uma sequência com percentual GC fracionário, entradas vazias, bases inválidas, letras minúsculas e valores que não são texto. Os resultados esperados para entradas inválidas seguem o contrato atual: `False` na validação e `None` nas demais funções.

## Como reproduzir

Na raiz do repositório, instale o extra de testes e execute:

```bash
python -m pip install -e ".[test]"
pytest -v
```

O arquivo `tests/test_bioseq_functions.py` contém os casos automatizados.

## Resultado

`pytest -q --no-header`: **41 testes passaram**. A saída integral dessa execução está em [`pytest-output.txt`](pytest-output.txt).

Durante a primeira execução, um caso de teste usava um percentual GC esperado incorreto para `ATG`; o valor foi corrigido para 100/3% (aproximadamente 33,33%). A implementação da função estava correta. A configuração `pythonpath` do pytest também garante que o comando `pytest` encontre o pacote local sem exigir instalação editável prévia.
