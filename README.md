# Pumplix store

Public static store page for Pumplix: cozy home, self-care and gift ideas, with Amazon Associates links.

**Repo:** https://github.com/hizam56/pumplix-store

**Live URL (after Pages is turned on):** https://hizam56.github.io/pumplix-store/

The repo is ready: `index.html`, 58 product JPEGs in `images/`, and a GitHub Actions workflow. Pages could not be enabled from the connector or from Actions (`Resource not accessible by integration`). That is a one-time, free toggle the repo owner has to flip:

1. Open [github.com/hizam56/pumplix-store/settings/pages](https://github.com/hizam56/pumplix-store/settings/pages)
2. Under **Build and deployment**, set **Source** to **GitHub Actions**
3. Re-run the **Deploy GitHub Pages** workflow under the [Actions](https://github.com/hizam56/pumplix-store/actions) tab

No paid plan or card is required. The MotifPass landing repo on this account already uses GitHub Pages.

- 363 products in five themes: Home Organization (68), Home Workout (29), Galentine's (140), Cozy Blankets (90), Self-Care (36). Seven more Dec 3 web-research picks were added with our own pack images (5 Self-Care, 2 Home Workout); two were skipped because their pack images show brand marks. Ten published throw and organizer pack products were added Dec 3 (one heated throw skipped: pack image shows a device screen). Eighteen proven-demand Amazon picks from the Dec 3 web research were added with our own pack images. Ten published Dec 2–3 playbook-batch pins were added. Three published playbook products were skipped because the pack image shows a device screen or hair/skin benefit claims.
- Tracking IDs and the price on/off switch live in the `CONFIG` object at the top of `index.html`. All themes use `oakandhem-20` until the per-theme IDs (`oakandhem-org-20`, `oakandhem-fit-20`, `oakandhem-gal-20`, `oakandhem-cozy-20`, `oakandhem-self-20`) exist in Associates Central.
- Images are the pack JPEGs in `images/`, not Amazon or Shopify CDNs.
- The earlier Shopify homepage on pumplix.co was left as it was.
