# Changelog

## [0.10.0](https://github.com/omega-pcf/05-kkgt/compare/v0.9.0...v0.10.0) (2026-12-09)

### Features

* **deposit:** add the Figshare mirror dataplane (SPEC-006 phase 2) ([71e857e](https://github.com/omega-pcf/05-kkgt/commit/71e857e8d54c6217684868e9200329f41f01da34))
* **deposit:** source the Dataverse contact email from package.json ([dff78df](https://github.com/omega-pcf/05-kkgt/commit/dff78df4463d37c6cad8f5a1271d31f32d613351))

### Bug Fixes

* **release:** guard the pyproject bump and relock uv.lock ([c66da13](https://github.com/omega-pcf/05-kkgt/commit/c66da13c8927f66fd19b9cce0d7885bef59f0e59))

## [0.9.0](https://github.com/omega-pcf/05-kkgt/compare/v0.8.0...v0.9.0) (2026-12-08)

### Features

* **dataplane:** adopt the one-way data model (SPEC-006 phase 0) ([e6abb2f](https://github.com/omega-pcf/05-kkgt/commit/e6abb2f721de3c8874b518d46dc3eb75dd7f88d0))

### Bug Fixes

* **citation:** point the Bhaskar note at the e-book DOI ([e73126b](https://github.com/omega-pcf/05-kkgt/commit/e73126b7f291aacc4fde79bf85e6cb5b0204a87e))
* **manifest:** validate the exclusion registry and name the whole family ([1bdbb36](https://github.com/omega-pcf/05-kkgt/commit/1bdbb365b9bd4519ee6b796581501f75d57e752f))

## [0.8.0](https://github.com/omega-pcf/05-kkgt/compare/v0.7.0...v0.8.0) (2026-12-05)

### Features

* **release:** guard the published artifacts against the tag, locally ([295e991](https://github.com/omega-pcf/05-kkgt/commit/295e9915ecedcf136146d1e65341ad4275badadb))

### Bug Fixes

* **figures:** pin the figure epoch so a release cannot drift the artifacts ([6bfc133](https://github.com/omega-pcf/05-kkgt/commit/6bfc133b6fdc19a05b5077bace7b97b84840050e))
* **paper:** date the page from the first Zenodo deposit ([0a8098a](https://github.com/omega-pcf/05-kkgt/commit/0a8098a15a4ac9abf632ce5f9fa601aed52cb031))
* **release:** run non-interactive by design and keep the config loadable ([c22a301](https://github.com/omega-pcf/05-kkgt/commit/c22a301ef6dff5e68455ed218693ce563588f50b))

## [0.7.0](https://github.com/omega-pcf/05-kkgt/compare/v0.6.0...v0.7.0) (2026-12-04)

### Features

* **build:** date the document by the last change to its sources ([c46a258](https://github.com/omega-pcf/05-kkgt/commit/c46a258b8f2b5ac51998ea469b3a147c37962880))

### Bug Fixes

* **release:** date the release artifact by the release commit ([4e436e5](https://github.com/omega-pcf/05-kkgt/commit/4e436e5ebea6630c913a57f4b21033aa9048ef5d))

## [0.6.0](https://github.com/omega-pcf/05-kkgt/compare/v0.5.0...v0.6.0) (2026-12-04)

### Features

* **build:** add pnpm run build:cleanup for on-demand artifact purging ([42c794d](https://github.com/omega-pcf/05-kkgt/commit/42c794d055b6b1f8874f2bd851f2925c2cf4b9d3))
* **build:** extend build:cleanup to the derived release files ([63a78e6](https://github.com/omega-pcf/05-kkgt/commit/63a78e6cfcf4c713c9df0daf6277ce1b9ebee8ad))
* **keywords:** declare the printed keyword line and gate it against main.tex ([39014c6](https://github.com/omega-pcf/05-kkgt/commit/39014c63449c750268beda23ab1bee2f74afb063))

### Bug Fixes

* **build:** derive the printed date from the content epoch ([27b86ff](https://github.com/omega-pcf/05-kkgt/commit/27b86ffa1b1feb9796f7c8080df18b43c6834d89))
* **citations:** adopt the canonical keys (05) ([bf79ee4](https://github.com/omega-pcf/05-kkgt/commit/bf79ee424a20dc07ee4c911094ada45a9e52e87d))
* **citations:** adopt the canonical keys (05) ([f222eb9](https://github.com/omega-pcf/05-kkgt/commit/f222eb9526a9384f33e2d0f2ddcf10ec44c432c6))
* **citations:** adopt the canonical keys (05) ([a4a4b1b](https://github.com/omega-pcf/05-kkgt/commit/a4a4b1b0b6817e8e543458f6baa4d29e2ff36fc0))
* **release:** point the preprint notes at the canonical citation keys ([9449a51](https://github.com/omega-pcf/05-kkgt/commit/9449a51d5cb94447753f5631867d6e1f71773a72))

## [0.5.0](https://github.com/omega-pcf/05-kkgt/compare/v0.4.0...v0.5.0) (2026-12-03)

### Features

* **build:** derive the dev identifier from the source content ([5c58315](https://github.com/omega-pcf/05-kkgt/commit/5c58315a9a7749680fcf4a79a8bb43f89ec6689d))
* **build:** derive the epoch from the source content ([fdf7c7e](https://github.com/omega-pcf/05-kkgt/commit/fdf7c7e46abfdae567a00730fb8b84ed70042df2))
* **build:** skip csl validation when no csl file exists ([2c253cf](https://github.com/omega-pcf/05-kkgt/commit/2c253cfef3cefaf95c7356a16e99b5ac9fbb4a70))
* **build:** skip the preprint notes when no csl file exists ([f562ad8](https://github.com/omega-pcf/05-kkgt/commit/f562ad8fa9dea15352cc57bbc756771678124119))
* **build:** swap the pdf atomically after a successful compile ([3b6b1df](https://github.com/omega-pcf/05-kkgt/commit/3b6b1dfed7799d4be7a96794124bcd6157897392))
* **build:** validate the csl data against the official schema ([487a3db](https://github.com/omega-pcf/05-kkgt/commit/487a3db660a9239606a8257e939714a06a386360))
* **citations:** add the ten references the v206 conclusions introduce ([9691342](https://github.com/omega-pcf/05-kkgt/commit/96913424d9ccde806a63c09020c4507bb2a7a2c3))
* **figures:** port the v202 round — the lattices figure and the hexagon throat ([69770b9](https://github.com/omega-pcf/05-kkgt/commit/69770b92dee3f5f803cea9e60268899b212aaff4))
* **figures:** port the v206 levels-clock figure and rename the drivers to the round ([394ec96](https://github.com/omega-pcf/05-kkgt/commit/394ec96133dd259d57e1c56e9e89c44c204382a0))
* **release:** write the preprint note into the generated citation files ([e77966a](https://github.com/omega-pcf/05-kkgt/commit/e77966ac220e29ce1b2ace65436782f3e8470884))
* **release:** write the preprint version into the csl notes ([fb6b3de](https://github.com/omega-pcf/05-kkgt/commit/fb6b3def4c11e827a9d2a3e74def70fd7654a269))
* **text:** merge the v206 conclusions, figure 7 and the new labels ([1d85934](https://github.com/omega-pcf/05-kkgt/commit/1d85934859b972782e7c50ab0d72a3aedffb6333))
* **typography:** port the witnessblock form to the family ([21ed2be](https://github.com/omega-pcf/05-kkgt/commit/21ed2be49352ab4a966d63fe02258ce798e82e21))

### Bug Fixes

* **build:** find docker when the shell PATH has lost the system directories ([f0c3ad4](https://github.com/omega-pcf/05-kkgt/commit/f0c3ad44d622baa0cd6cba5bfb29583e920f5085))
* **build:** retry a spawn-level latexmk failure and name its cause ([a86407c](https://github.com/omega-pcf/05-kkgt/commit/a86407c7fed9c68bf06ee3f0d541d4bec481f120))
* **citations:** repair the entries the schema flags ([d506a6f](https://github.com/omega-pcf/05-kkgt/commit/d506a6fe2805dfcee7d909bdf089840f082e1993))
* **citations:** set the real venues of the unverified entries ([14e4575](https://github.com/omega-pcf/05-kkgt/commit/14e45754654dd7503cd9834c5bf597dac8098c76))
* **citations:** use article for preprints per csl appendix iii ([4be5e2e](https://github.com/omega-pcf/05-kkgt/commit/4be5e2ebe83f3a527b31b1f6eda4749139b0de44))
* **figures:** pin the driver's own entry point to the committed figure ([9b44e01](https://github.com/omega-pcf/05-kkgt/commit/9b44e014372a89dd9bdc84f34119110a2edd866e))
* **figures:** strip the prose from figure 2 and flush the deferred floats ([db72208](https://github.com/omega-pcf/05-kkgt/commit/db722089db9bcec69425a1aac56aa689c589f1fb))
* **frontmatter:** carry the all-versions DOI in the title footnote, as the siblings do ([ffb7fed](https://github.com/omega-pcf/05-kkgt/commit/ffb7fed912c997a1bd5b6a31c331b905b5ce6ead))
* **paper:** remove the verb uses of the marks ([01ad319](https://github.com/omega-pcf/05-kkgt/commit/01ad3192bc587d66e6218450de3575ff4eb5b00d))
* **paper:** set off every mark, box the notation row, and cut the code enumeration ([2fb9012](https://github.com/omega-pcf/05-kkgt/commit/2fb9012c14cfaa75d6a0dfacab1543a7ba4779f1))
* **paper:** state the evidence classes precisely ([d64ecdb](https://github.com/omega-pcf/05-kkgt/commit/d64ecdbf9cafecf8cdd16cb1672a1ad7a626208a))

## [0.4.0](https://github.com/omega-pcf/05-kkgt/compare/v0.3.0...v0.4.0) (2026-11-29)

### Features

* **witness:** fill the AUD-002 gaps whose number is closed-form, and draft the working-practice note ([b57d45b](https://github.com/omega-pcf/05-kkgt/commit/b57d45bc33c4e99b411dab28d2183668963c21da))
* **witness:** mark the four claims whose tests the audit could not see ([56bb88d](https://github.com/omega-pcf/05-kkgt/commit/56bb88dbfc4a6be3052992e6e7441929bc198779))

## [0.3.0](https://github.com/omega-pcf/05-kkgt/compare/v0.2.0...v0.3.0) (2026-11-28)

### Features

* **paper:** name the last three P* sites and state the g2 invariant of the square torus ([db2ea6c](https://github.com/omega-pcf/05-kkgt/commit/db2ea6cc4937e36f6ab254e7745ca48c80161b34))

### Bug Fixes

* **citations:** the eight records the 232-record audit corrected ([d85992b](https://github.com/omega-pcf/05-kkgt/commit/d85992bca1b55ad54859520539a18239479ce3d0))
* **paper:** bind the wrong witnesses of AUD-002 to the tests that assert their numbers ([eaa1aae](https://github.com/omega-pcf/05-kkgt/commit/eaa1aaeaf860f618a379b51b7cd4487a6f3a8af9))
* **paper:** point the imported-statements sentence at the class the migration uses ([9e3f18d](https://github.com/omega-pcf/05-kkgt/commit/9e3f18df4cc83072c992b9b7c8e8724d757b75c9))
* **repo:** keep the family DOI convention — the concept DOI in metadata.doi ([6412851](https://github.com/omega-pcf/05-kkgt/commit/64128511bd1ffadb8dec4f0a24980f024b86f666))

## 0.2.0 (2026-11-28)

### Features

* add the author round v201 sources as received ([6684f0e](https://github.com/omega-pcf/05-kkgt/commit/6684f0e91146dd8b1979a4498326d0f4a72a33be))
* **build:** deterministic self-citation regions in README from CITATION.cff ([087e700](https://github.com/omega-pcf/05-kkgt/commit/087e7001b13592a6e3b5b03b3e48b43267b6a493))
* **build:** generate the counts the living documents state ([58f1148](https://github.com/omega-pcf/05-kkgt/commit/58f1148d7cf6547bc38fafdf81085ac0c7ea9ddb))
* **build:** measure the per-class counts of the section -> test map ([8c65d29](https://github.com/omega-pcf/05-kkgt/commit/8c65d29d6c1597b6fc8ce39a1e5e4a93d4675091))
* **build:** pin the family's shared files with a manifest gate ([505f8d2](https://github.com/omega-pcf/05-kkgt/commit/505f8d2fb65def4f53f56adb68d563374cd9a113))
* **build:** pin the unified build.ts in the family manifest ([6894158](https://github.com/omega-pcf/05-kkgt/commit/6894158bfa13bc46582895726745567f06372eb1))
* **build:** sync the manuscript's count regions with the measurements ([b1dfb12](https://github.com/omega-pcf/05-kkgt/commit/b1dfb124482d07cce4b994407a0793629863d825))
* **citation:** add the 28 records of the v201 provenance ([c2515a8](https://github.com/omega-pcf/05-kkgt/commit/c2515a8094654644bd3997251dabd9b2dc81b97a))
* **citation:** add the Gelfond and Snyder records, fix the DLMF section ([4dab79e](https://github.com/omega-pcf/05-kkgt/commit/4dab79e544018ea80a3424671f324ea723a9fe39))
* **citation:** add the quotient-rule source ([ea7d66e](https://github.com/omega-pcf/05-kkgt/commit/ea7d66e707a6940fc0856df9b6ab5d8335ccb4a5))
* **citations:** add citation.csl.json for the 116 manuscript references ([bdbf1e8](https://github.com/omega-pcf/05-kkgt/commit/bdbf1e877c9154358da975959c022126500bc4bf))
* **citations:** add the 19 references of the v108 round ([a005a95](https://github.com/omega-pcf/05-kkgt/commit/a005a9515a4630323480c5dfcc39fb9fe2143b1a))
* **citations:** add the 63 records of the v134 provenance ([bb6ab50](https://github.com/omega-pcf/05-kkgt/commit/bb6ab50f690695763ff9e6cb9c6db8c2a358aa92))
* **citations:** add the one record of the v136 provenance ([1be2d3d](https://github.com/omega-pcf/05-kkgt/commit/1be2d3d09f7346afc9792d8ec72dd83fb34d4d42))
* **citations:** add the two records of the v138 provenance ([ea73175](https://github.com/omega-pcf/05-kkgt/commit/ea7317517728168157b09d47d7e7e26519788fc3))
* **figures:** adopt the v201 generator ([48dd863](https://github.com/omega-pcf/05-kkgt/commit/48dd863f15f5369a85746eefdb76e4d1bc1e4c88))
* **lean:** add the Mathlib lake project for TorreKK_LYR_v28 ([58d399a](https://github.com/omega-pcf/05-kkgt/commit/58d399a5ada356cd668623fd14b561604b226219))
* **lean:** merge the author's v34 - Hopf foliation, J, the compression limit ([e733324](https://github.com/omega-pcf/05-kkgt/commit/e733324f63878f334fb982048bc0c76fa1dcd08c))
* **lean:** port the author's v35 to our toolchain - 0 errors ([3b42e98](https://github.com/omega-pcf/05-kkgt/commit/3b42e98af73f520cf9061461bd619e3d0060a2dd))
* **paper:** add the dictionary-and-networks row to the summary table ([653fc10](https://github.com/omega-pcf/05-kkgt/commit/653fc1020448ad88fd9331670d00d31ffabd90cd))
* **paper:** align with the v134 provenance - contents, figures, generators ([4c3eb77](https://github.com/omega-pcf/05-kkgt/commit/4c3eb77fd5768155344dfc85ecf68ad6ad11d1e0))
* **paper:** integrate the Background section of the v134 provenance ([3eb870c](https://github.com/omega-pcf/05-kkgt/commit/3eb870c6b74bb0b1d608a64ce04e0ac08d1f3683))
* **paper:** integrate the v136 provenance - axiom F10 and its corollaries ([2b244e2](https://github.com/omega-pcf/05-kkgt/commit/2b244e27bb9ea4145c3764c49455825bf4390c7a))
* **paper:** port the network-and-triad prose of the physical retroduction ([8504309](https://github.com/omega-pcf/05-kkgt/commit/8504309b55a49aa4f94b1faa1405b9cc15acef7c))
* **paper:** port the QEC reading and the two-brane wording of v138 ([b5d5b01](https://github.com/omega-pcf/05-kkgt/commit/b5d5b01c97551158250c4d78fa74681efd919098))
* **paper:** print the counted claims of the text from generated macros ([df343f4](https://github.com/omega-pcf/05-kkgt/commit/df343f4db14c0e24faba6303f37fcc0762c68f5a))
* **paper:** print the received date, the last-modified date and the version ([2488097](https://github.com/omega-pcf/05-kkgt/commit/2488097978c3b4f7966fa318b092d784606efc1f))
* **pipeline:** set repository identity for 05-kk-golden-throat ([799475f](https://github.com/omega-pcf/05-kkgt/commit/799475f7b2b951f2226c6caf36290633700b1a7b))
* **scripts:** generate the witness census and gate it in validate ([fc0e365](https://github.com/omega-pcf/05-kkgt/commit/fc0e365afa3e4cfe4ae605b8c3acb09d63eae9b5))
* **sections:** port seccion_47 and move the note to forty-seven sections ([1bd9c9f](https://github.com/omega-pcf/05-kkgt/commit/1bd9c9fc6dff81366fb8506ff94a0414e650c24f))
* **tests:** port section 44 and tie every witness to its test ([fe58c9a](https://github.com/omega-pcf/05-kkgt/commit/fe58c9a6b2f16aaafab2c1262026bfdbb4bba76e))
* **tests:** port sections 45 and 46, and tie every new claim to its test ([90dd8ee](https://github.com/omega-pcf/05-kkgt/commit/90dd8ee5d3314a2f63c43a72977dd6751c54ffab))
* **tex:** convert the manuscript to amsart with a biblatex bibliography ([752200e](https://github.com/omega-pcf/05-kkgt/commit/752200e552025cf674adf6dc5f95f296cc1ce447))
* **tex:** re-apply the amsart conversion to the v108 manuscript ([ef0d438](https://github.com/omega-pcf/05-kkgt/commit/ef0d4388877881cca3ac4040213bd3a1a79f15ce))
* **tex:** standardise the witness system with colour and list form ([227f0e7](https://github.com/omega-pcf/05-kkgt/commit/227f0e75990ca2bb07fd2efac00c7cede57098f1))
* **witnesses:** one meaning per bracket, and the obvious gates closed ([67fff6c](https://github.com/omega-pcf/05-kkgt/commit/67fff6c657e5c8fc62a06882ca36aa1fd0375a31))

### Bug Fixes

* **build:** add the SPEC-004 AC-13 before:init guard to .release-it.ts ([10c54b3](https://github.com/omega-pcf/05-kkgt/commit/10c54b3d23098fceb29a716c026fff1f3ca19080))
* **build:** commit the clean version token and inject the dev suffix at build time ([b2da631](https://github.com/omega-pcf/05-kkgt/commit/b2da6314ed3450f2cf26dbc6e39dc73d650595e3))
* **citation:** drop the duplicated doi from the note fields ([39b739f](https://github.com/omega-pcf/05-kkgt/commit/39b739f14632002153c7a95bfcd17eb3b566d5c2))
* **citations:** reconcile twelve records and add the four arXiv DOIs ([7dd657a](https://github.com/omega-pcf/05-kkgt/commit/7dd657a6a63ce625c48907e8f8b7a3bb22ab5be8))
* **citations:** retarget four class-b testrefs to the tests that assert them ([7a0eb17](https://github.com/omega-pcf/05-kkgt/commit/7a0eb1771fbf01a5a966bebf54337c66f374cadf))
* **citation:** typeset the version token in monospace ([82a7bef](https://github.com/omega-pcf/05-kkgt/commit/82a7bef9b2e9c1ef5fd1d6df444e7a8cfc914970))
* **citation:** unify the Grisales Herrera record to the Universidad del Tolima repository original ([1330f03](https://github.com/omega-pcf/05-kkgt/commit/1330f038949a310ecade55d4d5cfe4716da1815a))
* **citation:** use the canonical en-dash title in cross-references ([0fd41bd](https://github.com/omega-pcf/05-kkgt/commit/0fd41bd770e522d494fe031ba4901afad542c34c))
* **citation:** write release dates in the pinned CST6 zone, not UTC ([f480e80](https://github.com/omega-pcf/05-kkgt/commit/f480e800e9493d20c733cbddba07159c03ee0987))
* **figure:** de-embed the prose of figure 1 and make what stays readable ([ff44a61](https://github.com/omega-pcf/05-kkgt/commit/ff44a61bf6ecf0b086c1a2ddee6e340d9f2bff59))
* **figures:** de-embed fig_background and pin the deterministic render ([f2910e7](https://github.com/omega-pcf/05-kkgt/commit/f2910e74e91987cc5ff156bee5bf838ab2beb184))
* **figures:** flush figures 4 and 5 onto their own float pages ([7ce658c](https://github.com/omega-pcf/05-kkgt/commit/7ce658ca2dd03de0742739693d1fb856c8504402))
* **figures:** generate the figures deterministically and text-extractable ([2a24a64](https://github.com/omega-pcf/05-kkgt/commit/2a24a64aa08372de5372fe1f7c4a88eb9ce5a4ec))
* **frontmatter:** affiliations and e-mails on the cover, tier legend in the first-page footnote ([b5b8b59](https://github.com/omega-pcf/05-kkgt/commit/b5b8b59da2ac18f582b4de32a08efa57746f1bef))
* **frontmatter:** label the version in the date line ([b55f3f4](https://github.com/omega-pcf/05-kkgt/commit/b55f3f4f0cc2811790c5798de01757a9a9c2f166))
* **frontmatter:** print the received date in long form ([e43c3a8](https://github.com/omega-pcf/05-kkgt/commit/e43c3a88b7688f34543c0898325d3a0361342942))
* **frontmatter:** put the family date line in bold labels ([77ad728](https://github.com/omega-pcf/05-kkgt/commit/77ad72890a53fc87d76e2f2ab40a1d25914f04b0))
* **frontmatter:** restore the manuscript byline and the amsart address placement ([9105259](https://github.com/omega-pcf/05-kkgt/commit/9105259d3c0fbb5b4508fa04465ac8e5c9963b4d))
* **lean:** clear the pending tactic linters ([6434b22](https://github.com/omega-pcf/05-kkgt/commit/6434b222be5b10707e7a3c4cec22a55506c45102))
* **lean:** compile TorreKK_LYR_v28 against Mathlib v4.33.1 ([ced2cb7](https://github.com/omega-pcf/05-kkgt/commit/ced2cb7a9544f085c1136a15ad429086385b9d06)), closes [#print](https://github.com/omega-pcf/05-kkgt/issues/print)
* **lean:** compile TorreKK_LYR_v33 against Mathlib v4.33.1 ([efbd304](https://github.com/omega-pcf/05-kkgt/commit/efbd304820cea028b50be580177df08d4fc77ac3))
* **lean:** drop the removed Polynomial.coeff constant in golden_is_algebraic ([29ab3b1](https://github.com/omega-pcf/05-kkgt/commit/29ab3b11a3b281cb572e58ea8d42dd22dd64a9ca))
* **lean:** port the author's v43 to our toolchain ([032a023](https://github.com/omega-pcf/05-kkgt/commit/032a0239c0e4d2177a32706b0a2c153d91ad1bcf))
* **lean:** take the longLine suppression to file scope and close the two field_simp goals with ring_nf ([ecc0a80](https://github.com/omega-pcf/05-kkgt/commit/ecc0a80c3c54b095c983734f65de8ba3fa24e76e))
* **paper:** accept arbitrary tag strings in witness macros ([d2e99db](https://github.com/omega-pcf/05-kkgt/commit/d2e99db792f8de3762a6361b86411963fe70fba4))
* **paper:** cite Gelfond and Snyder at every claim site ([750e5b1](https://github.com/omega-pcf/05-kkgt/commit/750e5b1e4e9e7a2f95163752c7d404a6e0143113))
* **paper:** cite the quotient rule at the stereographic item ([2fc6b8b](https://github.com/omega-pcf/05-kkgt/commit/2fc6b8b6cc3d951acc307edf2e63df7f61ba32d4))
* **paper:** cite the sources of the five classical results ([d4294d0](https://github.com/omega-pcf/05-kkgt/commit/d4294d03bda66bb9ae8cc23975ca93d537ff440a))
* **paper:** close block witnesses with \witness, not \par\noindent \tier ([ee05f2f](https://github.com/omega-pcf/05-kkgt/commit/ee05f2f96b58ea60549401d27f1f040e770e2abd))
* **paper:** drop a stray space and an orphan period after witness blocks ([ffea84d](https://github.com/omega-pcf/05-kkgt/commit/ffea84de7959efe01ed609a48b4ea1d6dc2f9de7))
* **paper:** enumerate section 47 in Code and data ([7f9a194](https://github.com/omega-pcf/05-kkgt/commit/7f9a1946a5d2e78c5017fb34a6958789b6981eec))
* **paper:** retire the figure witness labels from the captions ([cebd4f5](https://github.com/omega-pcf/05-kkgt/commit/cebd4f5e231af0601b174feffb3e489ad80af2d0))
* **paper:** standardize the witness tag sizes ([97217b0](https://github.com/omega-pcf/05-kkgt/commit/97217b0d836d307e9b6d25772c6b529d2ab2533f))
* **paper:** start a line with every closing mark of an imported statement ([6140d05](https://github.com/omega-pcf/05-kkgt/commit/6140d05cd1862797751bf53aace5442130249332))
* **pipeline:** rename generated bibliography keys by position ([0eb9ece](https://github.com/omega-pcf/05-kkgt/commit/0eb9ecea032c701633064d64685cdf4de36c2544))
* **tests:** retire the rational-step test of the superseded normalisation ([cb80718](https://github.com/omega-pcf/05-kkgt/commit/cb8071834ff44e03d4ba41b723da7cbd40fdc87e))
* **witnesses:** no bare tag ever sits on its own line ([81b9814](https://github.com/omega-pcf/05-kkgt/commit/81b981407419329c1a084f753476897a6491b011))
* **witness:** move the citation out of the seven own-line witness tags ([c4ca9bb](https://github.com/omega-pcf/05-kkgt/commit/c4ca9bb42e0c3fb24107b23d13999c7a0c1ffee8))
* **witness:** unify the break policy to S8 ([a82bd8d](https://github.com/omega-pcf/05-kkgt/commit/a82bd8d076c166ebd2a16571de82565661385bd5))
