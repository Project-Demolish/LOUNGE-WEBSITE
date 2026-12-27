# LOUNGE public website

A static website: no database, no dependencies, no paid services.

    src/content.py     links, feature cards, roadmap statuses   <- most edits
    src/pages/         one file per page (title, description, content)
    src/layout.html    shared header, navigation and footer
    src/assets/        styles, menu script, logo and icons
    brand/             your original logo file, untouched
    build.py           turns src/ into docs/
    docs/              the finished site (never edit by hand; it is rebuilt)

## Make a change
1. Edit files in `src/`.
2. Run `python3 build.py` (Python 3.9 or newer).
3. Open the result: `python3 -m http.server -d docs`, then visit http://localhost:8000

## Deploy to GitHub Pages
Do this only when you're ready for the site to be public.

1. Create a GitHub repository (free accounts need it to be public for Pages).
   Keep it separate from the LOUNGE app project.
2. Upload the contents of this folder, including `docs/`.
3. Repository **Settings > Pages**: Source "Deploy from a branch", branch `main`,
   folder `/docs`. Save.
4. On the same screen set **Custom domain** to `www.lounge.run.place`.
5. Where you manage DNS for the domain, add a record:
   type `CNAME`, name `www.lounge` or `www` (depends on the provider's zone),
   value `YOUR-USERNAME.github.io`
6. Once GitHub's DNS check passes, tick **Enforce HTTPS**.
7. Recommended: verify the domain under your GitHub account's Pages settings,
   so nobody else can claim it.

## Before launch
- [ ] Add contact email addresses in `src/pages/contact.html`.
- [ ] Write and have reviewed the Terms of Service and Privacy Policy, then remove
      their "noindex" entry in `build.py`.
- [ ] Set the app sign-in and sign-up addresses in `src/content.py`.
- [ ] Set `SUPPORT_LIVE` / `COMMUNITY_LIVE` to `True` when those sites are online.
- [ ] Confirm the feature descriptions and roadmap statuses match your plans.
