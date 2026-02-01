# AI Annual Trip

Event voting system for annual gatherings. Generates responsive web-based voting pages backed by Google Forms, with local (ngrok) and cloud (GKE) deployment options.

## Project Structure

```
trip/               # Vote page source, generated HTML, .env config
docs/               # Trip planning & Google Form setup guides
scripts/            # Deployment (ngrok, GKE) and Apps Script
```

## Tech Stack

- **Python 3** (stdlib only) - HTML generation, Google Form ID extraction
- **Google Forms / Apps Script** - Vote collection and programmatic form creation
- **ngrok** - Local tunneling for sharing vote pages
- **Kubernetes / GKE** - Production deployment (nginx + ConfigMap)
- **HTML/CSS/JS** - Responsive voting UI (Traditional Chinese)

## Quick Start

```bash
# 1. Configure environment
cp trip/.env.example trip/.env
# Edit .env with your Google Form URLs and entry IDs

# 2. Generate vote page
python3 trip/generate_vote_html.py

# 3. Serve locally via ngrok
cp scripts/ngrok.key.example scripts/ngrok.key
# Edit ngrok.key with your authtoken
bash scripts/serve_ngrok.sh
```

## GKE Deployment

```bash
bash scripts/k8s/gke_deploy.sh
```

See [docs/GOOGLE_FORM_SETUP.md](docs/GOOGLE_FORM_SETUP.md) for Google Form configuration details.

## Security

- `.env` files and `*.key` files are gitignored
- See `.env.example` and `ngrok.key.example` for config templates
