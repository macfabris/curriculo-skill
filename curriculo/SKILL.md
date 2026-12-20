---
name: curriculo
description: Analisa curriculo, adapta o conteudo para uma vaga e gera HTML/PDF em portugues, ingles ou frances, sem inventar dados.
---

# Curriculo

Use o curriculo fornecido pelo usuario como unica fonte factual. Para vaga em outro pais, adapte formato, cargo e status conforme o pais.

## Entradas

- Arquivo do curriculo: PDF, DOCX ou texto.
- Opcional: foto, exemplos de curriculo, idiomas, numero de paginas e pais da vaga.

## Regras

- Nunca invente experiencia, numero, data, certificacao, nivel de idioma ou autorizacao de trabalho.
- Nao use uma fotografia em curriculos para vagas no Canada ou EUA, salvo pedido expresso.
- Use apenas a cidade, estado/provincia e pais no endereco.
- Nao use soft skills como competencias tecnicas.
- Use verbos no passado em bullets em ingles e portugues.
- Em frances, prefira formas nominais.
- Para ATS, use titulos padrao, texto selecionavel e layout simples.
- Preserve fatos, datas e nomes oficiais. Marque dados incertos para confirmacao.

## Diagnostico

Antes de reescrever, classifique:

1. Dados pessoais e contato.
2. Resumo profissional.
3. Competencias tecnicas.
4. Experiencia, cargos e datas.
5. Formacao e certificacoes.
6. Idiomas e autorizacao de trabalho.

## HTML e PDF

Copie `assets/modelo.html` para uma pasta de trabalho temporaria e substitua o conteudo.

- A4: Brasil e Europa.
- Letter: Canada e EUA.
- Uma pagina: priorize cortar conteudo antes de reduzir o tamanho da fonte abaixo de 10pt.
- Em CV canadense, use "Professional Summary", "Technical Skills", "Professional Experience" e "Education".

Execute:

```powershell
python -I scripts/gerar_pdf.py <arquivo.html> --paginas 1 --pylib <pasta>/pylib
```

Instale opcionalmente o renderizador:

```powershell
python -m pip install --target <pasta>/pylib pypdfium2 pillow
```

## Saida

Entregue os HTMLs editaveis e PDFs conferidos. Na resposta, informe:

- Cargo-alvo e pais.
- Arquivos gerados.
- Principais alteracoes.
- Dados que precisam ser confirmados pelo usuario.
