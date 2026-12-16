# CHAMSX website

**BUILD. AUTOMATE. GROW.** The website for CHAMSX, an AI-first software development and digital technology company based in Visakhapatnam, India.

## What's here
| Folder | Contents |
|---|---|
| `*.html`, `assets/` | The complete static website at the repository root: 21 pages, CSS, JS, fonts and brand assets. It is ready to host as-is. |
| `api/` | Vercel serverless function for the contact form (`api/contact.js`), which sends two emails through Resend. |
| `tests/` | Tests for the contact endpoint (`npm test`). |
| `source/` | The Python generator. Content is in `data.py`, pages are built by `build.py`, and the line-art illustrations come from `iso.py`. |
| `framer-cms/` | CSV files to import into Framer CMS collections. |
| `FRAMER-GUIDE.md` | How to rebuild this site on the Armory Framer template. |

## Edit and rebuild
```bash
python3 source/build.py . framer-cms
```
Edit text in `source/data.py`, then rebuild. Site settings (email, WhatsApp number, form endpoint) are in `assets/js/config.js`.

## Preview locally
```bash
python3 -m http.server 8080
# open http://localhost:8080
```

## Deploy
The site deploys from the repository root with no build command:
- **GitHub Pages:** Settings → Pages → Deploy from a branch → `main` / root.
- **Netlify, Vercel or Cloudflare Pages:** import this repository, leave the build command empty, and set the output directory to `/`.
 Before launch, replace the placeholder domain `www.chamsx.com` in `source/data.py` and rebuild.

## Notes
- The CHAMSX logo (`assets/brand/chamsx-logo.png`, the official transparent artwork) and the icons made from it are final. Do not redraw or recolour them.
- Emails load the logo from `SITE_URL/assets/brand/chamsx-logo-email.png` (`SITE_URL` defaults to https://chamsx.vercel.app).
- Animations respect the operating system's reduced-motion setting.
- The Innovation page (`innovation.html`) is the only page that loads GSAP, ScrollTrigger and SplitText (`assets/vendor/`, GSAP standard no-charge license) and `assets/js/innovation.js`. Its 3D hero (`assets/js/inv-hero.min.js`, three.js r187, MIT) loads only when the hero is on screen, never with reduced motion, and falls back to a static drawing without WebGL. To change the 3D scene, edit `source/js/inv-hero.src.js` and rebuild it in a scratch folder:
  `npm i three@0.187.0 esbuild && npx esbuild inv-hero.src.js --bundle --minify --format=iife --global-name=CXInvHero --target=es2019 --outfile=assets/js/inv-hero.min.js`
- `/build-your-idea.html` redirects to `/innovation.html` (see `vercel.json`).

## Contact form and email (Resend)
The form posts JSON to `/api/contact`. The function then sends two emails:
1. **To CHAMSX:** "New Project Enquiry — [Name]", with every field, the submission time and a reference such as `CX-20261216-AB12CD`. The visitor's address is set as reply-to.
2. **To the visitor:** "We've Received Your Enquiry — CHAMSX", with the same reference, in HTML and plain text.

The visitor sees a success message only after Resend accepts the email to CHAMSX. If only the confirmation to the visitor fails, the enquiry is still kept (it is already in the inbox), the visitor is told, and an `ack_failed_ALERT` line is written to the Vercel function logs.

Safeguards:
- Server-side validation and sanitising of every field.
- A honeypot field and a minimum fill time.
- A same-origin check.
- A per-IP rate limit (5 enquiries per 10 minutes, best effort per instance).
- Resend idempotency keys, so retries never send duplicates.
- Logs that contain only references and email IDs, never personal data.

### Set these in Vercel (Project → Settings → Environment Variables)
| Variable | Value |
|---|---|
| `RESEND_API_KEY` | Your Resend API key. Never commit it. |
| `CONTACT_TO` | `chamsx.official@gmail.com` |
| `CONTACT_FROM` | `CHAMSX <hello@your-domain>` once the domain is verified in Resend (Domains → Add domain, then add the SPF, DKIM and MX DNS records it shows). Leave it empty until then. |

Until a domain is verified, Resend's test sender can only deliver to the email address of the Resend account itself. Enquiries reach CHAMSX only if that address is `CONTACT_TO`, and visitor confirmations will fail. The site handles both cases correctly.

For a rate limit shared across all instances, add a store such as Upstash Redis and replace the in-memory map in `api/contact.js`.

## Checks
```bash
npm test          # contact endpoint: validation, both emails, partial failure, spam, rate limit
npm run check     # syntax check for the browser and server JavaScript
python3 source/build.py . framer-cms   # regenerate pages
```
