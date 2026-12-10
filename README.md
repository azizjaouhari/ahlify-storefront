# Ahlify storefront

The public website for Ahlify (ahlify.com): the WhatsApp front office for international and private schools in Saudi Arabia. English at `/`, Arabic (right to left) at `/ar/`, and a privacy notice for each.

It is a static site built by one Python script with no dependencies, and published to GitHub Pages by the workflow in `.github/workflows/pages.yml` on every push to `main`.

## Layout

| Path | What it is |
|---|---|
| `src/content.py` | Every word on the site, in English (`EN`) and Arabic (`AR`), with the same keys |
| `build.py` | Lays the words out as HTML and writes `site/` |
| `src/style.css` | One stylesheet for both languages (logical properties, so Arabic mirrors itself) |
| `src/app.js` | The phone-width menu and the demo form |
| `src/img/` | Product screenshots, taken from the Ahlify wireframes (sample school) |
| `src/favicon.svg` | The icon |

`site/` is build output and is not committed. `raw-shots/` (ignored) holds the full-size captures the images were made from.

## Working on it

```bash
python3 build.py
python3 -m http.server 4798 --directory site
```

Then open http://127.0.0.1:4798/ (and `/ar/`). To change wording, edit `src/content.py` in both languages and rebuild. Links are relative, so the same build works at the GitHub Pages project address and at ahlify.com.

## How the demo form works

GitHub Pages has no server, so the form does not store anything. On submit it opens WhatsApp (+966 55 823 4014) with the visitor's details already typed; "Send by email instead" opens an email to info@ahlify.com the same way. Nothing is sent until the visitor presses send. The privacy notice says the same.

## What the site claims

Only what the product and the pilot plan commit to: Arabic and English answers from the school's own facts, cases with owners and deadlines, safeguarding handled by people, hosting in Saudi Arabia, PDPL, names masked before AI, and pilot places for the 2027 admissions season. There are no prices, customer logos or invented figures. Screens show a sample school, and the footer says so. Treat the security lines as commitments the product must meet.

## Going live on ahlify.com

1. Pages is on, with GitHub Actions as the source. The site is live at https://azizjaouhari.github.io/ahlify-storefront/.
2. Add `ahlify.com` as the custom domain in Settings → Pages. GitHub then expects a `CNAME`; add `src/CNAME` and copy it in `build.py` if you prefer it in the build.
3. At the domain registrar, point `ahlify.com` to GitHub Pages: A records `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`, and a `CNAME` for `www` to `azizjaouhari.github.io`.
4. Turn on Enforce HTTPS once the certificate is issued.

The domain and the current ahlify.com belong to the founder, so step 3 is theirs to do or approve.
