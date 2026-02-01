# Changelog

## 2026-01-21 - Initial Implementation

### Features
- Responsive voting web page for 2026 THS annual trip accommodation selection
- Three accommodation candidates with image galleries:
  - 南投水里｜東方海悅輕旅
  - 台中谷關｜波波的家
  - 南投埔里｜臻美蘆 Villa
- Google Form integration for vote collection via `fetch()` with `no-cors` mode
- "查看目前結果" (View Results) button linking to Google Form analytics
- `.env`-based configuration for Google Form URLs and entry IDs (no external dependencies)
- Python HTML generator (`generate_vote_html.py`) with configurable candidates, dates, and form fields
- Google Form field ID extraction script (`get_google_form_ids.py`)

### Deployment
- ngrok-based local hosting script (`serve_ngrok.sh`) with auth token management and cleanup trap
- GKE deployment with Kubernetes manifests: 2-replica nginx deployment, LoadBalancer service, ConfigMap-based HTML injection, `ths` namespace isolation
- Google Apps Script (`Code.gs`) for programmatic Google Form creation

### Documentation
- Google Form setup guide (manual and automated via Apps Script)
- Trip planning docs with accommodation details, pricing, and firefly-watching season info

### Infrastructure
- `.gitignore` covering `.env`, `*.key`, `*.log`, and build outputs
- `.cursorignore` for AI editor security
- `.env.example` and `ngrok.key.example` templates

### Repo Structure
- `trip/` for vote page source, `docs/` for guides, `scripts/` for deployment
