# Ef Themes for VS Code

All 38 light and dark themes from Protesilaos Stavrou's
[`ef-themes`](https://github.com/protesilaos/ef-themes), adapted for Visual
Studio Code.

The port carries each upstream palette across:

- editor syntax and semantic highlighting;
- the workbench, sidebars, panels, tabs, and status bar;
- diagnostics, search results, selections, and diffs;
- the integrated terminal's 16 ANSI colors.

This includes the Ef Arbutus, Arcadia, Atlantis, Autumn, Bio, Cherie, Cyprus,
Dark, Day, Deuteranopia, Dream, Duo, Eagle, Elea, Fig, Frost, Kassio, Light,
Maris, Melissa, Night, Orange, Owl, Reverie, Rosa, Spring, Summer, Symbiosis,
Trio, Tritanopia, and Winter families. Open **Preferences: Color Theme** and
search for `Ef` to browse them.

## Local installation

Clone this repository into your VS Code extensions directory:

```sh
git clone https://github.com/simoneSantoni/ef-themes-for-vscode.git \
  ~/.vscode/extensions/local.ef-themes-for-vscode-2.0.0
```

Restart VS Code, then select any Ef theme from **Preferences: Color Theme**.

## Development

The generated themes live in [`themes/`](themes/). Their shared VS Code layout
is in [`src/theme-template.json`](src/theme-template.json), while the imported
upstream colors and semantic mappings are in
[`src/palettes.json`](src/palettes.json).

Regenerate and verify them with:

```sh
python3 scripts/generate_themes.py
python3 scripts/generate_themes.py --check
```

To update from a local checkout of upstream Ef Themes, run:

```sh
python3 scripts/import_palettes.py /path/to/ef-themes
python3 scripts/generate_themes.py
```

The palette import records the exact upstream Git commit for traceability.

## Attribution

Ef Themes and the original designs are by Protesilaos Stavrou. This port is
independently maintained and is not an official Ef Themes distribution.

## License

This VS Code port is available under the MIT License. Ef Themes is distributed
under the GNU General Public License; see the upstream project for its terms.

## Support

If you enjoy these themes, you can [buy me a coffee](https://buymeacoffee.com/simone4) to support maintenance and improvements.
