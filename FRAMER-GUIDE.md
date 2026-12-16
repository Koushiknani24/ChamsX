# CHAMSX: Framer build guide (Armory template), v2

This folder holds a working coded version of the CHAMSX site (the HTML files and `assets/` at the root), the logo set (`assets/brand/`), the official CHAMS Construction and CHAMS Offshore logos (`assets/brand/associated/`, originals in `brand-source/chams-logo-book/`), and CSV files for Framer CMS (`framer-cms/`). The coded site is the motion and content reference for the Armory rebuild in Framer.

## 1. Before you start (owner actions)
1. With Armory purchased, open it from your Framer dashboard and **Remix / Duplicate** it into the CHAMSX workspace.
2. Upgrade the project to a paid site plan before connecting the domain.
3. Still needed: WhatsApp number, the domain, a founder photo, and confirmation of each project's status and tech stack.

## 2. Global styles
| Token | Value |
|---|---|
| Background | `#080A10` |
| Section alt | `#101521` |
| Card | `#121A29` |
| Light section | `#E7E9ED` (Armory's grey band; keep it for contrast) |
| Text primary / secondary | `#FFFFFF` / `#A5AFC0` |
| Electric blue / highlight | `#0066FF` / `#258BFF` |
| Border | `#273247` |

Type, matching Armory: headings in **Inter Display Light (300)** with tight tracking, labels in **Geist Mono** uppercase, body in **Inter**. The logo itself is a fixed SVG and must not be retyped or recoloured. Header uses `chamsx-logo-primary.svg`; use `chamsx-logo-black.svg` only on light backgrounds.

Motion rules (use these as Framer transition presets): short interactions 150 to 250 ms, reveals 400 to 700 ms, story sequences 700 to 1,000 ms. Easing: ease-out-expo `cubic-bezier(.19,1,.22,1)` or a spring with stiffness 300, damping 40 and no bounce.

## 3. The Forward X signature
The X is the logo symbol split into its two elements: the "\" stroke (two `#0066FF` pieces) and the rising "/" stroke with its arrowhead (`#258BFF`). Geometry is in `assets/brand/chamsx-symbol.svg`.
In Framer, put the two elements in one component with two variants:
- **Start**: "\" offset −22 px on both axes, "/" offset −30 px x and +30 px y, both at 0% opacity.
- **In**: both at 0 offset and 100% opacity.

Then:
- Use an Appear effect to go from Start to In (0.8 s, with "/" delayed 0.16 s).
- Add a drop shadow of 0 0 14 px `#258BFF` at 70% that settles to 35%.
- On hover, move "/" by +4 px x and −4 px y. This gives the forward movement.

Use the component in the loader, the hero tagline, section dividers, the footer and the back-to-top scroll meter. The meter fills the X left to right as the visitor scrolls. Use the static symbol for the favicon and on mobile.

## 4. Map Armory sections to CHAMSX
| CHAMSX section | Armory section | Motion |
|---|---|---|
| Header | Navbar plus fullscreen menu | Underline that grows from the left on hover. Menu opens with a clip reveal. |
| Hero | Hero (replace the media) | Use the coded isometric block field as a Code Component, or a looping video recorded from it. Headline lines rise through a mask, then BUILD. AUTOMATE. GROW. one word at a time, then the CTAs. A cursor-following blue light sits behind the headline. |
| Intro and pillars | Intro / text reveal | Word-by-word opacity linked to scroll. |
| What We Do | Services grid (CMS) | 6 cards, each with its own isometric line illustration (in the coded site). Cursor spotlight grid on hover. |
| Reel | ASCII / dither band | Embed the coded ASCII canvas, or use a dither/ASCII effect component from the Marketplace. |
| Our Work | Case study rows (light band) | Image clip reveal, zoom on hover, `>>` chevrons. |
| Node canvas | Product canvas section | Idea → Growth flow with animated wires and a moving pulse. |
| Development approach | Feature tabs | Scroll-linked progress rail DISCOVER → LAUNCH above the tabs, with auto-advance and a progress bar on the active tab. |
| Industries | Cards grid | Greyscale art turns blue on hover. |
| Founder | Team section, one profile | ASCII placeholder until the photo arrives. |
| Associated companies (About) | Three identity cards | The official logos on light tiles, shown unaltered. The CHAMSX card is dark with blue light. Use the heading and wording from the coded site. Do not describe a parent or subsidiary relationship. |
| Final CTA and footer | CTA plus dark footer | Forward X divider, a dark footer with the large wordmark rising into view, and the footer Forward X. |

**Remove from Armory:** testimonials, pricing, client logos, invented stats and extra team members.

## 5. Framer features and Marketplace components to use
Use Framer's native features first. Only add a Marketplace component or a Code Component when the native features can't do the effect. Install components from framer.com/marketplace/components inside the Framer editor.
- **Native:** Appear and Scroll effects (reveals, parallax), Scroll Transform with Scroll Section (journey rail), the Ticker component (hero service marquee), Page Transitions (wipe), Variants plus Hover/Press (buttons, cards), Sticky, Form.
- **Marketplace (search by function, then pick a well-rated, free or affordable one):** Text Scramble / Decode (mono labels), Magnetic Button, Cursor Spotlight or Glow Card, Number Ticker / Counter (factual counts only), Accordion (FAQ), Dither / ASCII effect, Scroll Progress.
- **Code Components:** the coded hero block field (`main.js` BlockField), the ASCII renderer and the Forward X scroll meter. They are dependency-free and can be pasted in as Framer Code Components.

Respect reduced motion. Framer's "Reduced motion" toggle in Site Settings should be on. Every coded effect already falls back to a still frame.

## 6. CMS collections
Import each CSV via **CMS → New Collection → Import CSV**:
- `services.csv`
- `industries.csv`
- `projects.csv` (Status: Demonstration until confirmed)
- `faq.csv`
- `insights.csv` (headers only; keep it unpublished until there are real articles)

Map SEO Title and SEO Description in each detail page's settings.

## 7. Contact form
Use the native Form component and send it to **chamsx.official@gmail.com**. Fields:
- Full Name\*
- Company Name
- Business Email\*
- Phone Number\*
- Enquiry Type\*
- Service Required\*
- Project Budget\*
- Project Timeline\*
- Project Description\*

Turn on spam protection.

The coded site already sends to that address through FormSubmit. The first real enquiry triggers an activation email from FormSubmit, and the owner must click **Activate Form** once.

## 8. Launch checklist
- Set the real domain: replace `www.chamsx.com` in `source/data.py` and rebuild, or set it in Framer.
- Test every link, the form, and WhatsApp on a phone. Check the Desktop, Tablet and Phone breakpoints.
- Replace the founder placeholder, and confirm project status and tech stacks.

## 9. Hosting the coded site directly (optional)
The root of this repository is a complete static site and runs on Netlify, Vercel, Cloudflare Pages or any host. Settings are in `assets/js/config.js` (email, WhatsApp number, optional Web3Forms key). Rebuild with `python3 source/build.py . framer-cms`.
