---
name: curriculo
description: Analisa e adapta curriculos a vagas, permite escolher um ou mais idiomas e gera Markdown, HTML editavel e PDF validado sem inventar dados.
---

# Curriculo

Use o curriculo fornecido pelo usuario como unica fonte factual. Se o idioma nao for informado, pergunte qual deseja; aceite um ou varios idiomas. Se o pais da vaga nao for informado e a adaptacao depender dele, pergunte antes de alterar convencoes locais.

## Entradas

- Arquivo do curriculo: PDF, DOCX ou texto.
- Opcional: descricao da vaga, pais-alvo, idiomas desejados, formato de entrega e limite de paginas.

## Idiomas

Ofereca a escolha entre:

- Portugues brasileiro (`pt-BR`).
- Ingles (`en`); pergunte se a variante americana, britanica ou canadense for relevante.
- Frances (`fr`); pergunte se a variante francesa ou canadense for relevante.
- Espanhol (`es`); pergunte se a variante latino-americana ou europeia for relevante.

Permita selecionar mais de um idioma e gere uma versao independente para cada selecao. Nao misture idiomas no mesmo documento, exceto nomes oficiais, marcas e tecnologias. Preserve o idioma e o nivel de proficiencia declarados; nunca traduza um nivel para outro mais forte.

## Regras

- Nunca invente experiencia, numero, data, certificacao, nivel de idioma ou autorizacao de trabalho.
- Nao use uma fotografia em curriculos para vagas no Canada ou EUA, salvo pedido expresso.
- Use apenas a cidade, estado/provincia e pais no endereco.
- Nao use soft skills como competencias tecnicas.
- Use verbos no passado em bullets de experiencias encerradas em ingles e portugues. Para o cargo atual, use o presente.
- Em frances, prefira formas nominais.
- Para ATS, use titulos padrao, texto selecionavel e layout simples.
- Preserve fatos, datas e nomes oficiais. Marque dados incertos para confirmacao.
- Preserve a ordem cronologica inversa e mantenha cargos, empresas, datas, formacao, certificacoes, competencias e idiomas legiveis.
- Se houver desenvolvimento agentico, skills, subagentes ou hooks, destaque-os junto ao titulo profissional ou as competencias relevantes, sem caixa ou banner separado, salvo pedido expresso.
- Nao use uma lingua inferida do pais como substituta da escolha do usuario; ofereca alternativas quando o idioma nao estiver claro.

## Diagnostico

Antes de reescrever, classifique:

1. Dados pessoais e contato.
2. Resumo profissional.
3. Competencias tecnicas.
4. Experiencia, cargos e datas.
5. Formacao e certificacoes.
6. Idiomas e autorizacao de trabalho.

Confira que toda afirmacao nova e sustentada pelo curriculo, pela vaga ou por esclarecimento explicito do usuario. Se precisar condensar, agrupe itens relacionados sem apagar fatos importantes.

## HTML e PDF

Gere um arquivo Markdown para edicao e referencia, um HTML editavel e um PDF para cada idioma selecionado. Nao coloque dados pessoais nos arquivos da skill ou no repositorio GitHub.

Copie `assets/modelo.html` para uma pasta de trabalho temporaria e substitua o conteudo. Defina o atributo `lang` e os titulos do documento de acordo com o idioma gerado.

- A4: Brasil e Europa.
- Letter: Canada e EUA.
- Uma pagina: preserve legibilidade e priorize condensar ou remover redundancias antes de reduzir o tamanho da fonte. Nao prometa uma pagina ate verificar o PDF.
- Use uma linha por item em formacao, competencias, certificacoes e idiomas quando isso melhorar a leitura.
- Mantenha desenvolvimento agentico com Claude junto das competencias ou do titulo profissional. Nao crie um destaque visual isolado que desloque o nome ou prejudique a composicao.
- Em CV canadense, use "Professional Summary", "Technical Skills", "Professional Experience" e "Education".

Execute:

```powershell
python -I scripts/gerar_pdf.py <arquivo.html> --paginas 1 --pylib <pasta>/pylib
```

Instale as dependencias opcionais necessarias para renderizar e verificar o PDF:

```powershell
python -m pip install --target <pasta>/pylib pypdfium2 pillow
```

Se uma pagina for requisito, execute o gerador com `--paginas 1`. A verificacao deve falhar se o PDF exceder o limite ou se `pypdfium2` nao estiver disponivel. Ajuste o HTML e gere novamente; nao entregue um PDF que falhou na verificacao. Confira visualmente o PDF renderizado, os acentos, o texto selecionavel, o contato e se nenhuma secao foi cortada.

## Saida

Entregue Markdown, HTML editavel e PDF conferido para cada idioma escolhido. Na resposta, informe:

- Cargo-alvo e pais.
- Idiomas e variantes escolhidos.
- Arquivos gerados.
- Principais alteracoes.
- Dados que precisam ser confirmados pelo usuario.

## GitHub

Nao envie curriculos, PDFs, HTMLs, Markdown de curriculos, dados pessoais ou informacoes profissionais identificaveis para o GitHub por padrao.

Se o usuario pedir para publicar a skill, publique somente os arquivos da skill no repositorio indicado. Antes de enviar:

1. Confirme o repositorio e a branch de destino; mostre `git status` e revise o diff.
2. Verifique que nenhum curriculo, arquivo temporario, dado pessoal, segredo ou arquivo gerado sera incluido.
3. Se houver qualquer arquivo pessoal no diff, pare e peca orientacao; nao o envie.
4. Peca confirmacao explicita antes de fazer commit ou push. Nao publique diretamente em uma branch protegida sem autorizacao.

Uma solicitacao para publicar a skill nao autoriza publicar os curriculos produzidos pela skill. Uma solicitacao para gerar um curriculo tampouco autoriza envia-lo ao GitHub.
