# ANA · Ciências Contábeis

Roadmaps por disciplina e exercícios autorais com resolução passo a passo.

Professora: **Ana Capuano**.

**[Abrir o portal](https://kennedyk1.github.io/ana/)** · [Exercícios resolvidos](https://kennedyk1.github.io/ana/exercicios/) · [Glossário](https://kennedyk1.github.io/ana/glossario/)

## Conteúdo

| Disciplina | Módulos | Exercícios | Roadmap |
| --- | ---: | ---: | --- |
| Introdução à Contabilidade | 9 | 18 | [Abrir](disciplinas/introducao-a-contabilidade/README.md) |
| Práticas Profissionais | 12 | 24 | [Abrir](disciplinas/praticas-profissionais/README.md) |

O portal reúne 21 módulos, 42 exercícios e 26 termos de consulta. Práticas Profissionais tem um módulo preparatório e onze etapas. A sequência é uma proposta de estudo; não representa a matriz completa de uma graduação.

## Como estudar

1. Leia os objetivos e conceitos do módulo.
2. Resolva as questões antes de abrir a resolução.
3. Compare as etapas e confira a resposta final.
4. Marque o módulo como concluído quando conseguir explicar o raciocínio.

O progresso é salvo apenas no navegador utilizado. Não há cadastro, envio de respostas ou armazenamento de notas. As questões são independentes; cada enunciado declara seus dados e hipóteses.

## Roadmaps

### Introdução à Contabilidade

| Módulo | Parte | Objetivo |
| --- | --- | --- |
| Módulo 01 — História e fundamentos | Fundamentos | Por que a contabilidade surgiu e como os registros se transformam em informação para decidir. |
| Módulo 02 — Contabilidade nos negócios | Fundamentos | Quem usa a informação e quais perguntas os relatórios ajudam a responder. |
| Módulo 03 — Patrimônio e suas variações | Fundamentos | Bens, direitos, obrigações e a equação que conecta os elementos patrimoniais. |
| Módulo 04 — Escrituração contábil | Registro e informação | Registre fatos com partidas dobradas e acompanhe os saldos até as demonstrações. |
| Módulo 05 — Qualidade da informação | Registro e informação | Avalie o que torna um relatório útil e compreensível para seus usuários. |
| Módulo 06 — Disponibilidades e recebíveis | Aplicações | Concilie bancos e acompanhe os direitos de recebimento da empresa. |
| Módulo 07 — Estoques | Aplicações | Da aquisição à venda: composição do custo, métodos de avaliação e baixa do estoque. |
| Módulo 08 — Ativos especiais e despesas antecipadas | Aplicações | Identifique benefícios futuros e acompanhe sua apropriação ao resultado. |
| Módulo 09 — Realizável a longo prazo | Aplicações | Classifique direitos e compreenda o efeito do tempo na mensuração. |

### Práticas Profissionais

| Módulo | Parte | Objetivo |
| --- | --- | --- |
| Preparação — Preparação e plano de contas | Implantação | Configure a estrutura de trabalho antes de registrar as operações. |
| Módulo 01 — Constituição e investimentos | Implantação | Registre o capital e os primeiros movimentos de caixa, bancos e aplicações. |
| Módulo 02 — Estrutura operacional e materiais | Implantação | Organize os insumos e separe os valores destinados a cada setor. |
| Módulo 03 — Financiamento e contratos | Implantação | Separe principal, juros e o consumo de benefícios contratados. |
| Módulo 04 — Imobilizado e ajustes | Implantação | Determine o custo de ativos operacionais e acompanhe sua utilização. |
| Módulo 05 — Folha de pagamento | Operação e custos | Separe remuneração, descontos, encargos e apropriações periódicas. |
| Módulo 06 — Gastos do período | Operação e custos | Reconheça os recursos consumidos e distribua seus valores de forma explicável. |
| Módulo 07 — Mapa de custos | Operação e custos | Conecte materiais, mão de obra e custos indiretos ao custo dos produtos. |
| Módulo 08 — Preços, vendas e estoques | Operação e custos | Defina premissas de preço e acompanhe receita, tributos do caso e custo vendido. |
| Módulo 09 — Resultado e tributos do caso | Fechamento | Estruture a apuração e aplique apenas as hipóteses tributárias fornecidas. |
| Módulo 10 — Demonstrações e notas explicativas | Fechamento | Encerre as contas de resultado e apresente os saldos com contexto. |
| Módulo 11 — Diário, Razão e conferência final | Fechamento | Finalize o trabalho com relatórios que retratem o mesmo período e os mesmos registros. |

## Conteúdo publicado

Somente textos, roadmaps e exercícios elaborados para o projeto. Não são publicados documentos originais do acervo, nomes de alunos, dados de alunos, notas, chamadas ou entregas de atividades.

## Editar e publicar

A fonte do conteúdo é [conteudo/disciplinas.json](conteudo/disciplinas.json). As páginas e os roadmaps em Markdown são gerados da mesma base.

Requer Python 3.11 ou superior, sem pacotes adicionais:

```bash
python scripts/gerar_site.py
python scripts/verificar.py
python -m http.server 8000
```

Abra `http://localhost:8000`. Após editar o conteúdo, execute novamente o gerador e inclua as páginas atualizadas no commit. O workflow também gera e verifica o portal antes da publicação no GitHub Pages.

O artefato do site inclui somente as páginas HTML geradas e os arquivos CSS, JavaScript e SVG de `assets/`.

## Critérios dos exercícios

Valores, taxas e prazos dos exercícios são premissas didáticas. Os casos de folha e tributos fornecem modelos simplificados para praticar a apuração. Cada resolução deve ser interpretada dentro dessas premissas.

## Referências

- [CPC · Documentos emitidos](https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos/)
- [CPC 00 (R2) · Estrutura Conceitual](https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos/Pronunciamento?Id=80)
- [CPC 16 (R1) · Estoques](https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos/Pronunciamento?Id=47)
- [CPC 27 · Ativo Imobilizado](https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos/Pronunciamento?Id=58)

## Próximas melhorias possíveis

- Adicionar questões de revisão e novos casos integrados.
- Ampliar as explicações com razonetes e tabelas de lançamentos.
- Criar um simulador de lançamentos com conferência de débitos e créditos.
- Acrescentar um modo de impressão organizado por módulo.
