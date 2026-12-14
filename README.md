# sarveshgif.github.io

Personal portfolio site, built with [Astro](https://astro.build) and deployed to GitHub Pages.

## Run it locally

```bash
npm install        # first time only
npm run dev        # preview at http://localhost:4321 (auto-reloads on save)
npm run build      # production build into dist/
```

Astro 7 runs the dev server in the background: stop it with `npx astro dev stop`.

## Edit content

| What | Where |
|---|---|
| Projects (all of them) | `src/data/projects.ts` |
| Name, intro line, links, background | `src/data/site.ts` |
| Résumé | replace `public/resume.pdf` |
| Screenshots | add to `public/projects/`, then reference them in `projects.ts` |

### A project entry

```ts
{
  slug: 'gpu-communication',          // URL: /projects/gpu-communication/
  title: 'GPU communication project',
  summary: 'One sentence shown on the card.',
  status: 'shipped',                  // 'placeholder' | 'planned' | 'in-progress' | 'shipped'
  section: 'selected',                // 'selected' (homepage cards) | 'building' (homepage list)
  tags: ['C++', 'RDMA'],
  role: 'Solo project',
  period: 'Fall 2026',
  problem: '…',
  approach: '…',
  metrics: [{ label: 'p99 latency', value: '120 ms', note: 'measured on …' }],
  links: [{ label: 'Code', url: 'https://github.com/…' }],
  image: { src: '/projects/gpu.png', alt: 'Bandwidth chart across message sizes' },
},
```

- Leave a field out (or use `[]`) and it simply isn't shown. Metrics only appear when you add them.
- When a curriculum project starts, change its `status` to `'in-progress'`. When it's done, set `'shipped'` and move it to `section: 'selected'` if you want it as a card.
- To add a project, copy an entry and give it a new `slug`. To remove one, delete it.

## Publish changes

```bash
git add -A
git commit -m "Update projects"
git push
```

Every push to `main` runs `.github/workflows/deploy.yml`, which builds the site and publishes it to
https://sarveshgif.github.io in about a minute. Progress is in the repo's **Actions** tab.

One-time setup: in the repo on GitHub, go to **Settings → Pages** and set **Source** to **GitHub Actions**.

## After renaming the GitHub account to `sarveshhalbe`

1. Rename this repo to `sarveshhalbe.github.io` (repo **Settings → General**).
2. In `astro.config.mjs`, set `site: 'https://sarveshhalbe.github.io'`.
3. Update `github` in `src/data/site.ts`, and your local remote:
   `git remote set-url origin https://github.com/sarveshhalbe/sarveshhalbe.github.io.git`
4. Commit and push. The old `sarveshgif.github.io` address should not be relied on to redirect.

## The homepage tunnel

`src/components/Tunnel.astro` draws a 3D tunnel (Three.js) from real measurements on GPT-2 Small:

- **Rings:** activation patching on the indirect-object task (8 name pairs), one ring per layer.
  Brightness is the measured effect on the logit difference. Data: `public/data/patching_heads.json`.
- **Arcs:** attention patterns of the key heads. **Stars:** 8,000 token embeddings projected with PCA.
  Data: `public/data/interp_views.json`.
- Pulses, streaks and cursor glow are decoration, not measurements.

To regenerate the data (CPU is fine, about 15–20 minutes):

```sh
cd experiments
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python head_patching.py && .venv/bin/python interp_views.py
```

## Contact form

The form sends through [FormSubmit](https://formsubmit.co) to `email` in `src/data/site.ts`; no account
or key. The first message to a new address triggers a one-time "Activate" email. Set `contactForm: false`
to show only the links.

## Scrolling

Scrolling flies the camera to four checkpoints (intro, projects, experience, contact). Scrolling past the
end warps back to the start.
