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

## Versions (V1, V2 … and side-by-side compare)

- Drag a video or image **onto a card** (or onto the open item) and it becomes the next version: V2, V3… The card shows the latest one with a `V3` tag.
- Open an item: the chips `V1 V2 V3` top left switch version, **+** adds one with a file picker, **Compare** plays two versions side by side on one clock (shared play/seek, pick which versions on each side, sound from one side).
- A shorter clip holds its last frame until the longest one loops. "Delete V2" removes one version.
- Works for the encrypted WIP too (every version is encrypted).

## WIP password (encryption)

The repository is public, so the **WIP / Explorations** section can be encrypted: its data, thumbnails and videos are stored unreadable and only people who know the team password can open them.

- Sidebar → **Protect WIP with a password** (once). Needs "Sync with GitHub" to be connected. Choose a long password (12+ characters, ideally a phrase of random words) and share it privately with your teammate.
- Everyone else sees the references and a locked WIP section. Unlocking asks for the password once per browser (**Lock WIP** forgets it).
- Videos added to WIP afterwards are encrypted automatically and stored under random names (`media/wip/xxxx.bin`).
- Technical: random master key (AES-GCM 256) encrypts the data and files; the password (PBKDF2-SHA256, 1,000,000 rounds) only wraps that key, so **Change password** never re-encrypts the videos.
- If the password is lost, the WIP cannot be recovered. Keep it in a password manager.
- What was published before the protection stays readable in the Git history: to get rid of it, create a fresh repository (or make it private) and protect the WIP before adding anything.
- "Export JSON" exports the WIP in clear when it is unlocked: keep that file private.

## Use it locally (alternative)
1. Open `index.html` in Chrome, click **Connect project folder** and pick this folder: changes are written into `index.html`, `board.json` and `media/`.
2. Then commit + push with GitHub Desktop (pull first if your teammate saved from the site).

## Folder
- `board.json` — the shared data (what the site reads); `index.html` embeds a copy of it
- `media/wip/`, `media/refs/` — videos & images used by the board
- `_source/` — template + fonts used to rebuild the page
