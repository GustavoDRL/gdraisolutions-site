# gdraisolutions-site

Site institucional da **GDR AI Solutions** ([www.gdraisolutions.com.br](https://www.gdraisolutions.com.br/)), construído em **Vue 3 + Vite + TypeScript** com o design system **Geodo Completo** e pipeline automatizado de marca (`branding/`).

## Estrutura Principal

- `index.html` e `src/` — Landing page institucional em 6 seções (Hero ASCII cinético, Serviços, Showcase Interativo + Lab Basalt ID, Diferenciais, Arquitetura & Sobre, Contato local).
- `privacidade.html` — Política de Privacidade LGPD da **GDR AI SOLUTIONS LTDA** (`CNPJ 60.755.777/0001-98`), estilizada com o mesmo design system e preservando a URL `/privacidade.html`.
- `branding/` — Tokens canônicos, brand book, 34 ícones vetoriais e scripts Python (`montar-lockup.py`, `gerar-marca.py`, `verificar-marca.py`, `verificar-tokens.py`) que geram e validam os assets em `public/marca/`.
- `public/` — `CNAME`, fontes auto-hospedadas (`Inter` e `IBM Plex Mono`), assets de marca gerados, `robots.txt`, `sitemap.xml` e `llms.txt`.
- `.github/workflows/deploy-pages.yml` — Workflow de build e publicação estática para o GitHub Pages.

## Desenvolvimento e Verificação

```bash
npm install
npm run dev              # Servidor local em http://localhost:5173
npm run typecheck        # vue-tsc --noEmit
npm run lint             # eslint . --max-warnings 0
npm run test:coverage    # Testes unitários Vitest
npm run build            # Gera dist/ multi-page (index.html + privacidade.html + CNAME)
npm run test:e2e         # Suíte Playwright + @axe-core/playwright em 6 viewports
```

### Pipeline de Marca (`branding/`)

```bash
cd branding
python3 verificar-tokens.py
python3 verificar-marca.py
```

### Publicação no GitHub Pages

Em **Settings → Pages → Build and deployment**, selecione **Source: GitHub Actions**. Todo push na branch `main` executa `typecheck`, `lint`, `test`, `build` e publica `dist/`.
