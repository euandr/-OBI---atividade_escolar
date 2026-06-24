
# Tarefa escolhida: Idade de Camila [2021 - fase 1]

## Descrição da Questão

Nesta questão, são informadas as idades de três irmãs: Cibele, Camila e Celeste. Sabe-se que Cibele nasceu antes de Camila e que Celeste nasceu depois de Camila. Portanto, a idade de Camila corresponde ao valor que fica entre as outras duas idades quando os números são colocados em ordem crescente.

O objetivo do programa é ler três valores inteiros representando as idades das irmãs e determinar qual deles corresponde à idade de Camila.

### Entrada

A entrada é composta por três números inteiros, cada um informado em uma linha, representando as idades das irmãs.

### Saída

O programa deve exibir um único número inteiro correspondente à idade de Camila.

### Restrições

* 5 ≤ N ≤ 100

## Estratégia Utilizada

Para resolver o problema, utilizei a estratégia de armazenar as três idades em uma lista e ordená-las em ordem crescente, utilizando a função `sort()`. Após a ordenação, o valor que ocupa a posição central da lista representa a idade de Camila, pois ela é a irmã do meio em relação à idade. Em seguida, utilizei o fatiamento (ou indexação) para acessar o elemento do meio, no caso `[1]`.

Essa abordagem é simples, eficiente e funciona para todos os casos apresentados no problema, inclusive quando existem idades repetidas.

No arquivo  `resolucao.py `  encontra-se o código resposta para essa questão.

---

link para o site da questão [obi - idade de camila](https://olimpiada.ic.unicamp.br/pratique/pj/2021/f1/idade/)
