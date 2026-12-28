# Motion Highway — Board

References + our own WIP / explorations, in one page.

## Working together (no manual update)
1. Open the site (GitHub Pages link) in **Chrome / Arc / Edge**.
2. Click **Sync with GitHub** (bottom left) and paste a token, once per browser:
   - https://github.com/settings/personal-access-tokens/new
   - Repository access → *Only select repositories* → this repo
   - Permissions → Repository → **Contents: Read and write**
3. From then on everything you add (references, WIP, links, comments, dropped videos/images) is committed to the repo automatically.
   Your teammate does the same with the same token; the board merges both people's additions, and re-reads the repo when you come back to the tab.
   The public site refreshes about a minute after each save.

Files over 100 MB can't go through GitHub's API: add them with GitHub Desktop.

## Use it locally (alternative)
1. Open `index.html` in Chrome, click **Connect project folder** and pick this folder: changes are written into `index.html`, `board.json` and `media/`.
2. Then commit + push with GitHub Desktop (pull first if your teammate saved from the site).

## Folder
- `board.json` — the shared data (what the site reads); `index.html` embeds a copy of it
- `media/wip/`, `media/refs/` — videos & images used by the board
- `_source/` — template + fonts used to rebuild the page
