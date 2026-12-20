# Skill de curriculo

Skill para analisar curriculos, adaptar a vaga e gerar documentos HTML/PDF em portugues, ingles e frances e outras linguás.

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
/curriculo /caminho/curriculo.docx --idiomas en,pt,fr --paginas 1
/curriculo /caminho/curriculo.pdf --pais CA
```

## PDF

Instale as bibliotecas opcionais de renderizacao:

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

## Privacidade

Nunca coloque curriculos, telefones, enderecos, fotos, documentos pessoais ou dados profissionais identificaveis neste repositorio. Trabalhe com arquivos pessoais fora da pasta versionada.
