# Utility Stable

A dashboard of small utility apps that install to a phone home screen and work offline (PWA).

## Add an app
1. Create `apps/<name>/index.html` (self-contained; add a `<a href="../../">‹ All apps</a>` back link).
2. Add an entry to `apps.json` (`id`, `name`, `description`, `icon`, `color`, `path`). List any extra files in a `files` array.
3. Bump `VERSION` in `sw.js` so installed copies refresh.
4. Commit and push; GitHub Pages redeploys in about a minute.

## Install
Open the site URL on a phone: Android Chrome → menu → Install app; iPhone Safari → Share → Add to Home Screen.
After the first load everything works without a connection.
