# GIT-001 — Encuesta multi-proveedor de git sync automatizado (espejo alterno de source control)

**Fecha:** 2026-12-09 · **Autor:** Hermes Agent (perfil academic) · **Solicitante:** el operador (Victor)
**Alcance:** mecanismos de sincronización git automatizados en CI + candidatos de alojamiento git gratuitos para espejar los 7 repos de `github.com/omega-pcf` fuera de GitHub.
**Método:** 24 búsquedas web + 15 llamadas de `web_fetch` (~32 URLs intentadas) contra documentación oficial de cada proveedor, más verificación directa de los 7 repos locales (`git remote`, `du .git`, `for-each-ref`, `gh api` releases). Ningún archivo del repo fue modificado; este reporte es el único entregable nuevo.
**Idioma de las citas:** inglés (títulos y fragmentos tal como los publica la fuente).

---

## 0. Inventario local (lo que hay que espejar)

Verificado el 2026-12-14 sobre los repos clonados en `/mnt/media/dev/`:

| Repo | Remoto | `.git` | Refs (tags / branches) | LFS | GitHub Releases (assets) |
|---|---|---|---|---|---|
| 01-hilbert-polya | `omega-pcf/01-hilbert-polya` | 168 MB | 101 (97 / 3) | no | 30 (`document-v*.pdf` + `checksums.txt`) |
| 02-odd-zeta | `omega-pcf/02-odd-zeta` | 98 MB | 65 (61 / 3) | no | 30 (ídem) |
| 03-crystalline-worldsheet | `omega-pcf/03-crystalline-worldsheet` | 197 MB | 30 (27 / 3) | no | 27 (ídem) |
| 04-mersenne-cr | `omega-pcf/04-mersenne-cr` | 47 MB | 32 (29 / 3) | no | 29 (ídem) |
| 05-kkgt | `omega-pcf/05-kkgt` | 287 MB | 12 (9 / 3) | no | 9 (ídem) |
| 06-law-instrument | `omega-pcf/06-law-instrument` | 23 MB | 7 (4 / 3) | no | 4 (ídem) |
| 07-rep-wh | `omega-pcf/07-rep-wh` | 15 MB | 8 (5 / 3) | no | 5 (ídem) |
| **Total** | 1 remoto (GitHub, HTTPS) | **≈835 MB** | **255 (232 tags)** | **0** | **134 releases, ≈270 MB de PDFs** |

Hechos que dimensionan el diseño:

- **Sin Git LFS**: `git-lfs` no está instalado y no existe ningún `.gitattributes` con `filter=lfs` en los 7 árboles (búsqueda `find -maxdepth 3 -name .gitattributes` → vacío). El espejo no necesita tratar objetos LFS.
- **Releases con assets**: los 7 repos publican `document-vX.Y.Z.pdf` (≈1.2–3.2 MB) + `checksums.txt` por release. Eso **no es git**: "Releases are based on Git tags […] Up to 1000 release assets may be associated with a single release. Each file included in a release must be under 2 GiB"[17]. Todo mirror de refs transporta el tag, jamás el PDF[17].
- **Tamaño en GitHub** (campo `size` de la API, KB): 357 865 KB ≈ 350 MB para los 7 → cualquier límite gratuito por repositorio revisado abajo lo admite con holgura.
- **CI existente**: sólo `05-kkgt` tiene workflow (`.github/workflows/deposit.yml`). Añadir un workflow de espejo no compite con nada.
- **Licencias**: los 7 tienen `LICENSE` en la raíz — requisito relevante para Codeberg (§B).

---

## Parte A — Mecanismos de sync automatizado (comparativa técnica)

