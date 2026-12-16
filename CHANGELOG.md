# Changelog

## [4.2.0](https://github.com/renalreg/radar/compare/v4.1.1...v4.2.0) (2026-12-16)


### Features

* **RD-31:** Replace outdated dependencies and remove unused ones ([ebeb9d8](https://github.com/renalreg/radar/commit/ebeb9d80811949580dca778dda68a21ddab1bed0))


### Bug Fixes

* repair existing and remove old eGFR calculations ([#114](https://github.com/renalreg/radar/issues/114)) ([6fe78b9](https://github.com/renalreg/radar/commit/6fe78b94e0816bd08f9fb23dcf296c7b9cdcd60d))

## [4.1.1](https://github.com/renalreg/radar/compare/v4.1.0...v4.1.1) (2026-10-29)


### Bug Fixes

* **deps:** bumped cornflake to fixed dep ([#110](https://github.com/renalreg/radar/issues/110)) ([b09ac49](https://github.com/renalreg/radar/commit/b09ac498e1ee61358fb2c83889363d47f407c5ab))

## [4.1.0](https://github.com/renalreg/radar/compare/v4.0.1...v4.1.0) (2026-10-26)


### Features

* **deps:** Upgrade to Flask 3.1 / Werkzeug 3.1.9 and companion packages ([39ac448](https://github.com/renalreg/radar/commit/39ac4482fb95c886796a46581ac3caf62d12db55))
* **RD-12:** added international branch code into current code and added switch between them ([6da694f](https://github.com/renalreg/radar/commit/6da694f83af78c55cce829486b0c8fec7956c488))


### Bug Fixes

* **RD-10:** ruff linting and formating, deptry fixes, removal of deps not needed. ([6341f4e](https://github.com/renalreg/radar/commit/6341f4e23748c3632c50a4c07ec7951a933c4586))
* **RD-11:** fix(RD-11):  ([8967693](https://github.com/renalreg/radar/commit/8967693bfed15a05c58f61083aff79c314e8a586))

## [4.0.1](https://github.com/renalreg/radar/compare/v4.0.0...v4.0.1) (2026-10-01)


### Bug Fixes

* **RD-5:** RADAR Exporter - Crash (or warning?) Due to Models  passive deletes was set on the wrong side, caused warning to raise and sqlalchemy to ignore it ([c8e19ae](https://github.com/renalreg/radar/commit/c8e19ae5a00a1251978f363fca3bc48613266c87))

## [4.0.0](https://github.com/renalreg/radar/compare/v3.3.0...v4.0.0) (2026-09-29)


### ⚠ BREAKING CHANGES

* **docker:** upgraded radar to use docker, fixed bugs that appeared and some modernisation

### Features

* **docker:** upgraded radar to use docker, fixed bugs that appeared and some modernisation ([5e51d81](https://github.com/renalreg/radar/commit/5e51d814b5789e1d9e9660dc01456dacffa82cac))

## [3.3.0](https://github.com/renalreg/radar/compare/v3.2.1...v3.3.0) (2026-09-28)


### Features

* Batch source ype edit ([#47](https://github.com/renalreg/radar/issues/47)) ([d6cb187](https://github.com/renalreg/radar/commit/d6cb187a80185f95049084057d6b0742a488671b))
* **ITSM-1479:** RADAR - UKRDC Data Issue (DOBs) ([#73](https://github.com/renalreg/radar/issues/73)) ([8fab9a8](https://github.com/renalreg/radar/commit/8fab9a809fb8f123ab337dc27f921143e0a97848))
* paraprotein ([#49](https://github.com/renalreg/radar/issues/49)) ([9adfec8](https://github.com/renalreg/radar/commit/9adfec8a1536c6095d2b1c0471d77168cf445f5e))
* **RD-4:** GitHub Repo - "Tidy" Badges ([#70](https://github.com/renalreg/radar/issues/70)) ([274ada2](https://github.com/renalreg/radar/commit/274ada27184229696ab6392ee930d06b875fbc5b))
* **RDR-787:** Genetic Variants table ([#55](https://github.com/renalreg/radar/issues/55)) ([b30cfad](https://github.com/renalreg/radar/commit/b30cfadba0f14819621e416de7aab90ba9fcd710))
* **RDR-866:** HLA Mismatch ([#53](https://github.com/renalreg/radar/issues/53)) ([b4767ed](https://github.com/renalreg/radar/commit/b4767ed9b5331313dfe6fce42f0d09f8c1264283))
* **RDR-869-v2:** Add diagnosis options to MembNeph screen in RaDaR ([#68](https://github.com/renalreg/radar/issues/68)) ([9129369](https://github.com/renalreg/radar/commit/91293692e36bec23b7bc8c6f92a85a3923ad1cd1))
* **RDR-869:** Add diagnosis options to MembNeph screen in RaDaR ([#67](https://github.com/renalreg/radar/issues/67)) ([6101bf7](https://github.com/renalreg/radar/commit/6101bf7460c161e08eef6c79d736ced4d3bab6be))
* **RDR-887:** Changing patients recruiting hospitals ([#60](https://github.com/renalreg/radar/issues/60)) ([486d483](https://github.com/renalreg/radar/commit/486d483e4aae0e886af6f53d0a3bcc90c77e0a45))
* **RDR-897:** Improve Importer Logging ([#63](https://github.com/renalreg/radar/issues/63)) ([4cb20d1](https://github.com/renalreg/radar/commit/4cb20d17f8205879372f55f3faa9c435aac2892d))
* **RDR-913:** Add GitHub Actions to RADAR "Backend" ([07edd50](https://github.com/renalreg/radar/commit/07edd50367c8c36e93c568fa755a61eca33185b3))
* **RDR-921:** Fix data send for no consent ([#66](https://github.com/renalreg/radar/issues/66)) ([1142eea](https://github.com/renalreg/radar/commit/1142eea85cd0613646125c3ed5d6e5a6c35ec942))
* **RDR-928:** Add new mandatory options to the "Recruit a Patient" screen relating to email address ([#72](https://github.com/renalreg/radar/issues/72)) ([d537175](https://github.com/renalreg/radar/commit/d53717579c47f267bed242f16f528566858956e9))
* **RDR-930:** Basic date validation not working at recruitment ([#77](https://github.com/renalreg/radar/issues/77)) ([d1e8ce0](https://github.com/renalreg/radar/commit/d1e8ce0c0217446b410a723f8861320ac89a22f8))
* **UK-178:** Serializer fixes ([#75](https://github.com/renalreg/radar/issues/75)) ([e748dc2](https://github.com/renalreg/radar/commit/e748dc25744acf435c290ca32b3db5d99ba31c08))


### Bug Fixes

* **ITSM-1478:** RADAR - Unable to save DOB ([e8b3b53](https://github.com/renalreg/radar/commit/e8b3b53f606822cf9f7b106f028d9cac904087b6))
* Security fix for forgotten credentials ([#46](https://github.com/renalreg/radar/issues/46)) ([21f2b9e](https://github.com/renalreg/radar/commit/21f2b9e17642c33d8aaea641fb901825e34cfe24))
* **UK-178:** UKRDC RADAR Exporter / RADAR UKRDC Importer ([65e2337](https://github.com/renalreg/radar/commit/65e2337c14bc6f0d25a528102f032ea021518e8a))
