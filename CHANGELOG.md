# Changelog

## [0.1.17](https://github.com/alltuner/vaultuner/compare/v0.1.16...v0.1.17) (2027-01-02)


### Miscellaneous Chores

* name All Tuner Labs, S.L. as the copyright holder ([#106](https://github.com/alltuner/vaultuner/issues/106)) ([542294b](https://github.com/alltuner/vaultuner/commit/542294b0e4b6e3dfa59b4514c23d46005409bf54))

## [0.1.16](https://github.com/alltuner/vaultuner/compare/v0.1.15...v0.1.16) (2026-12-29)


### Miscellaneous Chores

* **deps:** update actions/create-github-app-token action to v3.5.0 ([#97](https://github.com/alltuner/vaultuner/issues/97)) ([137d54f](https://github.com/alltuner/vaultuner/commit/137d54f3a372aaee1f82dd90d4bdd00802a948d8))
* **deps:** update dependency cryptography to v50 [security] ([#105](https://github.com/alltuner/vaultuner/issues/105)) ([2dbaf07](https://github.com/alltuner/vaultuner/commit/2dbaf079565cf581fa7449dc5f69a9a817344f20))
* **deps:** update dependency pydantic-settings to v2.14.2 [security] ([#103](https://github.com/alltuner/vaultuner/issues/103)) ([b9af23e](https://github.com/alltuner/vaultuner/commit/b9af23e56b4663be7525e0c0207327b4f5023cf8))
* **deps:** update dependency pygments to v2.20.0 [security] ([#104](https://github.com/alltuner/vaultuner/issues/104)) ([9bf9336](https://github.com/alltuner/vaultuner/commit/9bf933623c6dbcfe7d348e34511a2c433e1fdbc3))
* **deps:** update dependency pytest to v9.0.3 [security] ([#101](https://github.com/alltuner/vaultuner/issues/101)) ([384dba4](https://github.com/alltuner/vaultuner/commit/384dba42f894da1455633065ae81bece2e621d46))
* **deps:** update dependency python-dotenv to v1.2.2 [security] ([#102](https://github.com/alltuner/vaultuner/issues/102)) ([5284b88](https://github.com/alltuner/vaultuner/commit/5284b88620d4642833d70c268c439d3509ea18f6))
* **deps:** update dependency uv_build to &gt;=0.14.0,&lt;0.15.0 ([#96](https://github.com/alltuner/vaultuner/issues/96)) ([862c2f7](https://github.com/alltuner/vaultuner/commit/862c2f763eadd35946a76d62b0188c26535b6779))


### Documentation Updates

* open vaultuner 0.1.15 on the changelog page with a short text ([#94](https://github.com/alltuner/vaultuner/issues/94)) ([30e8bc6](https://github.com/alltuner/vaultuner/commit/30e8bc6982537407d1bc645c313d8394e807554c))


### CI/CD Changes

* run the macOS jobs on the project's own macOS VMs when they have capacity ([#99](https://github.com/alltuner/vaultuner/issues/99)) ([2c2c9a7](https://github.com/alltuner/vaultuner/commit/2c2c9a7817015de9341926e2fdffb1f9403eb35a))
* run the PR title check on pull_request, like the other tool repos ([#100](https://github.com/alltuner/vaultuner/issues/100)) ([3ed5944](https://github.com/alltuner/vaultuner/commit/3ed5944168fe5b3711f0e67bdaf03d7eb4fb4d25))
* run the tests on Python 3.11 and 3.15 for every pull request ([#93](https://github.com/alltuner/vaultuner/issues/93)) ([f952987](https://github.com/alltuner/vaultuner/commit/f952987e96fe3f137c8399c0f5c72f82a702e749))


### Build System

* deploy the site with cf instead of wrangler ([#98](https://github.com/alltuner/vaultuner/issues/98)) ([0162de7](https://github.com/alltuner/vaultuner/commit/0162de79058a20c073cc17fcbfe529e4c0e88ab0))

## [0.1.15](https://github.com/alltuner/vaultuner/compare/v0.1.14...v0.1.15) (2026-12-17)


### Bug Fixes

* delete the login state file when login fails ([#92](https://github.com/alltuner/vaultuner/issues/92)) ([4b00543](https://github.com/alltuner/vaultuner/commit/4b0054366a170bde979c5fec974dff1115b3a53a))
* log in on Python 3.11, and allow Python 3.15 ([#90](https://github.com/alltuner/vaultuner/issues/90)) ([6965ef0](https://github.com/alltuner/vaultuner/commit/6965ef01bfc496496fb2d2ad9ee1752477d00570))


### Miscellaneous Chores

* **deps:** update actions/checkout action to v7 ([#62](https://github.com/alltuner/vaultuner/issues/62)) ([1a2224b](https://github.com/alltuner/vaultuner/commit/1a2224be599ac12d711f609ac42a9f3c616afd56))
* **deps:** update astral-sh/setup-uv action to v10 ([#66](https://github.com/alltuner/vaultuner/issues/66)) ([49b2ff5](https://github.com/alltuner/vaultuner/commit/49b2ff59e46900b02f48c73c02e7a76325feccfb))
* **deps:** update dependency uv_build to &gt;=0.13.16,&lt;0.14.0 ([#70](https://github.com/alltuner/vaultuner/issues/70)) ([925398b](https://github.com/alltuner/vaultuner/commit/925398b2f4b8a9fc10b50405e74eef435365750c))
* **deps:** update python docker tag to v3.15 ([#91](https://github.com/alltuner/vaultuner/issues/91)) ([08347d0](https://github.com/alltuner/vaultuner/commit/08347d095a03b84d47efcd527acfaa4b841a6613))


### Documentation Updates

* keep the README logo readable on white pages in dark mode ([#88](https://github.com/alltuner/vaultuner/issues/88)) ([03420e7](https://github.com/alltuner/vaultuner/commit/03420e77c67a63da6a377a046630ca21b4486d31))
* use docs kit 0.5.3 ([#81](https://github.com/alltuner/vaultuner/issues/81)) ([b8ccf20](https://github.com/alltuner/vaultuner/commit/b8ccf20a1f2a1c19cc0bc6de24ca046c96708088))
* use docs kit 0.5.4 ([#83](https://github.com/alltuner/vaultuner/issues/83)) ([d56b8e5](https://github.com/alltuner/vaultuner/commit/d56b8e582f1639f651a8f2d492620da11ae3a87b))
* use docs kit 0.5.5 ([#84](https://github.com/alltuner/vaultuner/issues/84)) ([07648d1](https://github.com/alltuner/vaultuner/commit/07648d1d8c7c1b9a7e9db103b0706b8c0eb338e8))
* use docs kit 0.5.6 ([#85](https://github.com/alltuner/vaultuner/issues/85)) ([4478f8b](https://github.com/alltuner/vaultuner/commit/4478f8bad497bb1532c4573c31a207bf62071d09))
* use docs kit 0.5.7, with security headers ([#86](https://github.com/alltuner/vaultuner/issues/86)) ([4ab1205](https://github.com/alltuner/vaultuner/commit/4ab12059fdabbb7db27a9b22c1a3f7bc453293de))
* use docs kit 0.6.0, with the version line and a readable changelog ([#87](https://github.com/alltuner/vaultuner/issues/87)) ([0750878](https://github.com/alltuner/vaultuner/commit/075087824c4218847c65cec779739734bd9bdcd0))

## [0.1.14](https://github.com/alltuner/vaultuner/compare/v0.1.13...v0.1.14) (2026-12-14)


### Features

* **site:** publish through the fleet's registry instead of GitHub Pages ([#67](https://github.com/alltuner/vaultuner/issues/67)) ([3d21dcf](https://github.com/alltuner/vaultuner/commit/3d21dcfe82792141c74ae074a805ad437d790e62))


### Bug Fixes

* delete --permanent removes a soft-deleted secret by its original path ([#79](https://github.com/alltuner/vaultuner/issues/79)) ([bd36bbb](https://github.com/alltuner/vaultuner/commit/bd36bbb95ebd50f827b55081946bb3f4cba191b4))


### Miscellaneous Chores

* drop the GitHub Pages workflow ([#68](https://github.com/alltuner/vaultuner/issues/68)) ([fd63b5b](https://github.com/alltuner/vaultuner/commit/fd63b5bfb2279fdbf0c449206a5e098c2a69dbb6))
* make ruff check and ruff format pass ([#80](https://github.com/alltuner/vaultuner/issues/80)) ([958927b](https://github.com/alltuner/vaultuner/commit/958927bf78fe5d9e528e82a06244dbef059661a1))
* move development secrets from .env to fnox ([#73](https://github.com/alltuner/vaultuner/issues/73)) ([fe6cce5](https://github.com/alltuner/vaultuner/commit/fe6cce51a00cfae985a1d8de97e74fa5ca29cc16))
* remove the inert GitHub Pages CNAME ([#69](https://github.com/alltuner/vaultuner/issues/69)) ([354154f](https://github.com/alltuner/vaultuner/commit/354154fc97481dde250c8c43cf035d75ce027e59))


### Documentation Updates

* link the sponsor page by its trailing-slash URL ([#72](https://github.com/alltuner/vaultuner/issues/72)) ([8483a3c](https://github.com/alltuner/vaultuner/commit/8483a3ce94c723d4364686c429a46cac53a9cd22))
* rebuild the site on the All Tuner docs kit ([#77](https://github.com/alltuner/vaultuner/issues/77)) ([220608d](https://github.com/alltuner/vaultuner/commit/220608d019862c00543d90b24f9981ed3b4d8844))
* standardize README to alltuner brand structure ([#59](https://github.com/alltuner/vaultuner/issues/59)) ([f1e22eb](https://github.com/alltuner/vaultuner/commit/f1e22ebb13c5ee7554914c2bd14ac5845719e83b))
* use the carved vaultuner logo in the README header ([#76](https://github.com/alltuner/vaultuner/issues/76)) ([e944167](https://github.com/alltuner/vaultuner/commit/e944167024bcbb76184a2e38830390265083955c))


### CI/CD Changes

* build the docs with just site and deploy with Wrangler ([#74](https://github.com/alltuner/vaultuner/issues/74)) ([2695a61](https://github.com/alltuner/vaultuner/commit/2695a61cba924f3cf7381a8f5bf6b3ecebf68d21))
* run release-please with the release app token ([#75](https://github.com/alltuner/vaultuner/issues/75)) ([5b2ce2f](https://github.com/alltuner/vaultuner/commit/5b2ce2f00b5fadabe68bf41e90faa7620ebf3e38))

## [0.1.13](https://github.com/alltuner/vaultuner/compare/v0.1.12...v0.1.13) (2026-05-03)


### Features

* secret metadata via YAML frontmatter in notes ([#50](https://github.com/alltuner/vaultuner/issues/50)) ([6c28c8f](https://github.com/alltuner/vaultuner/commit/6c28c8fb5ef3f2c140d85302b1feb488c43efb53))
* support @org/repo scoped secret paths ([#51](https://github.com/alltuner/vaultuner/issues/51)) ([b3f3e8e](https://github.com/alltuner/vaultuner/commit/b3f3e8e09beafdd8d3605e718cc81fbe497758c7))


### Bug Fixes

* remove deprecated license classifier from pyproject.toml ([#48](https://github.com/alltuner/vaultuner/issues/48)) ([1c8fb39](https://github.com/alltuner/vaultuner/commit/1c8fb39a31add93442e4ad9cf1cec2dbc6ba3668))


### Miscellaneous Chores

* **deps:** update actions/upload-pages-artifact action to v5 ([#52](https://github.com/alltuner/vaultuner/issues/52)) ([9881332](https://github.com/alltuner/vaultuner/commit/98813329ea7568be91d21610b4680283f1b17661))
* **deps:** update astral-sh/setup-uv action to v8 ([#53](https://github.com/alltuner/vaultuner/issues/53)) ([f7a19c4](https://github.com/alltuner/vaultuner/commit/f7a19c4bc16196e29794c6fd17420460f16f1b52))
* **deps:** update googleapis/release-please-action action to v5 ([#55](https://github.com/alltuner/vaultuner/issues/55)) ([12ada0f](https://github.com/alltuner/vaultuner/commit/12ada0f85ad441ed0b7f8fa544c7672930a4b595))


### CI/CD Changes

* allow revert as a conventional PR title type ([#58](https://github.com/alltuner/vaultuner/issues/58)) ([0f2ecfe](https://github.com/alltuner/vaultuner/commit/0f2ecfe07e160033e205697333d7c3d7edc2e4df))
* validate PR titles as conventional commits ([#57](https://github.com/alltuner/vaultuner/issues/57)) ([c887ac8](https://github.com/alltuner/vaultuner/commit/c887ac8bfa2310efb10701285151ce29e20ba09f))

## [0.1.12](https://github.com/alltuner/vaultuner/compare/v0.1.11...v0.1.12) (2026-04-03)


### Features

* bump Python to 3.14 and bitwarden-sdk to 2.0.0 ([#45](https://github.com/alltuner/vaultuner/issues/45)) ([48a0115](https://github.com/alltuner/vaultuner/commit/48a0115cbb2e3aca7bf590c50a055eab0efb149b))


### Bug Fixes

* handle inaccessible keychain gracefully over SSH ([#46](https://github.com/alltuner/vaultuner/issues/46)) ([d6a2e0a](https://github.com/alltuner/vaultuner/commit/d6a2e0a75e19b2facc5c991badc8d30a782a5d40))

## [0.1.11](https://github.com/alltuner/vaultuner/compare/v0.1.10...v0.1.11) (2026-04-01)


### Features

* add Python 3.13 and 3.14 support ([#43](https://github.com/alltuner/vaultuner/issues/43)) ([e46a947](https://github.com/alltuner/vaultuner/commit/e46a9470b4a13aaa721ebc0d033050568c71f3f2))
* add secret generation command and set --generate flag ([#42](https://github.com/alltuner/vaultuner/issues/42)) ([998cae9](https://github.com/alltuner/vaultuner/commit/998cae935020b9eda1bbed249c55ad8b29309322))

## [0.1.10](https://github.com/alltuner/vaultuner/compare/v0.1.9...v0.1.10) (2026-04-01)


### Miscellaneous Chores

* **deps:** update actions/deploy-pages action to v5 ([#41](https://github.com/alltuner/vaultuner/issues/41)) ([9973dc8](https://github.com/alltuner/vaultuner/commit/9973dc84e87ecd999cc4cefc343115775dd56ec3))
* **deps:** update dependency uv_build to &gt;=0.11.2,&lt;0.12.0 ([#40](https://github.com/alltuner/vaultuner/issues/40)) ([9a16daa](https://github.com/alltuner/vaultuner/commit/9a16daa764a5d1c00256190cb9c27f82687d7398))


### Documentation Updates

* add support section and FUNDING.yml ([#37](https://github.com/alltuner/vaultuner/issues/37)) ([d455034](https://github.com/alltuner/vaultuner/commit/d455034da5e6fc40252868f578a6019cca3ed3bf))

## [0.1.9](https://github.com/alltuner/vaultuner/compare/v0.1.8...v0.1.9) (2026-02-06)


### Miscellaneous Chores

* **deps:** update dependency uv_build to &gt;=0.10.0,&lt;0.11.0 ([#34](https://github.com/alltuner/vaultuner/issues/34)) ([d8637e4](https://github.com/alltuner/vaultuner/commit/d8637e456718c0812df2ea4115a422e99d9515b1))


### Documentation Updates

* apply All Tuner Labs corporate MkDocs style ([#35](https://github.com/alltuner/vaultuner/issues/35)) ([e634af3](https://github.com/alltuner/vaultuner/commit/e634af300a218688b1e84f8ca456f4e3c81a8256))

## [0.1.8](https://github.com/alltuner/vaultuner/compare/v0.1.7...v0.1.8) (2026-02-04)


### Miscellaneous Chores

* **deps:** update actions/checkout action to v6 ([#30](https://github.com/alltuner/vaultuner/issues/30)) ([88f2170](https://github.com/alltuner/vaultuner/commit/88f21709566826128cb99cbc5bbab3119a9f1f90))
* **deps:** update astral-sh/setup-uv action to v7 ([#31](https://github.com/alltuner/vaultuner/issues/31)) ([92128d0](https://github.com/alltuner/vaultuner/commit/92128d003dcf47544e47b912bd1b064ce43e907d))


### Documentation Updates

* use custom domain vaultuner.alltuner.com ([#32](https://github.com/alltuner/vaultuner/issues/32)) ([b703bc7](https://github.com/alltuner/vaultuner/commit/b703bc77155fa988e1d0fc44941b77942fcda098))

## [0.1.7](https://github.com/alltuner/vaultuner/compare/v0.1.6...v0.1.7) (2026-02-04)


### Documentation Updates

* add --python 3.12 flag to install commands ([#28](https://github.com/alltuner/vaultuner/issues/28)) ([978d997](https://github.com/alltuner/vaultuner/commit/978d997cfd601e012b83dbe800e506a0e212b460))

## [0.1.6](https://github.com/alltuner/vaultuner/compare/v0.1.5...v0.1.6) (2026-02-04)


### Bug Fixes

* trigger PyPI publish from release-please outputs ([#26](https://github.com/alltuner/vaultuner/issues/26)) ([9ce8d5c](https://github.com/alltuner/vaultuner/commit/9ce8d5c8cb6a37aab1b5ad7155006ac408f8caf6))

## [0.1.5](https://github.com/alltuner/vaultuner/compare/v0.1.4...v0.1.5) (2026-02-04)


### Bug Fixes

* security review fixes and PyPI release setup ([#20](https://github.com/alltuner/vaultuner/issues/20)) ([d7bc294](https://github.com/alltuner/vaultuner/commit/d7bc2949d0ae4eb70b7044a76e846d18fa681773))


### Miscellaneous Chores

* **deps:** update actions/setup-python action to v6 ([#21](https://github.com/alltuner/vaultuner/issues/21)) ([206bd4e](https://github.com/alltuner/vaultuner/commit/206bd4e9dd44bbbae53d876e10fdca9ca32bf9cb))
* **deps:** update actions/upload-pages-artifact action to v4 ([#22](https://github.com/alltuner/vaultuner/issues/22)) ([595bcd9](https://github.com/alltuner/vaultuner/commit/595bcd9139199f5f1798b379c7e4c06844aad744))
* ignore Python version in Renovate ([#24](https://github.com/alltuner/vaultuner/issues/24)) ([36bd468](https://github.com/alltuner/vaultuner/commit/36bd4681a8a016f1f38b09c9f3f36f8ee0c65231))


### Documentation Updates

* add credits ([#25](https://github.com/alltuner/vaultuner/issues/25)) ([89223d4](https://github.com/alltuner/vaultuner/commit/89223d492bc2ab8dc46198120d4d47722812007e))

## [0.1.4](https://github.com/alltuner/vaultuner/compare/v0.1.3...v0.1.4) (2026-02-04)


### Bug Fixes

* check for darwin before using keyring ([#14](https://github.com/alltuner/vaultuner/issues/14)) ([56d79a4](https://github.com/alltuner/vaultuner/commit/56d79a48fa35b86ecb5cd91c7f60e52152881ec7))


### Miscellaneous Chores

* bump dev dependencies ([#17](https://github.com/alltuner/vaultuner/issues/17)) ([1eeae06](https://github.com/alltuner/vaultuner/commit/1eeae069f26e6ab59b7278b8345e32498bb6b5f8))
* **deps:** update actions/checkout action to v6 ([#19](https://github.com/alltuner/vaultuner/issues/19)) ([89b5987](https://github.com/alltuner/vaultuner/commit/89b598732c2a355ace9953f506974ab75bb054dd))


### Documentation Updates

* prepare for release with license, readme, and mkdocs ([#16](https://github.com/alltuner/vaultuner/issues/16)) ([bed5d27](https://github.com/alltuner/vaultuner/commit/bed5d27b9e58251a7ab133117098b0f246d1f751))

## [0.1.3](https://github.com/alltuner/vaultuner/compare/v0.1.2...v0.1.3) (2026-02-04)


### Code Refactoring

* batch import after collecting user choices ([#10](https://github.com/alltuner/vaultuner/issues/10)) ([ae28d25](https://github.com/alltuner/vaultuner/commit/ae28d25ac3ae4c9fefed917aa61be71fe12657f6))
* use single 'vaultuner' project for all secrets ([#12](https://github.com/alltuner/vaultuner/issues/12)) ([7a8cd32](https://github.com/alltuner/vaultuner/commit/7a8cd32be3f468fd2b8887ef8614a22b52e1d411))

## [0.1.2](https://github.com/alltuner/vaultuner/compare/v0.1.1...v0.1.2) (2026-02-04)


### Features

* add --version flag to CLI ([#9](https://github.com/alltuner/vaultuner/issues/9)) ([a0ba157](https://github.com/alltuner/vaultuner/commit/a0ba157d79977c1dd348442233010551223d4924))
* add import command to load secrets from .env file ([#7](https://github.com/alltuner/vaultuner/issues/7)) ([c58a0e6](https://github.com/alltuner/vaultuner/commit/c58a0e6926ecd0e14b37e986f897ec9850aa2a59))

## [0.1.1](https://github.com/alltuner/vaultuner/compare/v0.1.0...v0.1.1) (2026-02-04)


### CI/CD Changes

* add prek and pre-commit config ([#3](https://github.com/alltuner/vaultuner/issues/3)) ([d42ec4a](https://github.com/alltuner/vaultuner/commit/d42ec4a57fc5893d9deea18cf9032ef9a9af3593))
* add release-please and README ([8f2c3e4](https://github.com/alltuner/vaultuner/commit/8f2c3e4f8685b700935912263905c394e472585c))


### Tests

* add comprehensive test suite with pytest ([a58cdcc](https://github.com/alltuner/vaultuner/commit/a58cdcc61833c8c6315a7e520269a6c1739a5529))
