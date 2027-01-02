# Changelog

## [0.18.3](https://github.com/jpe-ansible/ansible-productivity/compare/v0.18.2...v0.18.3) (2027-01-02)


### Performance

* **site:** read no secrets in a baseline-only run ([#72](https://github.com/jpe-ansible/ansible-productivity/issues/72)) ([cc875d4](https://github.com/jpe-ansible/ansible-productivity/commit/cc875d41db3800ccaad9de4cd36587ec47dde9bf))

## [0.18.2](https://github.com/jpe-ansible/ansible-productivity/compare/v0.18.1...v0.18.2) (2027-01-02)


### Performance

* **deps:** pin community.proxmox by commit ([#70](https://github.com/jpe-ansible/ansible-productivity/issues/70)) ([c7af677](https://github.com/jpe-ansible/ansible-productivity/commit/c7af677cf633c772c291ef26accd5576c72e55bf))

## [0.18.1](https://github.com/jpe-ansible/ansible-productivity/compare/v0.18.0...v0.18.1) (2027-01-02)


### Bug Fixes

* **deps:** update the youtrack collection to v0.16.3 ([#67](https://github.com/jpe-ansible/ansible-productivity/issues/67)) ([9c1ace7](https://github.com/jpe-ansible/ansible-productivity/commit/9c1ace714e33cd4b4e43c9b7f5156eb73de3c81c))

## [0.18.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.17.1...v0.18.0) (2027-01-02)


### Features

* **zammad:** let the ticket clerk work in the Media group ([#65](https://github.com/jpe-ansible/ansible-productivity/issues/65)) ([6e86005](https://github.com/jpe-ansible/ansible-productivity/commit/6e860057068201ccfa07fde0cd2c3c9ccc4d56c4))

## [0.17.1](https://github.com/jpe-ansible/ansible-productivity/compare/v0.17.0...v0.17.1) (2027-01-02)


### Bug Fixes

* **nautobot:** require the publisher token in the play that publishes ([#62](https://github.com/jpe-ansible/ansible-productivity/issues/62)) ([6bf7f4b](https://github.com/jpe-ansible/ansible-productivity/commit/6bf7f4b844c7e00ea72a2abe10d63210ae487294))

## [0.17.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.16.1...v0.17.0) (2027-01-02)


### Features

* **youtrack:** give the clerk account a role per named project ([#38](https://github.com/jpe-ansible/ansible-productivity/issues/38)) ([1101701](https://github.com/jpe-ansible/ansible-productivity/commit/110170128e2df51f2feca6659a6215f91f0b5f0d))

## [0.16.1](https://github.com/jpe-ansible/ansible-productivity/compare/v0.16.0...v0.16.1) (2026-12-30)


### Bug Fixes

* **homarr:** pin the digest of the 2.x build archive ([#57](https://github.com/jpe-ansible/ansible-productivity/issues/57)) ([c5f2e4d](https://github.com/jpe-ansible/ansible-productivity/commit/c5f2e4d9ae41454dad5101a9867a96d6a8935071))

## [0.16.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.15.0...v0.16.0) (2026-12-29)


### Features

* **homarr:** add the play and values for both Homarr dashboards ([#52](https://github.com/jpe-ansible/ansible-productivity/issues/52)) ([3e52ed2](https://github.com/jpe-ansible/ansible-productivity/commit/3e52ed28f4b83447db10e46f044f2d5e98baecc2))

## [0.15.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.14.0...v0.15.0) (2026-12-29)


### Features

* upgrade the packages of our guests with their own playbook ([#50](https://github.com/jpe-ansible/ansible-productivity/issues/50)) ([967bc64](https://github.com/jpe-ansible/ansible-productivity/commit/967bc647ca2cc692f501b05db3cbb21ca38185bc))

## [0.14.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.13.0...v0.14.0) (2026-12-28)


### Features

* **nautobot:** remove the inventory export playbook and its settings ([#48](https://github.com/jpe-ansible/ansible-productivity/issues/48)) ([da7ae86](https://github.com/jpe-ansible/ansible-productivity/commit/da7ae86c0ce7393489013aeb7ae8431a3e0340cb))

## [0.13.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.12.1...v0.13.0) (2026-12-27)


### Features

* **nautobot:** run the Nautobot and Homebox flows from here ([#46](https://github.com/jpe-ansible/ansible-productivity/issues/46)) ([17b0214](https://github.com/jpe-ansible/ansible-productivity/commit/17b0214990174d6a661a6e8f3461561e12c98bab))

## [0.12.1](https://github.com/jpe-ansible/ansible-productivity/compare/v0.12.0...v0.12.1) (2026-12-26)


### Bug Fixes

* **deps:** take every collection from its source repository ([#43](https://github.com/jpe-ansible/ansible-productivity/issues/43)) ([fde630d](https://github.com/jpe-ansible/ansible-productivity/commit/fde630d0edab3c245e4717461fdd140b07c166cb))

## [0.12.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.11.0...v0.12.0) (2026-12-26)


### Features

* **vikunja:** turn on the work loop account ([#41](https://github.com/jpe-ansible/ansible-productivity/issues/41)) ([6e37707](https://github.com/jpe-ansible/ansible-productivity/commit/6e3770784f72f7d379c039ed6e4a3c401d5bb2f3))
* **vikunja:** turn on the work loop's own account ([6e37707](https://github.com/jpe-ansible/ansible-productivity/commit/6e3770784f72f7d379c039ed6e4a3c401d5bb2f3))

## [0.11.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.10.0...v0.11.0) (2026-12-26)


### Features

* **homebox:** deploy Homebox from this repository ([#39](https://github.com/jpe-ansible/ansible-productivity/issues/39)) ([f34a807](https://github.com/jpe-ansible/ansible-productivity/commit/f34a80791079c7625f42f8d6cfd4be6451f6349e))

## [0.10.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.9.0...v0.10.0) (2026-12-25)


### Features

* **vikunja:** turn on one board per Hermes agent ([#36](https://github.com/jpe-ansible/ansible-productivity/issues/36)) ([fba8080](https://github.com/jpe-ansible/ansible-productivity/commit/fba8080bfb65ccf0233b9e6ea8fdd9f66030faeb))

## [0.9.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.8.1...v0.9.0) (2026-12-25)


### Features

* **leantime:** deploy Leantime from this repository ([78e9a14](https://github.com/jpe-ansible/ansible-productivity/commit/78e9a147f3f1b0d5cc1395782c80e2e7d39ab70e))
* **leantime:** deploy Leantime from this repository ([#34](https://github.com/jpe-ansible/ansible-productivity/issues/34)) ([1e55fae](https://github.com/jpe-ansible/ansible-productivity/commit/1e55fae4f47f9e61b8cf78e416b5877493ac35b8))

## [0.8.1](https://github.com/jpe-ansible/ansible-productivity/compare/v0.8.0...v0.8.1) (2026-12-25)


### Bug Fixes

* check our values for YouTrack, Vikunja and Zammad here ([#31](https://github.com/jpe-ansible/ansible-productivity/issues/31)) ([1a41c6f](https://github.com/jpe-ansible/ansible-productivity/commit/1a41c6f4e2ce0f813b314cc2b597579c67d8bb84))

## [0.8.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.7.0...v0.8.0) (2026-12-24)


### Features

* **zammad:** name the groups in which the ticket clerk works ([#29](https://github.com/jpe-ansible/ansible-productivity/issues/29)) ([4ccb941](https://github.com/jpe-ansible/ansible-productivity/commit/4ccb9418a994b617c9098555f057296abe715fb2))


### Bug Fixes

* name the host of the central sign-in ([#26](https://github.com/jpe-ansible/ansible-productivity/issues/26)) ([708a3e1](https://github.com/jpe-ansible/ansible-productivity/commit/708a3e1ce9582caeec7260172906b69765c03b3e))

## [0.7.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.6.1...v0.7.0) (2026-12-24)


### Features

* **zammad:** let the ticket clerk read the Media group ([#27](https://github.com/jpe-ansible/ansible-productivity/issues/27)) ([c9f8baf](https://github.com/jpe-ansible/ansible-productivity/commit/c9f8baf326bbe84f1b802f33337779dba8469a37))

## [0.6.1](https://github.com/jpe-ansible/ansible-productivity/compare/v0.6.0...v0.6.1) (2026-12-24)


### Bug Fixes

* **ansible:** print the time of each task and bound a hanging one ([#24](https://github.com/jpe-ansible/ansible-productivity/issues/24)) ([0bb910a](https://github.com/jpe-ansible/ansible-productivity/commit/0bb910abc2381e4dc1e2a0a0bb5610282606711d))

## [0.6.0](https://github.com/jpe-ansible/ansible-productivity/compare/v0.5.2...v0.6.0) (2026-12-24)


### Features

* **productivity:** deploy Vikunja, Zammad, Nautobot and YouTrack ([#22](https://github.com/jpe-ansible/ansible-productivity/issues/22)) ([e37fd58](https://github.com/jpe-ansible/ansible-productivity/commit/e37fd58c9af4d63ab8ed452b0852c01da3f25360))

## [0.5.2](https://github.com/jpe-ansible/ansible-productivity-apps/compare/v0.5.1...v0.5.2) (2026-12-12)


### Bug Fixes

* **ci:** run the merge gate on every result ([#17](https://github.com/jpe-ansible/ansible-productivity-apps/issues/17)) ([06dd51c](https://github.com/jpe-ansible/ansible-productivity-apps/commit/06dd51c0d874a339d807d0296fb718ebb2643fb0))

## [0.5.1](https://github.com/jpe-ansible/ansible-productivity-apps/compare/v0.5.0...v0.5.1) (2026-12-05)


### Bug Fixes

* track the shared Ansible collection at head ([#14](https://github.com/jpe-ansible/ansible-productivity-apps/issues/14)) ([3254426](https://github.com/jpe-ansible/ansible-productivity-apps/commit/32544269c59a3c67a076b684e40b23651575da98))

## [0.5.0](https://github.com/jpe-ansible/ansible-productivity-apps/compare/v0.4.0...v0.5.0) (2026-11-15)


### Features

* pass the version, owned, build and user bundles to the bundles role ([#8](https://github.com/jpe-ansible/ansible-productivity-apps/issues/8)) ([f8a8854](https://github.com/jpe-ansible/ansible-productivity-apps/commit/f8a88548b3fd2b9c388dad964725ff15bc61f55d))

## [0.4.0](https://github.com/jpe-ansible/ansible-productivity-apps/compare/v0.3.0...v0.4.0) (2026-11-15)


### Features

* mint and delete a temporary token in the YouTrack playbook ([#5](https://github.com/jpe-ansible/ansible-productivity-apps/issues/5)) ([16d4de3](https://github.com/jpe-ansible/ansible-productivity-apps/commit/16d4de3bfd9079e35f60143f4cf3e889a5c1419e))

## [0.3.0](https://github.com/jpe-ansible/ansible-productivity-apps/compare/v0.2.0...v0.3.0) (2026-11-14)


### Features

* add the YouTrack configuration export playbook ([#3](https://github.com/jpe-ansible/ansible-productivity-apps/issues/3)) ([4512615](https://github.com/jpe-ansible/ansible-productivity-apps/commit/4512615ec052c40f40c23feec10743de81f9475d))

## [0.2.0](https://github.com/jpe-ansible/ansible-productivity-apps/compare/v0.1.0...v0.2.0) (2026-11-14)


### Features

* add the YouTrack playbook and the repository setup ([#1](https://github.com/jpe-ansible/ansible-productivity-apps/issues/1)) ([07b74e0](https://github.com/jpe-ansible/ansible-productivity-apps/commit/07b74e0b09c3ca3b54cd8b19cc8483ca5e1a5fb9))
