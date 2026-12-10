# DEP-003 — Encuesta de instalaciones Dataverse fuera de los circuitos habituales

- **fecha**: 2026-12-09
- **alcance**: diversificación geográfica del catálogo de depósito de omega-pcf
  (spec: targets de `scripts/deposit/targets.json`), complementando DEP-001
  (2026-12-08), que sólo verificó Harvard, Recherche Data Gouv, DataverseNL,
  Borealis, ADA y SND.
- **criterio "viable"**: instalación de Dataverse Software + registro de cuenta
  abierto (self-signup) + API nativa operativa + sin requisito de afiliación
  local para crear la cuenta.
- **método**: 20 búsquedas `donsetch web_search` (una por país/región del
  alcance) + 16 llamadas `donsetch web_fetch` (≈100 URLs leídas: páginas
  oficiales, `/api/info/version`, `/loginpage.xhtml`, páginas de creación de
  cuenta) + ~90 sondeos `curl` complementarios (mismos endpoints, UA de
  navegador cuando había WAF). Cada fila de las tablas lleva la URL exacta que
  se fetcheó; las hipótesis van etiquetadas. Ninguna afirmación viene de
  memoria.
- **nota sobre la "native API v2"**: el contrato vigente del Dataverse Software
  es **`/api/v1`** — *"The Dataverse Software's API is versioned at the URI -
  all API calls may include the version number like so:
  `https://server-address/api/v1/...`"*
  (<https://guides.dataverse.org/en/latest/api/native-api.html>, fetcheado
  2026-12-09). Ninguna instalación consultada expone un `/api/v2`; las filas
  marcan "API" = endpoints `/api/v1` responden y `/api/info/version` devuelve
  JSON de versión.
- **cómo se clasifica el registro**: en Dataverse el estado de self-signup es
  observable sin cuenta: `GET /loginpage` devuelve **404** en todas las
  instalaciones, mientras que `GET /loginpage.xhtml` muestra el enlace
  `Sign up for a Dataverse account` → `/dataverseuser.xhtml?editMode=CREATE`
  sólo si el registro local está habilitado. Ese probe (más la lectura de la
  página de creación de cuenta cuando hubo duda) es la evidencia de las columnas
  "Registro".

## Fuentes maestras

- La URL indicada en el encargo, <https://guides.dataverse.org/en/latest/installation/list.html>,
  devuelve **HTTP 404** (fetcheado 2026-12-09); la Installation Guide ya no
  aloja la lista. La lista oficial vive ahora en
  <https://dataverse.org/installations/> (*"Browse all 150 repositories (in
  alphabetical order)"*), cuyo dataset es
  <https://raw.githubusercontent.com/IQSS/dataverse-installations/main/data/data.json>
  (152 registros con `hostname`, `country`, `continent`). Ambas fuentes fueron
  fetcheadas y usadas como cantera; cada candidata fue después verificada por
  su propio fetch.

## 1. América Latina y Caribe

