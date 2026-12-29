# munkin-filters

[English](#english) · [Español](#español)

## English

What the [Munkin](https://github.com/nivek-sh/munkin-browser) browser downloads to block ads and to use
`!bangs`:

| File | What it is |
|---|---|
| [`munkin.txt`](https://nivek-sh.github.io/munkin-filters/munkin.txt) | Munkin's own filters, from [`filters/munkin.txt`](filters/munkin.txt) |
| [`assets.json`](https://nivek-sh.github.io/munkin-filters/assets.json) | uBlock Origin's catalogue, with our list added. Every other list is downloaded from its authors |
| [`bangs.json`](https://nivek-sh.github.io/munkin-filters/bangs.json) | [Kagi's bangs](https://github.com/kagisearch/bangs) in the format that the browser reads, plus the ones in [`bangs.json`](bangs.json) |

They are published on every push and once a day. `python build.py` writes them into `site/`.

If a page is broken in Munkin, [open an issue](https://github.com/nivek-sh/munkin-browser/issues). A
filter that is useful outside of Munkin belongs in
[uBlock's](https://github.com/uBlockOrigin/uAssets) or [EasyList's](https://github.com/easylist/easylist)
lists.

The filters and the code are under the [GPL-3.0](LICENSE). The bangs are under Kagi's MIT license, which
is included in the file.

## Español

Lo que descarga el navegador [Munkin](https://github.com/nivek-sh/munkin-browser) para bloquear anuncios
y usar los `!bangs`:

| Archivo | Qué es |
|---|---|
| [`munkin.txt`](https://nivek-sh.github.io/munkin-filters/munkin.txt) | Los filtros propios de Munkin, que salen de [`filters/munkin.txt`](filters/munkin.txt) |
| [`assets.json`](https://nivek-sh.github.io/munkin-filters/assets.json) | El catálogo de uBlock Origin con nuestra lista añadida. Las demás se descargan de sus autores |
| [`bangs.json`](https://nivek-sh.github.io/munkin-filters/bangs.json) | Los [bangs de Kagi](https://github.com/kagisearch/bangs) en el formato que lee el navegador, más los de [`bangs.json`](bangs.json) |

Se publican con cada cambio y una vez al día. `python build.py` los escribe en `site/`.

Si una página se ve mal en Munkin, [abre un issue](https://github.com/nivek-sh/munkin-browser/issues). Un
filtro que sirva fuera de Munkin debe ir a las listas de
[uBlock](https://github.com/uBlockOrigin/uAssets) o de [EasyList](https://github.com/easylist/easylist).

Los filtros y el código están bajo la [GPL-3.0](LICENSE). Los bangs están bajo la licencia MIT de Kagi,
que va incluida en el archivo.
