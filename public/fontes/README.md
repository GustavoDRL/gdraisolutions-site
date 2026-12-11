# Fontes auto-hospedadas

Arquivos `.woff2` das famílias **Inter** e **IBM Plex Mono**, servidos pelo
mesmo domínio da página.

Antes vinham de `fonts.googleapis.com` / `fonts.gstatic.com`, o que entregava o
endereço IP de todo visitante a um terceiro no exterior antes de qualquer aviso
de privacidade ou consentimento — transferência internacional de dado pessoal
não coberta por nenhum documento do projeto. Ver
`base_legal/07-transferencia-internacional.md` e
`base_legal/17-exposicao-atual-e-plano-de-correcao.md`.

## Licença

Ambas as famílias são licenciadas sob a **SIL Open Font License 1.1**, que
permite redistribuição e hospedagem própria. O texto integral da licença está em
`OFL.txt`.

- **Inter** — Copyright (c) 2016 The Inter Project Authors
  (https://github.com/rsms/inter)
- **IBM Plex Mono** — Copyright (c) 2017 IBM Corp.
  (https://github.com/IBM/plex)

A OFL exige que o texto da licença acompanhe os arquivos redistribuídos e que
as fontes não sejam vendidas isoladamente. Nenhuma das duas famílias pode ser
renomeada mantendo o nome original se for modificada — não modificamos nenhuma.

## Como atualizar

Não edite nem acrescente arquivo aqui à mão. Rode:

```bash
python3 Front/landing-page/frontend/scripts/baixar-fontes.py
```

O script rebaixa as fontes, regrava `src/styles/fontes.css` com os caminhos
locais e mantém tudo reproduzível.