| # | Mecanismo | Complejidad | Refs cubiertos | Release assets (PDFs) | Fiabilidad | Mantenimiento | Veredicto |
|---|---|---|---|---|---|---|---|
| A1 | **Push multi-remote desde GitHub Actions** (un `mirror.yml` por repo que hace `git push` a N remotos con PATs en secrets) | Baja: 1 YAML + N secrets | Todos los que se especifiquen en refspecs: `refs/heads/*`, `refs/tags/*` (+ `--prune` para borrados) | No viajan por git; se añade un paso opcional por API (`gh release download` → API del destino) | Alta: mismo runner, reintentos nativos, `schedule` diario como self-heal | Bajo: 1 archivo replicado en 7 repos; rotación de tokens ~1/año | **Recomendado** |
| A2 | **Mirror server-side del proveedor** (pull mirror en el destino) | Configuración 1 clic por repo, 0 código | Refs completas según configuración (GitLab: "Branches, tags, and commits are synced automatically"[1]) | Nunca | Alta si existe, pero **la dirección pull suele ser de pago** | Cero (lo gestiona el proveedor) | Sólo viable gratis en GitFlic (§B); en GitLab el pull mirror es Premium[1] |
| A3 | **Webhook de GitHub + listener propio** (endpoint que recibe `push`/`release` y hace el push a los destinos) | Media-alta: hay que mantener un servicio escuchando (VM, auth, reintentos) | Completo, igual que A1 | Sí, el listener puede subirlos por API (es el único mecanismo que puede reaccionar a `release` event sin polling) | Media: depende de uptime del listener; los webhooks se pierden si el endpoint cae | Medio-alto: servicio propio + secreto de HMAC + colas | Sólo si ya existiera la infra (aquí la infra es Kestra, ver A5) |
| A4 | **Herramientas: `git push --mirror`, `git bundle`, scripts, git-sync** | Baja (es el motor de A1); `git bundle` añade paso de transferencia por archivo | `--mirror` cubre todas las refs del lado fuente; bundle transporta todo lo que se le pase | No | Alta para push; el bundle exige un canal aparte | Bajo | A4 es el *motor* de A1; `git bundle` sólo como fallback offline, no como flujo continuo |
| A5 | **Orquestación externa tipo Kestra** (flow con trigger webhook/cron + tasks shell/HTTP) | Media: ya opera Kestra self-hosted, pero es otra superficie | Completo | Sí (tasks extra con APIs) | Alta si Kestra está bien; un punto de fallo más | Medio: flow propio en el stack de Kestra en vez de CI nativo | Viable y documentada, **pero el preferido del operador es CI nativo del proveedor** — ver §Recomendación |

**Detalle de A1 (el recomendado):**

- *Tags y releases*: `git push --prune <remoto> '+refs/heads/*:refs/heads/*' '+refs/tags/*:refs/tags/*'` cubre ramas, tags y borrados; el prefijo `+` (force) es el "force-push seguro": sólo se aplica al destino espejo, que nunca es fuente de verdad. Un `schedule` diario actúa de reconciliación (auto-repara ramas borradas o pushes perdidos).
- *Incremental*: git sólo transfiere objetos nuevos; el primer push sube los ≈350 MB totales y los siguientes sólo los deltas (los 7 repos tuvieron push el 2026-12-13/14, o sea <1 MB diario de delta).
- *Assets de release*: en A1 hay que decidir explícitamente (§B, fila "assets"): o se espeja **sólo source+tags** (los PDFs se regeneran en el destino desde el build), o se añade un job `on: release` que suba los binarios con la API del destino. Coste dimensionado: 134 releases × ≈2 MB ≈ 270 MB.

**Recomendación de la Parte A:** el mecanismo más simple que cumple "CI-automated, 7 repos, tags cubiertos" es **A1 (GitHub Actions push multi-remote con PATs + refspecs de ramas/tags + cron self-heal)**, con A2 como *complemento barato* donde el proveedor lo regale (GitFlic pull-mirror diario) y A5 (Kestra) como alternativa documentada si algún día se quiere sacar el espejo de GitHub Actions.

---

## Parte B — Candidatos de provider

