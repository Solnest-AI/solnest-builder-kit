# Changelog

## 1.1.0

- Added optional Vercel and Netlify connections using the official hosted MCP servers.
- Added a first task and a verification example for each service.
- Adding a tool keeps previous selections that the kit still supports. Retired options no longer block setup. Updating alone never connects a host or deploys a site.

## 1.0.1

- Fixed startup registration on Python 3.9 by writing the updater script with consistent line endings.
- Setup checks that the Python launcher works before replacing a previous copy. It stops if the temporary folder cannot be created.

## 1.0.0

First release as its own GitHub repo.
- Install by pasting the repo link into Claude Code and saying "set this up".
- Introduced guided connector setup.
- The kit lives in `solnest/builder-kit` in your home folder. Setup puts it there, so the GitHub connection always finds its key file.
- Updates install themselves once a day, in the background, from published releases only. If a new release does not load, the old one is put back by itself.
- An update never touches your keys and tool picks (`.env`), the scoreboard's memory (`.cache/`), any file you added, or anything connected in Claude Code. Changes you ask for are kept in `~/.solnest/builder-kit/my-instructions.md`.
