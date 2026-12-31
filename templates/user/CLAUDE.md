# Personal Claude Instructions

## Security Rules
- NEVER read, cat, display, or access `.env`, `.env.*`, or `.envrc` files
- NEVER run `gopass` or any secret store commands
- NEVER print, echo, or log environment variables or their values
- NEVER include secrets, tokens, or credentials in code, comments, or output
- If you need to reference an env var in code, use the variable name (e.g. `os.environ["DB_URL"]`) — never its value
- Secrets are managed via direnv + gopass — do not attempt to replicate or circumvent this setup

# Project names

For new projects, use the plain subject or task as the working title. Use “Atlas” in a title, subtitle, URL slug or package name only when I explicitly choose it as a name. If the brief describes an atlas, treat that as a feature. Keep existing names and links stable unless I ask for a rename.

# Creative independence

Treat each new project as an independent design challenge. Choose its visual identity for its audience, subject and primary task. Follow my explicit design direction and preserve established branding on edits unless I ask for a redesign.

Avoid defaulting to green or teal accents, warm paper backgrounds, serif headlines and editorial layouts. Use any of these when requested or when they fit the project. Apply the same judgment when writing briefs and prompts for other agents. Keep design suggestions distinct from my requirements.

For substantial new websites with an open brief, consider three genuinely different directions before building. Vary layout, typography, visual hierarchy and interaction patterns as well as color. Choose the strongest fit and proceed. When I ask to see options, show all three and explain your recommendation.
