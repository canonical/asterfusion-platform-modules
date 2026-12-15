# asterfusion-platform-modules

Out-of-tree Linux kernel modules for Asterfusion switch platforms, built for Ubuntu `linux-sonic` and published to [`ppa:tor-networking-team/nos`](https://launchpad.net/~tor-networking-team/+archive/ubuntu/nos).

## Contents

- `mvcpss/` — Marvell CPSS kernel module (`mvcpss.ko`), sourced from [`Marvell-switching/mrvl-prestera`](https://github.com/Marvell-switching/mrvl-prestera) (`drivers/generic` @ `5607a8b`) under the GPL-2 license option.
- `x204y-48gt/` — Asterfusion CX204Y-48GT CPLD I2C hwmon driver (`x204y-48gt.ko`), ported to Linux 7.0.
- `x204y-24gt/` — Asterfusion CX204Y-24GT CPLD I2C hwmon driver (`x204y-24gt.ko`), ported to Linux 7.0.
- `debian/` — Debian `3.0 (native)` packaging (source package: `asterfusion-cx204y-modules`, binary package: `asterfusion-cx204y-modules-7.0.0-1002-sonic` for `arm64`).

## Release Workflow

This repository is mirrored to Launchpad via Code Import (`lp:~tor-networking-team/asterfusion-platform-modules/+git/main`) and built into `ppa:tor-networking-team/nos` on demand via the `~tor-networking-team/+recipe/asterfusion-cx204y-modules-resolute` recipe (`build_daily = False`, version template `{debversion}`).

1. Update sources/packaging and bump `debian/changelog`. Note that Launchpad recipes append `~ubuntu26.04.1` for Resolute (`1.0.4` produces `1.0.4~ubuntu26.04.1`).
2. Merge via pull request on `main`.
3. Wait for Launchpad Code Import to sync, then trigger a build on the Launchpad recipe.

When `linux-sonic` bumps its kernel ABI (e.g., `7.0.0-1002-sonic` → `7.0.0-1003-sonic`), update `KVER` in `debian/rules`, package names/dependencies in `debian/control`, and rename `debian/asterfusion-cx204y-modules-*.{postinst,postrm}`.
