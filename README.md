# CHAMSX website

**BUILD. AUTOMATE. GROW.** The website for CHAMSX, an AI-first software development and digital technology company based in Visakhapatnam, India.

## What's here
| Folder | Contents |
|---|---|
| `site/` | The complete static website: 21 pages, CSS, JS, fonts and brand assets. It has no build step and can be hosted as-is. |
| `source/` | The Python generator. Content is in `data.py`, pages are built by `build.py`, and the line-art illustrations come from `iso.py`. |
| `framer-cms/` | CSV files to import into Framer CMS collections. |
| `brand-source/` | Original official CHAMS logo files. |
| `FRAMER-GUIDE.md` | How to rebuild this site on the Armory Framer template. |

## Edit and rebuild
```bash
python3 source/build.py site framer-cms
```
Edit text in `source/data.py`, then rebuild. Site settings (email, WhatsApp number, form endpoint) are in `site/assets/js/config.js`.

## Preview locally
```bash
cd site && python3 -m http.server 8080
```

## Deploy
Point GitHub Pages, Netlify, Vercel or Cloudflare Pages at the `site/` folder. Before launch, replace the placeholder domain `www.chamsx.com` in `source/data.py` and rebuild.

## Notes
- The CHAMSX logo files in `site/assets/brand/` are final. Do not redraw or recolour them.
- The enquiry form sends to chamsx.official@gmail.com via FormSubmit. The first submission triggers an activation email that must be confirmed once.
- Animations respect the operating system's reduced-motion setting.
