# Praxagentic – visualise my bots

A live oversight page for every bot you run. It shows:

- **what each bot is linked to**
- **what it produces**
- **where it receives from and sends to**
- **which runs failed or which connections are broken**

It has three views:

- **Fleet map:** one row per bot, with what it reads from on the left and what it produces and sends on the right. Broken links are dashed with a ✕.
- **Architecture:** a dark diagram of every bot grouped by tier (Advisory, Executive, Oversight, Workers), the systems they use, and the wires between them. Broken wires are white and dashed. Hover over a bot to trace its wires, and click it for detail.
- **Connections:** every link in one table, broken ones first, plus a "Fix in this order" list.

Clicking any bot opens its detail: schedule, last and next run, failure reason, connections, outputs, the OneDrive files it uses, its latest summary email and its full instructions.

## Run it on your device

The app is a private Claude page (an artifact), so there's no server to host and no keys to store.

1. Open the page in Claude (desktop app, web or mobile). The first time, approve reading **Claude Code Remote** (scheduled tasks) and **Microsoft 365** (email search). Both are read-only, and the page never changes, sends or deletes anything.
2. **Install as desktop app**, using the button on the page or the artifact menu in the Claude desktop app. It gets its own window and icon on Mac, Windows or Linux.
   - The icon shows a badge with the number of problems.
   - A menu bar or tray item reads `Bots ✕2` when something breaks.
   - If you click **Turn on alerts**, the app notifies you when a bot newly fails.
3. The page refreshes every 15 minutes while it's open, and you can press **Refresh now** at any time.

Each person who opens it signs in as themselves, so it shows **their** bots and nobody else's. To give a colleague their own view, share the page with them and have them edit `registry.json` for their setup.

## How it finds the bots

1. **Claude scheduled tasks.** It calls `list_triggers` and treats every scheduled task as a bot. It filters to names starting with the prefixes in `registry.json`, and falls back to all tasks if none match. Schedule, enabled or paused, last run and failure reason come straight from Claude. The page then reads each bot's own instructions to find its links:
   - GitHub repos (`owner/repo` for owners listed in the register)
   - OneDrive files (named item ids), shown as the Company Brain
   - mailbox reads (`outlook_email_search`)
   - summary emails to you (`outlook_send_mail` to your addresses)
   - Outlook drafts
   - outside services named in the register
   - output files (`"YYYY-MM-DD - … .md"`)

   A new scheduled task appears automatically.
2. **Microsoft 365.**
   - `[Agent summary]` emails from the last 3 days show each bot's own GREEN, AMBER or RED report.
   - The Drafts folder count shows outbound email waiting for you.
   - External bots are checked for recent email from their sender address.
3. **The bot register (`app/registry.json`)** holds what the page can't discover by itself:
   - bots that aren't Claude scheduled tasks (Zoe, the Software Dev Team agents)
   - tier rules
   - GitHub owners
   - outside services
   - **known issues**, such as the FCA Register being blocked by an admin setting

**Broken links come from three places:**
- A run that failed with `REPO_SETUP_FAILED` marks that bot's repo links broken.
- An enabled bot that missed its slot by more than 2 hours shows as late.
- Known issues in the register mark the named link broken.

An external bot with no email in its expected window shows as late. One with no evidence at all shows as "not visible".

## Limits

- It only sees what the signed-in person's connections can see. Bots running on someone's own computer appear only if they're in the register, and they show as "not visible" unless they leave evidence, such as a summary email.
- Links are read from each bot's instructions, so a link the instructions don't mention won't appear. The Agent Ops Monitor bot still does the deeper daily checks, such as output files missing after a "succeeded" run.

## Change it

- Edit `app/registry.json` (bots outside Claude, tiers, known issues), then ask Claude to republish the page.
- Code: `app/index.html` is one self-contained page.

Live page (private to its owner until shared): https://claude.ai/artifact/SmNB5gppGtxDGs2ypqjtHv