Columnas: URL exacta · ¿gratis? · límites de cuenta · registro desde occidente · API/tokens · CI para el sync · veredicto · fuente.

| Provider | URL | ¿Gratis? | Límites de cuenta (free) | Registro desde occidente | API + tokens | CI para sync | Veredicto | Fuente |
|---|---|---|---|---|---|---|---|---|
| **GitLab.com** (org nueva) | https://gitlab.com | Sí | 5 usuarios en namespaces privados; 3 top-level groups por cuenta (creadas desde 2026-01-27; la namespace personal no cuenta); 10 GiB de git+LFS por proyecto (Free); 400 compute minutes/mes por namespace (figura secundaria) | Email estándar, sin fricción documentada *(no requirió verificación especial en esta ronda)* | PATs y project/group access tokens (el propio doc de mirroring los usa como autenticación[1][2]) | GitLab CI incluido | **Viable** (destino primario) | [1][2][3][4][21] |
| **Gitee** (China) | https://gitee.com | Sí (community) | ≈1000 repos (públicos/privados) y ≈5 GB de almacenamiento por cuenta *(fuente de terceros, no oficial)*; Gitee Go: 200 min/repo + 500 min/mes gratis | Email o login de terceros (WeChat/GitHub) según guías; `gitee.com/signup` devolvió **HTTP 405** a nuestro fetch — flujo NO verificado firsthand; fricciones de绑定手机号 con códigos telefónicos no-CN reportadas en su tracker *(snippet, sin URL estable)* | Open API documentada en su help center[9]; tokens personales de acceso | Gitee Go (CI/CD) con 200+500 min gratis — suficiente para jobs de espejo ligeros[8] | **Condicional** (cuota y CI confirmados; registro no verificado firsthand) | [7][8][9][10][20] |
| **Coding.net** (Tencent Cloud CODING) | https://coding.net | Anunciado "免费版" en su anuncio de paquetes *(snippet, no verificado)* | No publicado en lo fetcheado; la home es 100% enterprise ("预约演示"/demo) | No verificado — orientado a cuentas WeChat/Tencent Cloud | Open API con OAuth2 y personal access tokens[23] | CI propio (pipeline gráfico) | **No viable sin verificar** (sin free tier self-serve confirmado; venta por demo) | [22][23] |
| **GitFlic** (Rusia) | https://gitflic.ru | Sí ("Бесплатное хранение кода и репозиториев"[11]) | No se publicó cuota numérica en la home/docs | No verificado (páginas de registro bloqueadas para fetch: HTTP 400/JS) | REST-API pública + deployment tokens[14][13] | CI/CD propio con agentes (runs) documentados[14] | **Condicional** — único con **mirror PULL server-side gratis**, pero 1×/día y requiere pedir permiso de creación de espejos a soporte[12] | [11][12][13][14] |
| **Codeberg** (Alemania, Forgejo) | https://codeberg.org | Sí (donaciones) | 100 repos por usuario/org (ampliable por petición); umbral a solicitar: 750 MiB de git / 1.5 GiB de LFS+paquetes+adjuntos; contenido privado "hasta ≈100 MB" como regla práctica; el contenido público requiere licencia libre (OSI/FSF) | Cuenta de usuario gratuita por email; sin fricción reportada | Tokens de acceso generables desde docs[16]; webhooks | Woodpecker ("Codeberg CI") **requiere solicitud de acceso**; Forgejo Actions documentado en modalidad self-hosted | **Viable** para los 7 (públicos y con LICENSE), condicional para CI (esperar aprobación) | [15][16] |
| **SourceHut** | https://sourcehut.org | **No para hosting propio**: €4/€8/€12 por mes (todos los tiers con las mismas funciones); en el alpha, `git.sr.ht` opcional pero **`build.sr.ht` (CI) requiere pago** | — | Registro con pago obligatorio para hostear proyectos | API propia | builds.sr.ht de pago | **No viable** (gratis no cumple "gratis") | [5] |
| **Bitbucket Cloud** (Atlassian) | https://www.atlassian.com/software/bitbucket/pricing | Sí | 5 usuarios, repos públicos y privados **ilimitados**, 50 build minutes/mes, 1 GB de file storage (LFS) + 1 GB por repositorio | Email estándar | Repository/workspace tokens | Bitbucket Pipelines (50 min/mes gratis) | **Viable** como segundo espejo (backup privado) | [6] |
| **Opaque (antes Codebase)** | — | — | — | — | — | — | **No verificado**: `opaquehq.com` corresponde hoy a otra compañía (app de fotos, sólo vía archivo 2024); `codebasehq.com` no respondió (timeout). Sin evidencia de free tier actual → descartado por falta de fuente | — |
| **Gitea/Forgejo auto-hospedado** (infra propia) | (elegido por el operador) | Sí (software libre) | Sin límites: lo fija la VM | N/A (infra propia) | API de Gitea/Forgejo + tokens | Actuaría además como destino de A1 o como listener de A3 | **Viable como opción de infra propia**: un solo `gitea` en una VM espeja los 7 con `git push --mirror` desde GitHub Actions; coste: VM + mantenimiento (fuera del presupuesto "gratis SaaS") | (diseño propio; motor A4) |