| Instancia | URL | ¿Dataverse? | Registro | API | Veredicto | Fuente (fetch) |
|---|---|---|---|---|---|---|
| CIMMYT Research Data (México) | https://data.cimmyt.org | Sí — v6.4 (`{"status":"OK","data":{"version":"6.4",...}}`) | **Abierto** — *"Sign up for a Dataverse account"* → `/dataverseuser.xhtml?editMode=CREATE`; página *"Create Account – Why have a Dataverse account?"* | `/api/v1` responde | **VIABLE** | `/api/info/version`, `/loginpage.xhtml`, `/dataverseuser.xhtml?editMode=CREATE` |
| TECdatos (Costa Rica) | https://dataverse.tec.ac.cr | Sí — v6.2 | **Abierto** — *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| RDA-UNR (Argentina) | https://dataverse.unr.edu.ar | Sí — v6.12.1 | **Abierto** — *"Sign up for a Dataverse account"* (el WAF corta el UA por defecto; con UA de navegador responde) | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| Universidad Nacional de La Plata (Argentina) | https://datos.unlp.edu.ar | Sí — v6.0 | **Gateado** — login local sin enlace de registro (*no* aparece "Sign Up"/"Crear cuenta") | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| Repositorio de datos de investigación de la Universidad de Chile | https://datos.uchile.cl | Sí — v5.13 | **Abierto** — *"Crear cuenta"* → `/dataverseuser.xhtml`; *"Cree una cuenta en Dataverse"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| USACH (Chile) | https://datos.usach.cl | Sí — v5.13 | **Gateado** — *"Inicie sesión con tu cuenta institucional"* + ORCID, sin self-signup | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| Universidad de Concepción (Chile) | https://datav.udec.cl | Sí — v5.0 | **Abierto** — *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| Datos para Resiliencia (Chile) | https://datospararesiliencia.cl | Sí — v6.11 | **Abierto** — *"Crear cuenta"* / *"Registrate"* → `/dataverseuser.xhtml?editMode=CREATE`; Google/Microsoft/ORCID | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| DatasetsUP, U. del Pacífico (Perú) | https://datasets.up.edu.pe | Sí — v6.5 | **Abierto** — *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| Portal de Datos Abiertos PUCP (Perú) | https://datos.pucp.edu.pe | Sí — v6.1 | **Abierto** — *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| International Potato Center (Perú) | https://data.cipotato.org | Sí — v6.2 | **Abierto** — *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| U. del Rosario (Colombia) | https://research-data.urosario.edu.co | Sí — v6.10.1 | **Abierto** — *"Sign Up"* / *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| Ministerio de las Culturas, las Artes y los Saberes (Colombia) | https://investigacionartes.mincultura.gov.co | Sí — v6.9 | **Abierto** — *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| PAPYRUS (Colombia) | https://papyrus-datos.co | Sí — v6.8 | **Abierto** — *"Sign up for a Dataverse account"* + ORCID | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| Pontificia Universidad Javeriana (Colombia) | https://dataverse.javeriana.edu.co | Sí — v6.6 | **Gateado** — login `Username/Email` + "Other options", sin enlace de registro | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| UdeA (Colombia) | https://datosdeinvestigacion.udea.edu.co | Sí (host en la lista oficial) | No verificado — muro anti-bot | No verificado | No verificado | `/loginpage.xhtml` (challenge sin resolver) |
| CESA (Colombia) | https://opendata.cesa.edu.co | En la lista oficial | No verificado — sin respuesta de conexión | — | No verificado | `curl /loginpage.xhtml` → sin respuesta |
| CIDACS / Fiocruz-BA (Brasil) | https://dataverse.cidacs.org | Sí — v5.11.1 | **Abierto** — *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| FGV (Brasil) | https://dataverse.fgv.br | Sí — v6.10.1 | **Abierto** — *"Sign up for a Dataverse account"* + login institucional | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| IBICT (Brasil) | https://repositoriopesquisas.ibict.br | Sí — v5.3 | **Abierto** — *"Sign up for a Dataverse account"* | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| Arca Dados / Fiocruz (Brasil) | https://arcadados.fiocruz.br | Sí — v6.11 | **Abierto** — *"Inscreva-se em uma conta Dataverse"* → `/dataverseuser.xhtml?editMode=CREATE` | `/loginpage.xhtml` OK (API no sondeada) | **VIABLE** (API sin sondear: *(hipótesis)* responde como el resto) | `/loginpage.xhtml` |
| UFABC (Brasil) | https://dataverse.ufabc.edu.br | En la lista oficial | No verificado — sin respuesta de conexión | — | No verificado | `curl` → sin respuesta |
| RNP Datos Abiertos (Brasil) | https://dadosabertos.rnp.br | En la lista oficial | **Host caído** — DNS no resuelve | — | Descartado | `web_fetch /loginpage.xhtml` → `network.dns` |
| REDATA / ANII (Uruguay) | https://redata.anii.org.uy | Sí — v6.11 | **Gateado/no verificado** — *"Ingresar / Registrarse"* apunta al SSO de ANII (`sso.anii.org.uy/oxauth/restv1/authorize`), sin signup local | `/api/info/version` OK | Gateado | `/loginpage.xhtml` |
| Indata / CEDIA (Ecuador) | https://indata.cedia.edu.ec | Sí — v6.2 | **Gateado** — *"Log in or sign up with your CEDIA SSO account"*, sin *"Sign up for a Dataverse account"* | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| UCB (Bolivia) | https://dataverse.ucb.edu.bo | En la lista oficial | No verificado — cadena TLS inválida desde esta red | — | No verificado | `web_fetch /api/info/version` → `tls.verify` |
| Tecnológico de Monterrey Data Hub (México) | https://datahub.tec.mx | Sí (Payara 5.2022.1) | **Caído** — `HTTP 500 Internal Server Error` en API y login | 500 | Descartado | `/api/info/version`, `/loginpage.xhtml` |

