// @ts-check
import { defineConfig } from 'astro/config';

// The site's public address. If the GitHub username changes again, update this
// and rename the repo to <new-username>.github.io.
export default defineConfig({
  site: 'https://sarvesh-halbe.github.io',
  base: '/',
  trailingSlash: 'always',
  // Hide Astro's floating developer toolbar in local preview.
  devToolbar: { enabled: false },
});
