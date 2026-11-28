# coba

Four terminal and editor themes, inspired by Le Corbusier's *Polychromie
Architecturale* and taken somewhere of my own.

Two pairs, each a light scheme and a dark one that follow the macOS appearance
switch together. **coba wax** and **coba pine** are the warm pair, a blush
ground and a deep green. **coba dawn** and **coba dusk** are the cool pair, on
a slate axis.

**The warm pair**

![coba wax](assets/coba-wax.svg)

![coba pine](assets/coba-pine.svg)

**The cool pair**

![coba dawn](assets/coba-dawn.svg)

![coba dusk](assets/coba-dusk.svg)

<img src="https://images.adsttc.com/media/images/64ad/c59a/cb9c/4677/ee72/9aff/large_jpg/teoria-de-cores-de-le-corbusier-explorando-o-papel-da-cor-na-arquitetura_2.jpg?1689109922" alt="Unité d'Habitation, Marseille" width="100%">

<sup>Unité d'Habitation, Marseille. Photo © Laurian Ghinitoiu, via
[ArchDaily](https://www.archdaily.com/1003880/le-corbusiers-color-theory-embracing-polychromy-in-architecture).</sup>

## Install

```sh
brew install zsh-autosuggestions zsh-syntax-highlighting
./install.sh
```

Close iTerm2 first: it rewrites its plist on exit and would undo the margins.

Installs two dynamic profiles, each following the macOS light/dark switch on
its own. `coba` is the warm pair, wax by day and pine by night; `coba cool` is
dawn and dusk. Both inherit everything else from your `Default` profile.

**VS Code**

```sh
ln -s "$PWD/vscode" ~/.vscode/extensions/cyra.coba-1.1.0
```

The directory name must match `publisher.name-version` from
`vscode/package.json`. Bump both together when reinstalling: VS Code records
uninstalled folder names in `.obsolete` and never loads that name again.

Restart VS Code, then Cmd+K Cmd+T and pick **coba wax**, **coba pine**,
**coba dawn** or **coba dusk**. Cursor uses `~/.cursor/extensions/` instead.

**OpenCode**

```sh
mkdir -p ~/.config/opencode/themes
cp opencode/*.json ~/.config/opencode/themes/
```

Run `/theme` and pick **coba** for wax/pine or **coba-cool** for dawn/dusk.
Each follows the light/dark mode OpenCode detects from the terminal.

**Pi**

Add the generated theme directory to `~/.pi/agent/settings.json`:

```json
{
  "themes": ["/path/to/coba/pi"],
  "theme": "coba-wax/coba-pine"
}
```

Use `coba-dawn/coba-dusk` for the cool pair. Restart Pi or run `/reload`
after rebuilding the themes.

**Glow**

```sh
./glow/coba-glow README.md
```

On macOS, `coba-glow` reads the system appearance on each launch and uses Wax
in light mode or Pine in dark mode. To use it as your regular `glow` command,
add this alias to `~/.zshrc` from the repository root:

```sh
printf 'alias glow=%q\n' "$PWD/glow/coba-glow" >> ~/.zshrc
```

Open a new shell to pick up the alias. Pass `-s` to override the selection for
one invocation:

```sh
./glow/coba-glow -s ./glow/coba-dusk.json README.md
```

Pick `coba-wax.json`, `coba-pine.json`, `coba-dawn.json` or `coba-dusk.json`.
To set a fixed default for Glow itself, run `glow config` and set `style:` to
the absolute path of the JSON file.

Glow's `style: auto` only switches between its built-in light and dark styles.
[Automatic switching between custom styles](https://github.com/charmbracelet/glow/issues/1007)
is an open feature request.

**Micro**

```sh
mkdir -p ~/.config/micro/colorschemes
cp micro/colorschemes/*.micro ~/.config/micro/colorschemes/
cp micro/settings.json ~/.config/micro/settings.json
micro -plugin install filemanager
patch -N ~/.config/micro/plug/filemanager/filemanager.lua < micro/filemanager.patch
```

The default `coba` scheme uses ANSI colours, so it follows the active Coba
terminal profile. Fixed `coba-wax`, `coba-pine`, `coba-dawn` and `coba-dusk`
variants are also included. The file tree opens automatically; run `tree` from
Micro's command bar to toggle it. The small patch fixes the plugin's Micro 2.0
mouse callback and removes its heavy horizontal rule.

**Octarine**

```sh
./install-octarine.py
```

Quit Octarine first: it rewrites `themes.json` from memory and would drop the
merge. Merges all four into `<workspace>/.octarine/themes.json`. Existing
themes are kept, and one matching a coba name is refreshed in place rather than
duplicated, so the active-theme setting still resolves.

The `octarine/*.css` files are the same palettes as variable blocks, for
Settings > Theme Creator > Paste from Clipboard.

Octarine themes are colour only: fonts are workspace settings, and code blocks
are pinned to shiki's own themes.

**Obsidian with Velocity**

Select the original Velocity theme in Obsidian. Copy the
[Coba palette snippet](obsidian/snippets/coba-velocity-palettes.css) into your
vault's `.obsidian/snippets/` folder and enable it under **Settings → Appearance
→ CSS snippets**.

The snippet uses **coba dawn** in Light mode and **coba dusk** in Dark mode by
default. With the [Style Settings plugin](https://community.obsidian.md/plugins/obsidian-style-settings)
enabled, open **Coba palettes for Velocity** to choose a palette for each mode.

| Obsidian mode | Default | Alternate |
| --- | --- | --- |
| Light | coba dawn | coba wax |
| Dark | coba dusk | coba pine |

In Velocity's own Quick Settings, use **Velocity Silver** in Light mode and
**Velocity Gray** in Dark mode as the base paint jobs. To return to Velocity's
own colors, select **Use Velocity paint job** for that mode. Disable the
snippet when switching to another Obsidian theme. Verified with Velocity 2.2.1.

**zsh**

```sh
echo '[[ ! -r "$PWD/zsh/coba.zsh" ]] || source "$PWD/zsh/coba.zsh"' >> ~/.zshrc
```

Must be the last thing `.zshrc` sources: zsh-syntax-highlighting wraps the ZLE
widgets and anything loaded after it goes unhighlighted. The styles use ANSI
indices rather than hex, so the highlighting follows the light/dark switch too.

It also repoints [Pure](https://github.com/sindresorhus/pure), if you use it.
Pure hardcodes five slots to xterm-256 indices that no terminal palette can
reach, and two of them land badly: 242 is 2.6:1 on pine, its dirty marker 1.5:1
on wax. Loading after `prompt pure` is fine, Pure re-reads zstyles each prompt.

**tmux**

```sh
echo 'source-file "$PWD/tmux/coba.tmux.conf"' >> ~/.tmux.conf
```

Status line, window/pane highlighting and active-pane borders. Colours are
ANSI indices, not hex, so it follows whichever coba profile iTerm has active
and needs no per-variant edit.

## Notes

**Padding** is app-wide in iTerm, not per-profile, so `install.sh` writes
`SideMargins` and `TopBottomMargins` directly. Change the numbers there and
re-run it.

**Fonts** are not set by the profile: it inherits whatever your `Default`
profile already uses.

**Contrast** is checked before anything is written: foreground, comments and
ANSI 1-6 at 4.5:1 against the ground, everything else at 3:1, and slots that
mean different things held apart in dE so none of them read as one colour.
`ansi0` is exempt, as the shadow slot. `build.py --strict` exits non-zero if
anything slips, and CI runs it on every push.

Every measured figure is in [CONTRAST.md](CONTRAST.md), regenerated with the
themes so it cannot drift from what is enforced.

## Rebuilding

`build.py` holds all four palettes and generates everything else. Edit the
`WAX`, `PINE`, `DAWN` or `DUSK` dicts, then:

```sh
python3 build.py
```

Writes `iterm/`, `vscode/themes/`, `micro/colorschemes/`, `opencode/`, `glow/`, `octarine/`, `obsidian/snippets/`, `assets/`,
`palette.json` and `CONTRAST.md`. No dependencies. `python3 test_build.py`
checks the colour maths that the gate relies on.

## Credits

Le Corbusier's colours are administered by
[Les Couleurs Suisse AG](https://www.lescouleurs.ch/the-colour-system); hex
values from [this gist](https://gist.github.com/oelna/743be12076895e2c2d662c631f34ec97).

MIT, see [LICENSE](LICENSE).