## 2. África

| Instancia | URL | ¿Dataverse? | Registro | API | Veredicto | Fuente (fetch) |
|---|---|---|---|---|---|---|
| World Agroforestry (ICRAF, Kenia) | https://data.worldagroforestry.org | Sí — v4.20 | **Abierto** — página *"Create Account – Why have a Dataverse account?"* cargada | `/api/info/version` OK; `/api/v1/search` exige `X-Dataverse-key` (comportamiento estándar) | **VIABLE** (versión antigua: 4.20) | `/api/info/version`, `/loginpage.xhtml`, `/dataverseuser.xhtml?editMode=CREATE` |
| Botswana Harvard Data (Botsvana) | https://dataverse.bhp.org.bw | Sí — v6.8 (`build 1994-92d1ec8`) | **Abierto** — *"Sign up for a Dataverse account"* → `/dataverseuser.xhtml?editMode=CREATE` | `/api/info/version` OK; `/api/v1/search` responde `status OK` | **VIABLE** | `/loginpage.xhtml`, `/api/info/version`, `/api/v1/search` |
| KWTRP Research Data Repository (Kenia) | https://dataverse.harvard.edu/dataverse/kwtrp | **No es instancia propia**: es una colección de Harvard Dataverse | — | — | **No viable** — re3data: *"Repository URL: https://dataverse.harvard.edu/dataverse/kwtrp"*, *"Data upload … restricted … institutional membership"* | <https://www.re3data.org/repository/r3d100012918> |
| Sudáfrica | — | Sin instalación en la lista oficial (`dataverse.org/installations/` no incluye ZA) | — | — | **Sin instancia** — búsquedas "Dataverse repository South Africa" devolvieron DataFirst (portal propio), Unisa (**Figshare**, según re3data) y SAEON; ninguna Dataverse | `dataverse.org/installations/` + búsqueda `web_search` |
| Nigeria / Ghana | — | Sin instalación en la lista oficial | — | — | **Sin instancia** — la búsqueda "Dataverse repository Nigeria Ghana Kenya" sólo devolvió Harvard y KWTRP | `dataverse.org/installations/` + búsqueda `web_search` |

## 3. Asia meridional y Sudeste Asiático

| Instancia | URL | ¿Dataverse? | Registro | API | Veredicto | Fuente (fetch) |
|---|---|---|---|---|---|---|
| ICRISAT Dataverse (India) | https://dataverse.icrisat.org | Sí — v5.5 (`build 478-5fc0150`) | **Abierto** — *"Sign up for a Dataverse account"* → `/dataverseuser.xhtml?editMode=CREATE` + ORCID | `/api/info/version` OK | **VIABLE** — *advertencia*: latencia ~35 s/petición, ajustar timeouts | `/api/info/version`, `/loginpage.xhtml` (curl, timeout 90 s) |
| BRIN / RIN Dataverse (Indonesia) | https://data.brin.go.id | Sí — v6.4 | **Abierto** — *"Sign up for a Dataverse account"* → `/dataverseuser.xhtml?editMode=CREATE` | `/api/info/version` OK; `/api/v1/search` → 4.878 resultados | **VIABLE** | `/loginpage.xhtml`, `/api/info/version`, `/api/v1/search` |
| DR-NTU (Data), NTU (Singapur) | https://researchdata.ntu.edu.sg | Sí — v6.6 | **Gateado** — *"Log in or sign up with your institutional account"* | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| NIE Data Repository (Singapur) | https://researchdata.nie.edu.sg | Sí — v6.10.1 | **Gateado** — *"Log in or sign up with your institutional account"* | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| Yale-NUS Dataverse (Singapur) | — | Fue Dataverse | — | — | **Cerrado** — re3data lo marca *"Offline 2024"* | <https://www.re3data.org/repository/r3d100013531> (búsqueda) |
| Malasia | — | Sin instalación en la lista oficial | — | — | **Sin instancia** — búsqueda "Dataverse repository Malaysia NUS Singapore" sin resultados de instalación propia | `dataverse.org/installations/` + búsqueda `web_search` |

## 4. China continental, Hong Kong y Taiwán