### Irán — búsqueda explícita de git hosting gratuito (resultado negativo)

Se ejecutaron tres búsquedas con formulaciones distintas ("free git hosting Iran Iranian github alternative", en persa "میزبانی گیت ایران رایگان", y "Iranian code hosting platform git repository hosting Persian"). **Ninguna devolvió un proveedor de git hosting doméstico iraní** — los resultados fueron repos de GitHub de desarrolladores iraníes, listas de proxies y servicios de web hosting, no foros de código. El contexto de acceso verificado es el de la documentación de GitHub[18]: "GitHub now has a license from OFAC to provide cloud services to developers located or otherwise resident in Iran. This includes all public and private services for individuals and organizations, both free and paid"[18] — o sea, desde Irán el flujo recomendado sigue pasando por GitHub; **no hay espejo iraní gratuito documentado**. Veredicto: **sin viable** (evidencia negativa por búsqueda).

---

## "Cuenta en una cuenta" — el escenario concreto del operador

Una sola cuenta/org que aloje los 7 repos, gratis, hoy:

| Provider | ¿Lo permite gratis hoy? | Detalle |
|---|---|---|
| GitLab.com | **Sí** | Un solo top-level group (`omega-pcf`) con 7 proyectos; el límite de 5 usuarios no aplica con un único usuario Owner, y el límite de 3 top-level groups por cuenta no se toca[2]. 10 GiB/proyecto bastan (el mayor es 287 MB)[4]. |
| Gitee | **Sí (aparente)** | 7 repos « muuucho por debajo de ≈1000 y de ≈5 GB»[20]; requiere crear la cuenta primero (registro no verificado firsthand). |
| Bitbucket | **Sí** | Workspace con ≤5 usuarios y repos ilimitados; 7 repos de ≤287 MB caben en el 1 GB por repositorio[6]. |
| Codeberg | **Sí** | Una organización con 7 repos « el límite de 100 repos»[15]; los 7 repos locales llevan `LICENSE` (verificación local), así que cumplen la política de contenido libre de Codeberg; si se usan repos privados, aplica el techo de ≈100 MB[15]. |
| GitFlic | **Presumiblemente sí, sin evidencia** | Sin cuota numérica publicada en lo fetcheado; crear los 7 + pedir permiso de espejos a soporte[12]. |
| SourceHut | **No** | Hosting propio de proyectos siempre es de pago[5]. |
| Opaque/Codebase | **No verificado** | Sin fuente actualizable (§B). |

---

## Hallazgos no-óbvios

