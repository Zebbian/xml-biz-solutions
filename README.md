# IT Biz Solutions – XML Client Documents

Two XML advertising documents built for IT Biz Solutions' clients:

| Client | Document | Live page |
|---|---|---|
| Luca's Loaves | [`lucas-loaves/lucas-loaves.xml`](lucas-loaves/lucas-loaves.xml) | `/lucas-loaves/lucas-loaves.xml` |
| Bryan's Café | [`bryans-cafe/bryans-cafe.xml`](bryans-cafe/bryans-cafe.xml) | `/bryans-cafe/bryans-cafe.xml` |

## How it works
- **XML** holds the data (products / dishes, prices, descriptions).
- **DTD** (external, plus an internal subset for entities) defines and validates the structure.
- **CSS** is linked with `<?xml-stylesheet type="text/css"?>` and styles the XML directly. It works in every browser, online or offline from `file://`.
- The **animated GIF and sound** use XHTML-namespaced `html:img` and `html:audio` elements, which browsers render natively inside XML.

> An earlier XSLT version (see `archive-xslt-iteration3/`) was dropped because Chrome 158 removed XSLT support.

## Validate
```bash
pip install lxml
python tools/validate.py lucas-loaves/lucas-loaves.xml bryans-cafe/bryans-cafe.xml
```

## Media
`tools/make_media.py` generates the original GIFs and MP3s, so there are no third-party copyright issues.
