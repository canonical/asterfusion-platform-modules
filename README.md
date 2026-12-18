# platform-modules-asterfusion-ac5x

Kernel modules, device trees, and userspace platform support for Asterfusion AC5X switches (CX204Y-48GT-M-S and CX204Y-24GT-M-S), built for Ubuntu `linux-sonic` and published to [`ppa:tor-networking-team/nos`](https://launchpad.net/~tor-networking-team/+archive/ubuntu/nos) for both Ubuntu NOS and Ubuntu-SONiC.

## Contents

- `mvcpss/` — Marvell CPSS kernel module (`mvcpss.ko`), sourced from [`Marvell-switching/mrvl-prestera`](https://github.com/Marvell-switching/mrvl-prestera) (`drivers/generic` @ `5607a8b`) under the GPL-2 license option.
- `x204y-cpld/` — Unified Asterfusion CX204Y-48GT/24GT CPLD I2C hwmon driver (`x204y-cpld.ko`, parameter `ports=48|24`, standard Linux hwmon `temp1` and `fan1..3` attributes plus `X204Y_*` sysfs groups), ported to Linux 7.0.
- `dts/` — Vendored Linux 7.0 AC5/AC5X `.dtsi` headers and the `ac5-98dx35xx-asterfusion-cx204y-48gt.dts` board device tree (shared by 48GT and 24GT).
- `cx204y/`, `cx204y-init` — Unified board initialization script (`/usr/sbin/cx204y-init`, auto-detecting 48GT/24GT from ONIE EEPROM `7-0050/eeprom` with optional `/etc/default/cx204y` override), systemd unit (`cx204y-platform-init.service`), and `sonic_platform` Python API package.
- `debian/` — Debian `3.0 (native)` multi-binary packaging producing three `arm64` packages:
  - `asterfusion-ac5x-modules-7.0.0-1002-sonic`
  - `asterfusion-ac5x-dtb`
  - `platform-modules-asterfusion-cx204y`

## Release Workflow

This repository is mirrored to Launchpad via Code Import (`lp:~tor-networking-team/platform-modules-asterfusion-ac5x/+git/main`) and built into `ppa:tor-networking-team/nos` on demand via the Launchpad recipe (`build_daily = False`, version template `{debversion}`).

1. Update sources/packaging and bump `debian/changelog`. Launchpad recipes append `~ubuntu26.04.1` for Resolute (`2.0.0` produces `2.0.0~ubuntu26.04.1`).
2. Merge via pull request on `main`.
3. Trigger Code Import sync and the Launchpad recipe build.

When `linux-sonic` bumps its kernel ABI (e.g., `7.0.0-1002-sonic` -> `7.0.0-1003-sonic`), update `KVER` in `debian/rules`, package names/dependencies in `debian/control`, and rename `debian/asterfusion-ac5x-modules-*.{postinst,postrm}`.