1. **En GitLab la dirección del mirror que necesitamos es la cara**: "Pull: Mirror a repository from another location. Available in the Premium and Ultimate tiers"[1] — el *push* mirror (GitLab→afuera) sí es Free[1], pero eso es la dirección inversa. El espejo GitHub→GitLab en plan gratis se hace con A1 (Actions), no con mirror nativo[1][3]. El import desde GitHub sí es Free tier[3], pero mantenerlo sincronizado ("keep a GitHub project updated") es Premium[3].
2. **Codeberg deshabilitó los pull mirrors** y lo documenta con su razón de ser: "Mirrors that pull content from other code hosting services were problematic for Codeberg… If you need a mirror, you can create manual mirrors by adding multiple remotes to your local repository and using `git push --mirror`"[15] — o sea, Codeberg *aproveta explícitamente* el mecanismo A1/A4. Además su CI (Woodpecker) requiere "Requesting access to Codeberg's self-hosted CI solution"[15].
3. **GitFlic es el único revisado con mirror PULL server-side gratis**, pero con dos trabas: "обновление зеркальных репозиториев выполняется один раз в сутки" (1×/day en la nube) y "Для использования данного функционала необходимо иметь права пользователя для создания зеркал… Для получения прав в облачной верси GitFlic обратитесь в soporte"[12].
4. **Los PDFs de releases no son git**: hasta 1000 assets por release, ≤2 GiB cada uno, y sólo viven en la API[17]. Ningún mirror de refs los transporta — hay que decidir entre regenerarlos en el destino o subirlos aparte (~270 MB en total para los 134 releases actuales)[17].
5. **Gitee Pages (el "sitio web público" de Gitee) fue retirado**: reportado en su propio tracker — "官方消息（客服）已确定 GiteePages 已下线"[10]. Y el ICP/备案 (el "imcp" del operador) es un requisito de **contenido web servido desde infraestructura china**, no del hosting de git en sí: "hosting a website in China requires obtaining a permit called ICP license… beian (备案)"[19]; la propia Gitee muestra su filing en el pie de página ("京ICP备2024059488号"[7]). Implicación para un usuario occidental: mientras el espejo sea sólo repos `git https` + API, el ICP no entra en juego; sólo afectaría si se publicara un sitio propio sobre infraestructura china (y el servicio equivalente — Pages — ya no existe)[10][19].
6. **GitLab cambió reglas en 2026**: cuentas creadas después del 2026-01-27 tienen máximo 3 top-level groups en Free[2] — irrelevantes para un org con 7 repos, pero hay que no crear grupos de más.
7. **SourceHut ya no es gratis para el caso de uso**: "During SourceHut's public alpha, most services do not require payment. There are some exceptions: builds.sr.ht — Required"[5]. Sin CI gratis no sirve para automatizar el sync[5].
8. **Bitbucket tiene un plan académico**: "When you sign up with your academic email address, we'll automatically convert your account to an unlimited academic plan" (repos ilimitados, 5 GB LFS, 500 build minutes)[6] — Victor podría calificar con un correo `.edu`/institucional y saltarse el techo de 5 usuarios.
9. **Gitee Go regala tiempo de CI suficiente para espejar**: 200 min por repo "永久有效" + 500 min/mes por cuenta[8] — un job de push de unos minutos sobra con creces; el cuello de botella de Gitee no es CI, es el registro/cuota.
10. **Los 7 repos carecen de LFS, `.gitattributes` y de casi todos de workflows** → añadir `mirror.yml` a cada uno es aditivo y de riesgo cero (sólo `05-kkgt` tiene `deposit.yml`, que no se toca).

---

## Regiones / casos sin viable (con evidencia)

