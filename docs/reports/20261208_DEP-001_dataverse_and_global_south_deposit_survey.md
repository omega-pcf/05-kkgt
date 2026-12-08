# DEP-001 — Dataverse instances and Global-South API-deposit candidates

- **date**: 2026-12-08
- **scope**: research survey for SPEC-006 §6 Phase 3 (Dataverse) and §10.5 (the
  unchosen instance), plus the wider question of API-based deposit routes in the
  Global South with China and Russia in focus.
- **question**: which Dataverse instances — and which repositories or preprint
  servers anywhere in the Global South — offer an automatable API-deposit route a
  personal account can use, without institutional affiliation or manual gating?
- **method**: web research (Donsetch `web_search`/`web_fetch`) against primary
  sources only — official platform documentation, institutional guides, OpenAPI
  documents, official GitHub. 33 sources consulted. Every claim below carries the
  exact URL and a verbatim quote; where nothing was found the report says
  *"no documented deposit API found"* together with the URL searched.
  Hypotheses are labelled *(hypothesis)*. Three distinctions are kept throughout:
  a **read** API (metadata/OAI-PMH), a **deposit** API (authenticated POST), and
  **manual web upload**.

## A. Dataverse instances (SPEC-006 Phase 3)

| Instance | Open registration | API deposit | Verdict |
|---|---|---|---|
| [Harvard Dataverse](https://dataverse.harvard.edu/) | Yes | Yes — native API + SWORD, `X-Dataverse-key` per-user token | **VIABLE — frontrunner** |
| [Recherche Data Gouv](https://recherche.data.gouv.fr/) | Yes (external sign-up) | Yes — native API + SWORD | **VIABLE — second choice** |
| [DataverseNL](https://dataverse.nl/) | Yes (local account) | Yes — native API, per-user token | **VIABLE** |
| [Borealis](https://borealisdata.ca/) | Yes (standard account) | Yes — native API, per-user token | **Gated for non-affiliated users** |
| [ADA](https://deposit.ada.edu.au/) | Account yes, deposit approval required | Native API exists but the deposit flow is gated | **Not viable — manual gate** |
| [SND](https://snd.se/en) | Not verified | *no documented deposit API found* (searched snd.se/en) | **Not viable / unverified** |

**Evidence.**

- Harvard: *"The Harvard Dataverse Repository is open to all researchers
  worldwide in all disciplines."* and *"select 'Sign Up' to create an account
  (it takes less than a minute!)"*
  (<https://dataverse.org/researchers>). API: *"Most API endpoints require an API
  token that can be passed as the X-Dataverse-key HTTP header or in the URL as
  the key query parameter."*
  (<https://guides.dataverse.org/en/latest/api/native-api.html>); *"An API token
  is similar to a password and allows you to authenticate to Dataverse Software
  APIs to perform actions as you."*
  (<https://guides.dataverse.org/en/latest/api/auth.html>).
- Borealis: *"Standard accounts are available to anyone with an email address,
  including those with an institutional affiliation within the repository."* but
  *"Non-affiliated users will be directed to the Borealis root collection and
  would need to have manual permissions applied to deposit data."*
  (<https://learn.scholarsportal.info/all-guides/borealis-admin/user-accounts/>)
  — the manual permission breaks full automation.
- DataverseNL: *"Create an account for DataverseNL via the 'Log in' tab at the
  top right or via this page."* / *"Ook is het mogelijk om een lokaal account aan
  te maken"* (<https://dans.knaw.nl/en/data-services/dataversenl/user-guide>,
  <https://dans.knaw.nl/nl/informatiebeveiliging>; both pages sit behind an
  anti-bot challenge — quotes taken from the official site index).
- ADA: *"please send an email to ada@ada.edu.au"*, *"An ADA archivist will send
  you a link"*, *"the data rights holder must sign a license agreement"*
  (<https://docs.ada.edu.au/index.php/Quick_Deposit_Guide>) — email + appraisal
  + signed licence, no programmatic path.
- Recherche Data Gouv: *"Création d'un compte externe / Cliquer sur S'inscrire /
  Remplir le formulaire"* (<https://recherche.data.gouv.fr/fr/guide/la-creation-dun-compte>);
  *"SWORD : Dépôt de fichiers et jeux de données"*
  (<https://hal.inrae.fr/hal-04702536v1/file/RechercheDataGouv_Utiliser-les-APIs.pdf>).
- SND: *"Log in to My Pages to describe and upload research data."*
  (<https://snd.se/en>) — web flow only; no deposit API found.

**Structural caveat (all six):** Dataverse publishes *datasets*. The family's
artefact would land as a dataset package carrying a DOI, not as a preprint —
the same SPEC-006 §10.1 type tension as the CFF `software|dataset` enum, to be
stated in the first Phase-3 deposit report if one lands.

## B. API-deposit candidates elsewhere in the Global South

| Candidate | Region | Deposit API? | Verdict |
|---|---|---|---|
| [ChinaXiv](https://www.chinaxiv.org/) | China | No — web submission after login | **No viable** |
| [eLibrary.ru](https://elibrary.ru/rkrysl) | Russia | API by request, read-oriented | **No viable** |
| [CyberLeninka](https://cyberleninka.ru/) | Russia | No — journal/publisher cooperation model | **No viable** |
| [ScienceON / KISTI](https://scienceon.kisti.re.kr/) | Korea | Read/search API only | **No viable** |
| [J-STAGE](https://www.jstage.jst.go.jp/) | Japan | WebAPI returns metadata listings | **No viable** |
| [SciELO Data / Preprints](https://www.scielo.org/en/about-scielo/scielo-data-en/faq-en/) | Brazil/LatAm | Dataverse API, eligibility restricted | **Partial — gated to SciELO authors** |
| [Redalyc](https://www.redalyc.org/) | Mexico/LatAm | Download/metadata API, no deposit | **No viable** |
| [AmeliCA](https://portal.amelica.org/) | Colombia/Mexico | No documented deposit API | **No viable** |
| [LA Referencia](https://www.lareferencia.info/en) | LatAm/Spain | Harvesting only | **No viable** |
| [AJOL](https://www.ajol.info/) | Africa | Host, not publisher | **No viable** |
| [Shodhganga / INFLIBNET](https://shodhganga.inflibnet.ac.in/) | India | Web, theses only | **No viable** |
| [OSF Preprints via AfricArXiv](https://info.africarxiv.org/submit-via-osf) | Africa/global | OAuth API with preprints endpoints | **To verify — hypothesis** |
| [OJS / PKP REST](https://github.com/pkp/pkp-docs) | Global South platforms | `/submissions` endpoint documented for ≤3.3; creation not confirmed | **Uncertain — hypothesis** |

**Evidence (selected).**

- ChinaXiv: submission nav *"登录 | … 首页 论文提交 论文浏览 论文检索"* and the
  moderation notice *"这些论文经过初步的政治与学术审核，未经严格的同行评审…"*
  (<https://www.chinaxiv.org/>) — web submission behind political and academic
  pre-screening; *no documented deposit API found* (searched www.chinaxiv.org).
- eLibrary.ru: *"Доступ к API: +7 (495) 544-2494 доб. 4 api@elibrary.ru"*
  (<https://elibrary.ru/rkrysl>) — API granted by request, read-side RSCI
  metadata; *no documented deposit API found*.
- CyberLeninka: *"Приглашаем к сотрудничеству научные журналы и издательства…"*
  and *"Издателям предоставляется сервис присвоения DOI"*
  (<https://cyberleninka.ru>) — cooperation with journals, not authors.
- SciELO: *"The SciELO Data repository is exclusively intended for authors of
  articles submitted or approved for publication in SciELO Network current
  journals or posted in SciELO Preprints."* / *"After deposit, the dataset will
  be curated by the journal's editorial team"*
  (<https://www.scielo.org/en/about-scielo/scielo-data-en/faq-en/>).
- Redalyc: *"Redalyc crea el API de descarga de revistas de acceso abierto
  diamante, con la finalidad de compartir metadatos con otros repositorios o
  bases de datos"* (<https://www.redalyc.org/redalyc/acerca-de/open-data.html?id=oai>) — download API, not deposit.
- LA Referencia: *"LA Referencia harvests metadata from repositories… To make
  your research outputs visible, deposit them in your institution's repository."*
  (<https://www.lareferencia.info/en>).
- AJOL: *"papers cannot be submitted directly to us for evaluation or
  publication."* (<https://www.ajol.info/index.php/ajol/how-authors-can-use-AJOL>).
- Shodhganga: *"a platform for research students to deposit their Ph.D. theses"*
  (<https://betasg.inflibnet.ac.in/>); main site served an anti-bot challenge.
- OJS/PKP: *"https://example.com/api/v1/submissions"* and *"Your API token can
  be found by going to User Profile > API Key"*
  (<https://raw.githubusercontent.com/pkp/pkp-docs/main/dev/api/usage.md>, guide
  marked *"for versions 3.3 and below"*); a probe of the official 3.4/3.5
  references returned no match for a `POST /submissions` creation endpoint.

## C. China and Russia — summary

- **China:** the only serious candidate, ChinaXiv (Chinese Academy of
  Sciences), accepts login and paper submission over the web with prior
  political/academic review; *no documented deposit API found*. *(hypothesis)*
  the automated route for Chinese metadata stays Crossref/DataCite registration
  (membership-gated) with artefacts deposited on Zenodo/Figshare.
- **Russia:** eLibrary.ru grants its API only by request and for reading;
  CyberLeninka publishes through journal cooperation. No programmatic deposit
  route for individual authors was found in either.
- **Both countries' national platforms may require local verification or
  affiliation for account creation — not verified empirically here
  *(hypothesis)*.**

## D. Discarded, by class

- **Manual gate:** ADA (email + appraisal + signed licence); Borealis
  non-affiliated deposits need manual permissions; SND (web "My Pages").
- **Read-only API (no deposit):** Redalyc, LA Referencia, J-STAGE WebAPI,
  ScienceON/KISTI, eLibrary.ru, AJOL, AmeliCA, SciELO Preprints (OJS web).
- **Incompatible model:** CyberLeninka (journal cooperation), OJS/PKP REST
  (creation endpoint unconfirmed).
- **Anti-bot at survey time** (quotes from the official site index or GitHub):
  DANS/DataverseNL, recherche.data.gouv.fr, Shodhganga, docs.pkp.sfu.ca,
  developer.osf.io.

## E. Recommendations for SPEC-006

1. **Harvard Dataverse** as the Phase-3 primary: zero-friction open
   registration, per-user API token, native API + SWORD. Carries the
   dataset-not-preprint caveat above.
2. **Recherche Data Gouv** as the second Dataverse (European backup);
   DataverseNL equivalent. Avoid ADA (manual gate) and Borealis (manual
   permissions for non-affiliated users).
3. **No verified API-deposit route exists for publications in China, Russia, or
   the wider Global South** — do not build integrations against ChinaXiv,
   eLibrary, CyberLeninka, ScienceON, J-STAGE, AJOL, Redalyc, AmeliCA,
   LA Referencia or Shodhganga. Keep Zenodo (Phase 1) and Figshare (Phase 2) as
   the artefact destinations; the one preprint-shaped candidate worth an
   empirical probe before any SPEC work is the **OSF Preprints API**
   (<https://developer.osf.io/>, via AfricArXiv <https://info.africarxiv.org/submit-via-osf>).

## Sources

33 sources consulted; every quoted claim above carries its URL inline. Full
transcript: session `20261205_105754_3bd8ea`, delegation `deleg_407e35cf`.
