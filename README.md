# Pumplix store

Public static store page for Pumplix: cozy home, self-care and gift ideas, with Amazon Associates links.

**Repo:** https://github.com/hizam56/pumplix-store

**Live URL (after Pages is turned on):** https://hizam56.github.io/pumplix-store/

The repo is ready: `index.html`, 58 product JPEGs in `images/`, and a GitHub Actions workflow. Pages could not be enabled from the connector or from Actions (`Resource not accessible by integration`). That is a one-time, free toggle the repo owner has to flip:

1. Open [github.com/hizam56/pumplix-store/settings/pages](https://github.com/hizam56/pumplix-store/settings/pages)
2. Under **Build and deployment**, set **Source** to **GitHub Actions**
3. Re-run the **Deploy GitHub Pages** workflow under the [Actions](https://github.com/hizam56/pumplix-store/actions) tab

No paid plan or card is required. The MotifPass landing repo on this account already uses GitHub Pages.

- 346 products in five themes, Cozy Blankets first: Cozy Blankets (82), New Year Organization (66), New Year Fitness (27), Galentine's (140), Self-Care (31). On 2026-12-03 the catalog was reconciled against all pins posted to @Pumplix12. New cards may include a secondary See the pin link. Existing cards were not edited.
- Tracking IDs and the price on/off switch live in the `CONFIG` object at the top of `index.html`. All themes use `oakandhem-20` until the per-theme IDs (`oakandhem-org-20`, `oakandhem-fit-20`, `oakandhem-gal-20`, `oakandhem-cozy-20`, `oakandhem-self-20`) exist in Associates Central.
- Images are the pack JPEGs in `images/`, not Amazon or Shopify CDNs.
- The earlier Shopify homepage on pumplix.co was left as it was.
