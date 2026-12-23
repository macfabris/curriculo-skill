# Skill de curriculo

Skill para analisar curriculos, adaptar o conteudo a uma vaga e gerar Markdown, HTML editavel e PDF em portugues brasileiro, ingles, frances ou espanhol.

## Instalacao

Copie a pasta `curriculo` para `.claude/skills/curriculo` dentro do seu projeto ou pasta de skills do Claude.

```text
.claude/
  skills/
    curriculo/
      SKILL.md
      assets/
      scripts/
```

## Uso

```
/curriculo /caminho/curriculo.pdf
/curriculo /caminho/curriculo.docx --idiomas pt-BR,en --paginas 1
/curriculo /caminho/curriculo.pdf --pais CA
```

Se `--idiomas` nao for informado, a skill pergunta o idioma antes de gerar os arquivos. E possivel selecionar mais de um idioma; cada idioma recebe um conjunto separado de Markdown, HTML e PDF. Opcoes: `pt-BR`, `en`, `fr` e `es`. Quando fizer diferenca para a vaga, a skill confirma a variante regional.

## PDF

Para gerar e verificar PDFs, instale as bibliotecas opcionais de renderizacao:

```powershell
python -m pip install --quiet --disable-pip-version-check --target <pasta>/pylib pypdfium2 pillow
```

Gere os PDFs a partir dos HTMLs:

```powershell
python -I .claude/skills/curriculo/scripts/gerar_pdf.py resume.html curriculo-pt.html cv-fr.html --paginas 1 --pylib <pasta>/pylib
```

O navegador pode ser informado explicitamente:

```powershell
python -I .claude/skills/curriculo/scripts/gerar_pdf.py resume.html --navegador "C:\Program Files\Google\Chrome\Application\chrome.exe"
```

Com `--paginas`, a verificacao falha se o PDF exceder o limite ou se a biblioteca de renderizacao estiver ausente. Revise visualmente cada pagina renderizada antes da entrega.

## Privacidade

Nunca coloque curriculos, telefones, enderecos, fotos, documentos pessoais ou dados profissionais identificaveis neste repositorio. Trabalhe com arquivos pessoais fora da pasta versionada.

Publicar a skill e opcional e distinto de publicar um curriculo. Para publicar alteracoes da skill, confirme o repositorio e a branch, revise o diff e os arquivos que serao enviados e obtenha confirmacao explicita antes de fazer commit/push. Nunca envie um curriculo gerado ao GitHub por padrao.

## Apresentacao no LinkedIn

Veja [LINKEDIN.md](LINKEDIN.md) para um texto de apresentacao da skill.