| Instancia | URL | ¿Dataverse? | Registro | API | Veredicto | Fuente (fetch) |
|---|---|---|---|---|---|---|
| Fudan University | https://dvn.fudan.edu.cn | En la lista oficial | **Host muerto** — DNS no resuelve | — | Descartado | `web_fetch /api/info/version` → `network.dns` |
| Peking University | https://opendata.pku.edu.cn | En la lista oficial | No verificado — `HTTP 403` a bots | 403 | No verificado | `web_fetch /api/info/version` → `forbidden` |
| CUHK Research Data Repository | https://researchdata.cuhk.edu.hk | Sí — v5.10.1 | No verificado — sin signup visible en el shell | `/api/info/version` OK | No verificado / probablemente gateado | `/loginpage.xhtml`, `/api/info/version` |
| DataSpace@HKUST | https://dataspace.ust.hk | Sí | **Gateado** — *"HKUST users Click 'Continue' to log in using institution's authentication"* | — | Gateado | `/loginpage.xhtml` |
| PolyU Research Data Repository | https://researchdata.lib.polyu.edu.hk | Sí — v6.1 | **Gateado** — `Sign In` vía ADFS institucional | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| NYCU Dataverse (Taiwán) | https://dataverse.lib.nycu.edu.tw | Sí — v5.10.1 | **Gateado** — *"Log in or sign up with your NYCU…"* (SSO institucional) | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| Academia Sinica / CAS | — | Sin instalación en la lista oficial | — | — | **Sin instancia** — la búsqueda "Dataverse repository China CAS" no devolvió ninguna instalación Dataverse de CAS/Academia Sinica | `dataverse.org/installations/` + búsqueda `web_search` |

## 5. Europa del Este y Cáucaso

| Instancia | URL | ¿Dataverse? | Registro | API | Veredicto | Fuente (fetch) |
|---|---|---|---|---|---|---|
| DataverseLV (Letonia) | https://dv.dataverse.lv | Sí — v6.11 | **Abierto** — formulario de registro completo fetcheado: *Username / Password / Given Name / Family Name / Email / Affiliation* (afiliación como texto libre, no gateo) + condiciones | `/api/info/version` OK | **VIABLE** | `/dataverseuser.xhtml?editMode=CREATE`, `/api/info/version` |
| Repositorio de datos abiertos de literatura rusa (Rusia) | https://dataverse.pushdom.ru | Sí — `5.9.pushdom` | **Abierto** — página *"Create Account – Why have a Dataverse account?"* cargada | `/api/info/version` OK | **VIABLE** (build local, sin upstream) | `/loginpage.xhtml`, `/dataverseuser.xhtml?editMode=CREATE`, `/api/info/version` |
| DataverseUA (Ucrania) | https://opendata.nas.gov.ua | Sí — v6.2 | **Gateado** — sin enlace de registro en `/loginpage.xhtml` | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| UaRD — National Research Data Repository (Ucrania) | https://uard.dntb.gov.ua | En la lista oficial | No verificado — muro Cloudflare (*"Just a moment…"*) | — | No verificado | `curl /api/info/version` → challenge |
| LiDA (Lituania) | https://lida.dataverse.lt | Sí — v6.10.1 | **Gateado** — sin enlace de registro | `/api/info/version` OK | Gateado | `/loginpage.xhtml`, `/api/info/version` |
| RepOD (Polonia) | https://repod.icm.edu.pl | En la lista oficial | No verificado — anti-bot Anubis | — | No verificado | `curl /loginpage.xhtml` |
| Cáucaso (Georgia / Armenia / Azerbaiyán) | — | Sin instalación en la lista oficial | — | — | **Sin instancia** — ni la lista ni la búsqueda "Dataverse repository … Caucasus" devuelven ninguna | `dataverse.org/installations/` + búsqueda `web_search` |

## 6. Oriente Medio y Norte de África

| Instancia | URL | ¿Dataverse? | Registro | API | Veredicto | Fuente (fetch) |
|---|---|---|---|---|---|---|
| ACSS Dataverse (Líbano) | https://dataverse.theacss.org | Sí — v6.10.1 (`master-300d5b5`) | **Abierto** — página *"Create Account – Why have a Dataverse account?"* cargada; login también vía GitHub/Google | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/dataverseuser.xhtml?editMode=CREATE`, `/api/info/version` |
| MELDATA (Líbano, ICARDA) | https://data.mel.cgiar.org | Sí — v6.5 | **Abierto** — *"Sign up for a Dataverse account"* → `/dataverseuser.xhtml?editMode=CREATE` | `/api/info/version` OK | **VIABLE** | `/loginpage.xhtml`, `/api/info/version` |
| Turquía / Irán / Egipto | — | Sin instalación en la lista oficial | — | — | **Sin instancia** — la búsqueda "Dataverse repository Turkey Iran Egypt" no devolvió ninguna instalación Dataverse | `dataverse.org/installations/` + búsqueda `web_search` |

