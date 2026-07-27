# Ef Elea Light for VS Code

A light Visual Studio Code theme based on Protesilaos Stavrou's
[`ef-elea-light`](https://protesilaos.com/emacs/ef-themes) Emacs theme.

The theme carries the original palette across:

- editor syntax and semantic highlighting;
- the workbench, sidebars, panels, tabs, and status bar;
- diagnostics, search results, selections, and diffs;
- the integrated terminal's 16 ANSI colors.

## Local installation

Clone this repository into your VS Code extensions directory:

```sh
git clone https://github.com/simoneSantoni/ef-elea-light-vscode.git \
  ~/.vscode/extensions/local.ef-elea-light-1.0.0
```

Restart VS Code, open **Preferences: Color Theme**, and select
**Ef Elea Light**.

## Development

The complete theme is in
[`themes/ef-elea-light-color-theme.json`](themes/ef-elea-light-color-theme.json).
After changing it, use **Developer: Reload Window** in VS Code to preview the
result.

The source palette is documented in the upstream Ef Themes project. Keep color
changes tied to palette roles where possible so that the VS Code and Emacs
themes remain visually consistent.

## Attribution

Ef Themes and the original ef-elea-light design are by Protesilaos Stavrou.
This port is independently maintained and is not an official Ef Themes
distribution.

## License

This VS Code port is available under the MIT License. Ef Themes is distributed
under the GNU General Public License; see the upstream project for its terms.