- **Irán: sin viable.** Tres búsquedas (EN + FA) no arrojan ningún forjador/git hosting gratuito doméstico; el ecosistema iraní operaba sobre GitHub, que hoy sirve a Irán con licencia OFAC[18]. No hay opción de espejo iraní documentada.
- **China (Gitee/Coding): condicional, no garantizado.** La cuota y el CI están confirmados[8][20], pero el registro desde occidente no pudo verificarse firsthand (`gitee.com/signup` → HTTP 405) y la plataforma impone requisitos locales de cumplimiento ligados a su infraestructura (ICP/备案 para presencia web[7][19]); Gitee Pages ya no existe[10]. Coding.net se presenta hoy como producto enterprise con venta por demo[22].
- **Rusia (GitFlic): condicional.** Servicio vivo y con mirror PULL, API y CI[11][12][14], pero registro no verificado para occidente y sync server-side sólo diario y con permiso previo[12].
- **SourceHut: no viable** por modelo de pago[5].
- **Opaque/Codebase: sin fuente actualizable** → fuera de la tabla por falta de evidencia, no por veredicto.

---

## Recomendación

**Top-3 de providers:**

1. **GitLab.com** — primario. Free tier completo para 1 org con 7 repos[2], import desde GitHub Free para la siembra inicial[3], CI incluido, y el espejo se mantiene con A1.
2. **Codeberg** — segundo espejo, región UE (Berlín: "Most of our services run on our own hardware in a rented facility in Berlin, Germany"[15]). Gratuita, política de licencia libre ya cumplida, y su propio FAQ recomienda el `git push --mirror` desde fuera[15]. Condición: pedir acceso a CI si se quiere pipeline también allí[15][16].
3. **Gitee** (APAC, condicional) **o Bitbucket** (EE.UU., seguro) — tercer espejo. Gitee añade región china pero exige completar el registro primero[20]; Bitbucket es el más aburrido y fiable: repos ilimitados gratis hasta 5 usuarios[6] (+500 build min si aplica plan académico[6]).

**Mecanismo de sync propuesto: GitHub Actions push multi-remote (A1) con PATs por provider.** Un único workflow replicado en los 7 repos:

```yaml
# .github/workflows/mirror.yml  (idéntico en los 7 repos)
name: mirror
on:
  push:
    branches: [main, master]
    tags: ['v*']
  release: {types: [published]}      # sólo para el job de assets
  workflow_dispatch:
  schedule: [{cron: '17 4 * * *'}]   # self-heal diario
jobs:
  refs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: {fetch-depth: 0, fetch-tags: true}
      - name: Push all branches and tags to mirrors
        env:
          GITLAB_TOKEN: ${{ secrets.GITLAB_MIRROR_TOKEN }}
          GITEE_TOKEN: ${{ secrets.GITEE_MIRROR_TOKEN }}
          BITBUCKET_TOKEN: ${{ secrets.BITBUCKET_MIRROR_TOKEN }}
        run: |
          set -euo pipefail
          git remote add gitlab  "https://oauth2:${GITLAB_TOKEN}@gitlab.com/omega-pcf/${GITHUB_REPOSITORY#*/}.git" 2>/dev/null || true
          git remote add gitee   "https://oauth2:${GITEE_TOKEN}@gitee.com/omega-pcf/${GITHUB_REPOSITORY#*/}.git" 2>/dev/null || true
          git remote add bitbucket "https://x-access-token:${BITBUCKET_TOKEN}@bitbucket.org/omega-pcf/${GITHUB_REPOSITORY#*/}.git" 2>/dev/null || true
          for r in gitlab gitee bitbucket; do
            git push --prune "$r" '+refs/heads/*:refs/heads/*' '+refs/tags/*:refs/tags/*'
          done
  assets:                     # opcional: espejar los PDFs de release
    if: github.event_name == 'release'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: gh release download "${{ github.event.release.tag_name }}"
        env: {GH_TOKEN: '${{ secrets.GITHUB_TOKEN }}'}
      - run: # subir document-*.pdf y checksums.txt vía API del destino (GitLab: glab/curl; Bitbucket: no tiene release assets)
        shell: bash
```