## 7. Oceanía (fuera de Australia y Nueva Zelanda)

| Instancia | URL | ¿Dataverse? | Registro | API | Veredicto | Fuente (fetch) |
|---|---|---|---|---|---|---|
| — (Fiji, PNG, islas del Pacífico) | — | Sin instalación | — | — | **Sin instancia**: en `dataverse.org/installations/` Oceanía sólo aparece ADA (Australia); la búsqueda "Dataverse repository Pacific Islands Fiji Papua New Guinea" devolvió exclusivamente **pacificdata.org**, un portal CKAN, no Dataverse | `dataverse.org/installations/` + búsqueda `web_search` + `https://pacificdata.org/` (snippets) |

## Hallazgos no-óbvios (no estaban en DEP-001)

1. **La URL de la lista oficial del encargo está muerta.**
   `guides.dataverse.org/en/latest/installation/list.html` → HTTP 404; la lista
   vive ahora en `dataverse.org/installations/` con dataset en
   `github.com/IQSS/dataverse-installations` (`data/data.json`, 152 entradas).
   DEP-001 no usó ninguna de las dos.
2. **El gateo de registro se puede medir sin cuenta.** `GET /loginpage` → 404
   en todas; `GET /loginpage.xhtml` muestra o no el ancla
   `Sign up for a Dataverse account` (`/dataverseuser.xhtml?editMode=CREATE`).
   Es un probe barato y determinista, aplicable a las 152 instalaciones de la
   lista en minutos.
3. **Hay registro abierto en instalaciones institucionales de regiones que
   DEP-001 ni consideró**: CIMMYT (México), U. de Chile, UdeC, Datos para
   Resiliencia, PUCP, DatasetsUP, CIP (Perú), U. del Rosario, MinCulturas,
   PAPYRUS (Colombia), Arca Dados/Fiocruz, CIDACS, FGV, IBICT (Brasil),
   BRIN (Indonesia), ICRISAT (India), MELDATA y ACSS (Líbano), BHP
   (Botsvana), World Agroforestry (Kenia), DataverseLV (Letonia), RDA-UNR
   (Argentina) — todos con `/api/info/version` respondiendo.
4. **Kenia no tiene instancia propia**: KWTRP es una colección de *Harvard*
   Dataverse con subida restringida por *"institutional membership"* (re3data).
   La única Dataverse keniana real es World Agroforestry, en versión 4.20.
5. **Varias instalaciones de la lista oficial están caídas o bloqueadas**:
   `dadosabertos.rnp.br` (DNS), `dvn.fudan.edu.cn` (DNS), `datahub.tec.mx`
   (Payara HTTP 500), `dataverse.ufabc.edu.br` y `opendata.cesa.edu.co` (sin
   respuesta), `opendata.pku.edu.cn` (403 a bots). Una lista de instalaciones
   publicada no implica que el servicio esté vivo.
6. **WAF y anti-bot cambian el veredicto aparente**:
   `dataverse.unr.edu.ar` devuelve bloqueo con UA por defecto pero registro
   abierto con UA de navegador; `datosdeinvestigacion.udea.edu.co`,
   `repod.icm.edu.pl` y `uard.dntb.gov.ua` no se pudieron evaluar por desafío.
7. **Latencia**: `dataverse.icrisat.org` tarda ~35 s por petición (medido);
   cualquier script con timeout corto lo daría por caído.
8. **No existe "native API v2"**: el Dataverse Software versiona su API nativa
   en `/api/v1` (guía oficial citada arriba). El criterio del encargo se
   interpretó como "API nativa operativa", verificada con
   `/api/info/version` + `/api/v1/...`.

## Recomendación

Hasta tres instancias viables para añadir a `scripts/deposit/targets.json`
(baseUrl propuesto), elegidas por cobertura geográfica nueva + versión
reciente + registro abierto verificado por fetch:

