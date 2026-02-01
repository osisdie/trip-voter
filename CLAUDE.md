# CLAUDE.md

## Project Overview

Annual trip voting system. `trip/` contains the Python HTML generator, `.env` config for Google Form integration, and the generated `vote.html`.

## Key Conventions

- **Language**: UI and trip docs are in Traditional Chinese (繁體中文)
- **No external Python deps**: Uses only stdlib (`urllib`, `json`, `re`, `pathlib`, `os`)
- **Config via .env**: Google Form URLs/entry IDs loaded by a custom `.env` parser in each generator script (no `python-dotenv`)
- **Generated files**: `vote.html` is generated - edit `generate_vote_html.py` instead

## Directory Layout

- `trip/` - Vote page code, config, generated HTML
- `docs/` - Trip planning research, Google Form setup guides
- `scripts/` - Deployment (ngrok, GKE), Google Apps Script
- `output/` - Gitignored build artifacts and traces

## Development Workflow

1. Edit `generate_vote_html.py` to change vote page content/layout
2. Run `python3 trip/generate_vote_html.py` to regenerate `vote.html`
3. Test locally: `bash scripts/serve_ngrok.sh`
4. Deploy to GKE: `bash scripts/k8s/gke_deploy.sh`

## Security

- Never commit `.env`, `*.key`, or `*.log` files
- Credential templates: `.env.example`, `ngrok.key.example`
