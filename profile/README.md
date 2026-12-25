<h1 align=center>novae</h1>

<div align=center>

Novae is a desktop for Hyprland, built as a fork of [Caelestia](https://github.com/caelestia-dots) with the features we
wanted on top of it.

https://github.com/user-attachments/assets/83bc3015-1b8b-4b44-988c-f8a59c1dafeb

**[▶ Watch the full showcase](https://cykler.dev/projects/caelestia)**

![Shell stars](https://img.shields.io/github/stars/novae-dots/shell?style=flat-square&labelColor=101418&color=9ccbfb&label=stars)
![Last commit](https://img.shields.io/github/last-commit/novae-dots/shell?style=flat-square&labelColor=101418&color=9ccbfb)
![Release](https://img.shields.io/github/v/release/novae-dots/shell?style=flat-square&labelColor=101418&color=9ccbfb)
[![Discord](https://img.shields.io/discord/1226845772159651880?style=flat-square&labelColor=101418&color=9ccbfb&logo=discord&logoColor=white&label=discord)](https://discord.gg/vYSmgeASsm)

</div>

## Install

On Arch Linux (and its derivatives) or Fedora 45+, running Hyprland:

```sh
curl -fsSL https://raw.githubusercontent.com/novae-dots/dotfiles/main/bootstrap.sh | bash -s -- --with keybinds
```

It asks its questions first, then builds the shell, installs the CLI and puts the dotfiles in place
on its own. See the [dotfiles](https://github.com/novae-dots/dotfiles#installation) for every
option.

## Repositories

| Repo | What it is |
|---|---|
| [**shell**](https://github.com/novae-dots/shell) | The shell: bar, notch, launcher, dashboard, lock screen, desktop widgets and the Nexus settings app, on [Quickshell](https://quickshell.org) |
| [**dotfiles**](https://github.com/novae-dots/dotfiles) | Everything around it in one install: the installer, the Hyprland config with a key for every shell feature, and themes for other apps that follow the shell's colours |
| [**cli**](https://github.com/novae-dots/cli) | The `caelestia` command, which sets colour schemes and wallpapers and installs and updates the dotfiles |
| [**lib**](https://github.com/novae-dots/lib) | The C++ library the shell and the CLI are built on: config, colour schemes, wallpapers, screenshots and recording |
| [**plugins**](https://github.com/novae-dots/plugins) | Add-ons that live outside the shell, starting with an SDDM login screen in your colours |

## Upstream status

<!-- upstream-status:start -->
| Repo | Follows | Status | Checks |
|---|---|---|---|
| [**shell**](https://github.com/novae-dots/shell) | [caelestia-dots/shell](https://github.com/caelestia-dots/shell) | ✅ Up to date (1833 ahead) | [✅ Passing](https://github.com/novae-dots/shell/actions) |
| [**cli**](https://github.com/novae-dots/cli) | [caelestia-dots/cli](https://github.com/caelestia-dots/cli) | ✅ Up to date (7 ahead) | [✅ Passing](https://github.com/novae-dots/cli/actions) |
| [**lib**](https://github.com/novae-dots/lib) | [caelestia-dots/lib](https://github.com/caelestia-dots/lib) | ✅ Up to date (6 ahead) | [✅ Passing](https://github.com/novae-dots/lib/actions) |
| [**dotfiles**](https://github.com/novae-dots/dotfiles) | [caelestia-dots/caelestia](https://github.com/caelestia-dots/caelestia) | ✅ Up to date (125 ahead) | No checks |
| [**plugins**](https://github.com/novae-dots/plugins) | - | Our own, nothing to follow | [✅ Passing](https://github.com/novae-dots/plugins/actions) |

<sub>Checked hourly. Last change 25 December 2026, 10:38 UTC.</sub>
<!-- upstream-status:end -->

## Showcase

<table>
  <tr>
    <td width="25%"><img src="https://raw.githubusercontent.com/novae-dots/shell/main/docs/screenshots/desktop-widgets.webp" alt="Desktop widgets"></td>
    <td width="25%"><img src="https://raw.githubusercontent.com/novae-dots/shell/main/docs/screenshots/overview.webp" alt="Window overview"></td>
    <td width="25%"><img src="https://raw.githubusercontent.com/novae-dots/shell/main/docs/screenshots/media-equalizer.webp" alt="Music and equalizer"></td>
    <td width="25%"><img src="https://raw.githubusercontent.com/novae-dots/shell/main/docs/screenshots/settings-audio.webp" alt="Settings and audio"></td>
  </tr>
</table>

The [shell's README](https://github.com/novae-dots/shell#readme) lists every
feature, most with a short demo.

## Credits

Built on [Caelestia](https://github.com/caelestia-dots) by [@soramanew](https://github.com/soramanew)
and its contributors: the shell, the CLI and the dotfiles here all started as theirs. Developed with
[@imnuclr](https://github.com/imnuclr). Everyone else whose work is in here is credited in the
[shell's README](https://github.com/novae-dots/shell#credits).