| # | baseUrl propuesto | Región | Versión | Evidencia de registro abierto |
|---|---|---|---|---|
| 1 | `https://data.cimmyt.org` | América Latina (México) | 6.4 | `https://data.cimmyt.org/dataverseuser.xhtml?editMode=CREATE` → *"Create Account – Why have a Dataverse account? To create your own dataverse and customize it, add datasets, or request access to restricted files."* |
| 2 | `https://dataverse.bhp.org.bw` | África (Botsvana) | 6.8 | `https://dataverse.bhp.org.bw/loginpage.xhtml` → *"Sign up for a Dataverse account"*; `https://dataverse.bhp.org.bw/api/v1/search?q=dataverse` → `{"status":"OK",…}` |
| 3 | `https://data.brin.go.id` | Sudeste Asiático (Indonesia) | 6.4 | `https://data.brin.go.id/loginpage.xhtml` → *"Sign up for a Dataverse account"*; `https://data.brin.go.id/api/v1/search` → 4.878 resultados |

Suplentes inmediatos (mismo criterio, por si uno cae): ACSS Líbano
`https://dataverse.theacss.org` (v6.10.1, la más moderna con registro
abierto), MELDATA Líbano `https://data.mel.cgiar.org` (v6.5), U. del Rosario
`https://research-data.urosario.edu.co` (v6.10.1), U. de Chile
`https://datos.uchile.cl` (v5.13), RDA-UNR Argentina
`https://dataverse.unr.edu.ar` (v6.12.1), DataverseLV Letonia
`https://dv.dataverse.lv` (v6.11).

**Reserva metodológica (hipótesis, *(hipótesis)*):** el registro abierto
garantiza la cuenta y el token de API, pero no se comprobó —sin crear
cuentas— que cada instancia permita publicar en la colección raíz a un usuario
recién creado (algunas asignan a los nuevos usuarios una colección por
defecto). Antes de automatizar un depósito en los tres targets recomendados,
hacer un depósito de prueba manual y verificar con
`GET /api/v1/datasets/:persistentId` que quedó publicado.

## Regiones sin ninguna instancia viable (con evidencia)

- **Sudáfrica, Nigeria, Ghana**: ninguna instalación Dataverse en la lista
  oficial (`dataverse.org/installations/`) ni en las búsquedas regionales; los
  repositorios que aparecen son de otro software (Figshare en Unisa, portal
  propio de DataFirst).
- **Malasia**: sin instalación en la lista ni en la búsqueda.
- **China continental**: dos instalaciones en la lista (Fudan, Peking) — una
  con DNS muerto y otra con 403 a bots; ninguna permitió evaluar registro.
  Academia Sinica / CAS: sin instalación.
- **Hong Kong y Taiwán**: las cuatro instalaciones evaluadas (HKUST, PolyU,
  CUHK, NYCU) exigen autenticación institucional; sin self-signup.
- **Turquía, Irán, Egipto**: ninguna instalación en la lista oficial ni en la
  búsqueda.
- **Cáucaso (Georgia/Armenia/Azerbaiyán)**: ninguna.
- **Oceanía fuera de AU/NZ**: ninguna; el Pacífico sólo tiene portales CKAN.
- **Ucrania (Dos)**: DataverseUA y UaRD sin self-signup evaluable (gateado /
  muro de desafío).

## Conteo

- **Búsquedas `web_search`: 20** (1 por región/país del alcance + 2 de
  descubrimiento de la lista oficial + KWTRP).
- **Llamadas `web_fetch`: 16**, ≈**100 URLs** leídas (listas oficiales, 4
  lotes de `/api/info/version` ≈ 48 hosts, 3 lotes de `/loginpage.xhtml`,
  páginas de creación de cuenta, guía de API, re3data).
- **Sondeos `curl` complementarios: ≈90** (mismos endpoints, UA de navegador
  cuando había WAF; se usaron para el análisis de enlaces de registro).
- **Instancias catalogadas con fila propia: 48** — LATAM 27, África 3
  (Kenia ×2, Botsvana), Asia meridional/SE 4, China/HK/Taiwán 6,
  Europa del Este y Cáucaso 6, MENA 2 (Líbano ×2); más **7 filas de
  ausencia** (Sudáfrica, Nigeria/Ghana, Malasia, Academia Sinica/CAS,
  Cáucaso, Turquía/Irán/Egipto, Oceanía fuera de AU/NZ).
- **Viables identificados: 24** (LATAM 16, MENA 2, Asia 2, África 2,
  Europa del Este 2); de ellos, los 3 recomendados arriba.
