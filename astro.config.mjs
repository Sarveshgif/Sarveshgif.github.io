// @ts-check
import { defineConfig } from 'astro/config';

// The site's public address. After renaming your GitHub account to
// "sarveshhalbe", change this to 'https://sarveshhalbe.github.io'.
export default defineConfig({
  site: 'https://sarvesh-halbe.github.io',
  base: '/',
  trailingSlash: 'always',
  // Hide Astro's floating developer toolbar in local preview.
  devToolbar: { enabled: false },
});
