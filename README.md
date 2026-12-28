# punku-filters

[English](#english) · [Español](#español)

## English

What the [Punku](https://github.com/nivek-sh/punku-browser) browser downloads to block ads and to use
`!bangs`:

| File | What it is |
|---|---|
| [`punku.txt`](https://nivek-sh.github.io/punku-filters/punku.txt) | Punku's own filters, from [`filters/punku.txt`](filters/punku.txt) |
| [`assets.json`](https://nivek-sh.github.io/punku-filters/assets.json) | uBlock Origin's catalogue, with our list added. Every other list is downloaded from its authors |
| [`bangs.json`](https://nivek-sh.github.io/punku-filters/bangs.json) | [Kagi's bangs](https://github.com/kagisearch/bangs) in the format that the browser reads, plus the ones in [`bangs.json`](bangs.json) |

They are published on every push and once a day. `python build.py` writes them into `site/`.

If a page is broken in Punku, [open an issue](https://github.com/nivek-sh/punku-browser/issues). A
filter that is useful outside of Punku belongs in
[uBlock's](https://github.com/uBlockOrigin/uAssets) or [EasyList's](https://github.com/easylist/easylist)
lists.

The filters and the code are under the [GPL-3.0](LICENSE). The bangs are under Kagi's MIT license, which
is included in the file.

## Español

Lo que descarga el navegador [Punku](https://github.com/nivek-sh/punku-browser) para bloquear anuncios
y usar los `!bangs`:

| Archivo | Qué es |
|---|---|
| [`punku.txt`](https://nivek-sh.github.io/punku-filters/punku.txt) | Los filtros propios de Punku, que salen de [`filters/punku.txt`](filters/punku.txt) |
| [`assets.json`](https://nivek-sh.github.io/punku-filters/assets.json) | El catálogo de uBlock Origin con nuestra lista añadida. Las demás se descargan de sus autores |
| [`bangs.json`](https://nivek-sh.github.io/punku-filters/bangs.json) | Los [bangs de Kagi](https://github.com/kagisearch/bangs) en el formato que lee el navegador, más los de [`bangs.json`](bangs.json) |

Se publican con cada cambio y una vez al día. `python build.py` los escribe en `site/`.

Si una página se ve mal en Punku, [abre un issue](https://github.com/nivek-sh/punku-browser/issues). Un
filtro que sirva fuera de Punku debe ir a las listas de
[uBlock](https://github.com/uBlockOrigin/uAssets) o de [EasyList](https://github.com/easylist/easylist).

Los filtros y el código están bajo la [GPL-3.0](LICENSE). Los bangs están bajo la licencia MIT de Kagi,
que va incluida en el archivo.