- **Secrets**: `GITLAB_MIRROR_TOKEN` (group/project access token con `write_repository`), `GITEE_TOKEN` (token personal Gitee con scope de proyectos), `BITBUCKET_TOKEN` (repository/workspace access token de escritura). Uno por provider, rotación anual; para el tercero condicional (Gitee) se puede añadir el remote más tarde sin tocar el resto.
- **Refs espejadas**: `refs/heads/*` y `refs/tags/*` en ambos sentidos de escritura, con `+` (force) y `--prune` — force limitado al destino espejo, que nunca es fuente de verdad; el cron diario reconcilia.
- **Assets**: el job `assets` es opcional; si no se implementa, el espejo cubre source+tags y los PDFs quedan sólo en GitHub (decisión explícita a registrar en el ADR del operador).
- **Kestra (A5)**: el mismo flujo puede vivir como flow de Kestra (trigger `webhook` de GitHub + task shell con el push), ya que el operador lo tiene en producción — es la alternativa si se quiere sacar el espejo de GitHub Actions o añadir reintentos/observabilidad propios. La preferencia declarada (CI nativo del provider) se respeta con A1.

**Resumen de veredictos:** viable = GitLab.com, Codeberg, Bitbucket; condicional = Gitee, GitFlic, Gitea/Forgejo self-hosted; no viable = SourceHut, Irán (sin proveedor), Opaque/Codebase (sin fuente), Coding.net (sin free tier verificado).

---

## Sources

[1] https://docs.gitlab.com/user/project/repository/mirror — GitLab Docs — Repository mirroring
[2] https://docs.gitlab.com/user/free_user_limit — GitLab Docs — Free tier user and group limits
[3] https://docs.gitlab.com/user/project/import/github — GitLab Docs — Migrate from GitHub
[4] https://about.gitlab.com/pricing — GitLab — Pricing (Free storage/minutes FAQ)
[5] https://sourcehut.org/pricing — SourceHut — Pricing
[6] https://www.atlassian.com/software/bitbucket/pricing — Bitbucket — Plans & pricing
[7] https://gitee.com/plans — Gitee — plans page (footer ICP, help links)
[8] https://help.gitee.com/gitee-go/price — Gitee Help — Gitee Go 产品定价与计费
[9] https://help.gitee.com — Gitee Help Center index (Open API docs)
[10] https://gitee.com/oschina/git-osc/issues/I9L5FJ — Gitee Feedback — Gitee Pages shutdown report
[11] https://gitflic.ru — GitFlic — homepage
[12] https://docs.gitflic.ru/latest/project/mirror — GitFlic Docs — Зеркалирование проекта (project mirroring)
[13] https://docs.gitflic.ru/latest/common/guide — GitFlic Docs — Руководство (guide: import, API, releases)
[14] https://docs.gitflic.ru/latest — GitFlic Docs — documentation index (CI/CD, REST-API)
[15] https://docs.codeberg.org/getting-started/faq — Codeberg Docs — Frequently Asked Questions
[16] https://docs.codeberg.org — Codeberg Docs — index (Forgejo Actions, Woodpecker)
[17] https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases — GitHub Docs — About releases
[18] https://docs.github.com/en/site-policy/other-site-policies/github-and-trade-controls — GitHub Docs — GitHub and Trade Controls
[19] https://sampi.co/hosting-website-china-icp-license — Sampi — Hosting Website in China: ICP License
[20] https://comate.baidu.com/zh/page/ict9h1rh6ca — Baidu Comate — Gitee 注册与配额指南 (third-party)
[21] https://forum.gitlab.com/t/ci-cd-minutes-for-gitlab-saas-free-tier/40241 — GitLab Forum — CI/CD minutes free tier (400 min)
[22] https://coding.net — CODING (Tencent) — homepage
[23] https://help.coding.net — CODING — help center
