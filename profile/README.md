<h1 align=center>cykler-caelestia</h1>

<div align=center>

A desktop for Hyprland, built on [Caelestia](https://github.com/caelestia-dots) with the features we
wanted on top of it.

https://github.com/user-attachments/assets/83bc3015-1b8b-4b44-988c-f8a59c1dafeb

**[▶ Watch the full showcase](https://cykler.dev/projects/caelestia)**

![Shell stars](https://img.shields.io/github/stars/cykler-caelestia/shell?style=flat-square&labelColor=101418&color=9ccbfb&label=stars)
![Last commit](https://img.shields.io/github/last-commit/cykler-caelestia/shell?style=flat-square&labelColor=101418&color=9ccbfb)
![Release](https://img.shields.io/github/v/release/cykler-caelestia/shell?style=flat-square&labelColor=101418&color=9ccbfb)
[![Discord](https://img.shields.io/discord/1226845772159651880?style=flat-square&labelColor=101418&color=9ccbfb&logo=discord&logoColor=white&label=discord)](https://discord.gg/vYSmgeASsm)

</div>

## Install

On Arch Linux (and its derivatives) or Fedora 45+, running Hyprland:

```sh
curl -fsSL https://raw.githubusercontent.com/cykler-caelestia/dotfiles/main/bootstrap.sh | bash -s -- --with keybinds
```

It asks its questions first, then builds the shell, installs the CLI and puts the dotfiles in place
on its own. See the [dotfiles](https://github.com/cykler-caelestia/dotfiles#installation) for every
option.

## Repositories

| Repo | What it is |
|---|---|
| [**shell**](https://github.com/cykler-caelestia/shell) | The shell: bar, notch, launcher, dashboard, lock screen, desktop widgets and the Nexus settings app, on [Quickshell](https://quickshell.org) |
| [**dotfiles**](https://github.com/cykler-caelestia/dotfiles) | Everything around it in one install: the installer, the Hyprland config with a key for every shell feature, and themes for other apps that follow the shell's colours |
| [**cli**](https://github.com/cykler-caelestia/cli) | The `caelestia` command, which sets colour schemes and wallpapers and installs and updates the dotfiles |
| [**lib**](https://github.com/cykler-caelestia/lib) | The C++ library the shell and the CLI are built on: config, colour schemes, wallpapers, screenshots and recording |
| [**plugins**](https://github.com/cykler-caelestia/plugins) | Add-ons that live outside the shell, starting with an SDDM login screen in your colours |

Each repo can be worked on on its own. Issues and pull requests go to the repo they are about; if you
are not sure which, open it on the [shell](https://github.com/cykler-caelestia/shell/issues).

## Upstream status

How each repo stands against the [Caelestia](https://github.com/caelestia-dots) repo it follows. Behind
means upstream has commits we have not merged yet.

<!-- upstream-status:start -->
| Repo | Follows | Status |
|---|---|---|
| [**shell**](https://github.com/cykler-caelestia/shell) | [caelestia-dots/shell](https://github.com/caelestia-dots/shell) | ✅ Up to date (1764 ahead) |
| [**cli**](https://github.com/cykler-caelestia/cli) | [caelestia-dots/cli](https://github.com/caelestia-dots/cli) | ✅ Up to date (3 ahead) |
| [**lib**](https://github.com/cykler-caelestia/lib) | [caelestia-dots/lib](https://github.com/caelestia-dots/lib) | ✅ Up to date (1 ahead) |
| [**dotfiles**](https://github.com/cykler-caelestia/dotfiles) | [caelestia-dots/caelestia](https://github.com/caelestia-dots/caelestia) | ✅ Up to date (112 ahead) |
| [**plugins**](https://github.com/cykler-caelestia/plugins) | - | Our own, nothing to follow |

<sub>Checked daily. Last change 21 December 2026, 12:06 UTC.</sub>
<!-- upstream-status:end -->

## Showcase

<table>
  <tr>
    <td width="25%"><img src="https://raw.githubusercontent.com/cykler-caelestia/shell/main/docs/screenshots/desktop-widgets.webp" alt="Desktop widgets"></td>
    <td width="25%"><img src="https://raw.githubusercontent.com/cykler-caelestia/shell/main/docs/screenshots/overview.webp" alt="Window overview"></td>
    <td width="25%"><img src="https://raw.githubusercontent.com/cykler-caelestia/shell/main/docs/screenshots/media-equalizer.webp" alt="Music and equalizer"></td>
    <td width="25%"><img src="https://raw.githubusercontent.com/cykler-caelestia/shell/main/docs/screenshots/settings-audio.webp" alt="Settings and audio"></td>
  </tr>
</table>

The [shell's README](https://github.com/cykler-caelestia/shell#readme) lists every
feature, most with a short demo.

## Credits

Built on [Caelestia](https://github.com/caelestia-dots) by [@soramanew](https://github.com/soramanew)
and its contributors: the shell, the CLI and the dotfiles here all started as theirs. Developed with
[@imnuclr](https://github.com/imnuclr). Everyone else whose work is in here is credited in the
[shell's README](https://github.com/cykler-caelestia/shell#credits).
