# Builder Kit by Solnest AI

Connect Claude Code to the services you use to build a website or an app. Pick one job first. You can leave every other connection off.

## Which tool do I need?

Imagine you’re building a direct booking website. The code, the data and the live website can all live in different places.

| Tool | What it’s for | First thing to ask Claude |
|---|---|---|
| [GitHub](connectors/github.md) | Keeps project files and a history of code changes. A repository is a project folder with that history. | Which files changed in the last update to my test site? |
| [Supabase](connectors/supabase.md) | Stores structured data in tables. A booking app could keep properties and inquiries here. | Show the table names in my practice database. Skip the rows. |
| [Vercel](connectors/vercel.md) | Builds and hosts websites and apps. Check a preview of a new booking page before it goes live. | Did the latest preview build for my test project succeed? |
| [Netlify](connectors/netlify.md) | Builds and hosts websites and apps. Check a site’s deploy history and previews. | When did my test site last deploy successfully? |

**Which host?** If your site already lives on Vercel, choose Vercel. If it lives on Netlify, choose Netlify. Both can serve the same purpose. Only connect both if you use both. If the project is still on your computer, skip hosting for now.

A **build** prepares code for a website. A **deployment** puts that version online. A **preview** lets you inspect a separate version before changing the live site. Treat preview links as potentially shareable.

## Set up your own account

You need Claude Code and Node.js 18 or newer. The installer checks for Python 3.9 or newer for updates. Use Git Bash on Windows. Your provider may require a specific plan, permissions or credits.

Copy the full block into Claude Code.

```text
https://github.com/Solnest-AI/solnest-builder-kit
Set this up using the SETUP section in CLAUDE.md. Find my existing installation first. Explain the four tools, ask which job I have and connect only the tool I choose. Keep all secrets out of chat. Check one item in my test project and tell me exactly what you verified. Do not deploy, push code, change any remote data or settings, or spend money.
```

GitHub uses a token saved locally. The other three services use browser sign-in. Confirm the account, team and project. The GitHub and Supabase defaults request read-only access. Other services can grant broader access. Keep the first task to reading and verify the result against your own dashboard.

## Already installed?

Open your existing `~/solnest/builder-kit` folder and ask Claude Code to “update the builder kit”. After the update, start a fresh session in that folder and say “connect vercel” or “connect netlify”. A kit update alone never connects a host or deploys a site.

Ask Claude to “check my connections” to review the setup. If the result is empty, confirm the account and permissions before retrying. Each guide above includes a check and removal instructions.

The updater checks for a published release at Claude Code startup when due. Keep the kit in place. Your local settings and tool choices stay in the installed folder. Store personal changes to the instructions in `~/.solnest/builder-kit/my-instructions.md`.

For help, email hello@solnestai.com with the step and a redacted error.

Claude Code should read [CLAUDE.md](https://raw.githubusercontent.com/Solnest-AI/solnest-builder-kit/main/CLAUDE.md) and follow SETUP for new installs. Never request credentials in chat.
