# Fleetbase Customer Portal (Standalone Docker Host)

Standalone Dockerized Ember host application serving `@fleetbase/customer-portal-engine` on its own dedicated port and domain, connected to the `fleetbase-app` backend API and SocketCluster server.

## Local Development (Docker)

1. Ensure `fleetbase-app` is running (`docker compose up -d` in `../fleetbase-app`) so the `fleetbase-app_default` Docker network, API (`http://localhost:8000`), and SocketCluster (`localhost:38000`) are active.
2. Verify `../fleetbase-app/.env` includes `http://localhost:4300` in `FRONTEND_HOSTS`.
3. Review `.env` (copied from `.env.example`) and launch the portal:

```bash
docker compose up -d --build
```

The Customer Portal will be available at:
- Root login / portal: `http://localhost:4300`
- Organization slug URL: `http://localhost:4300/customer-access/<slug>` or `http://localhost:4300/?company=<slug>`
- Healthcheck: `http://localhost:4300/healthz`
- Runtime config: `http://localhost:4300/fleetbase.config.json`

## Runtime Environment Variables

Container startup generates `/usr/share/nginx/html/fleetbase.config.json` dynamically via `nginx/docker-entrypoint.d/40-generate-runtime-config.sh`, allowing the same production image to be promoted across environments without rebuilding:

| Variable | Description | Default |
|---|---|---|
| `API_HOST` | Public Fleetbase API base URL | `http://localhost:8000` |
| `API_NAMESPACE` | Fleetbase internal API namespace | `int/v1` |
| `SOCKETCLUSTER_HOST` | Public SocketCluster hostname | `localhost` |
| `SOCKETCLUSTER_PORT` | Public SocketCluster port | `38000` |
| `SOCKETCLUSTER_PATH` | SocketCluster WebSocket path | `/socketcluster/` |
| `SOCKETCLUSTER_SECURE` | Use `wss://` (`true` in HTTPS prod) | `false` |
| `OSRM_HOST` | OSRM routing engine URL | `https://router.project-osrm.org` |
| `STRIPE_KEY` | Stripe publishable key for portal checkout | `` |
| `PORTAL_COMPANY_SLUG` | Default organization slug / `accessUrlSlug` | `` |
| `CONSOLE_URL` | Optional Console URL for "Back to Console" button | `http://localhost:4200` |
| `DISABLE_RUNTIME_CONFIG` | Disable `/fleetbase.config.json` generation (`true`/`false`) | `false` |

## Production Deployment

1. Copy `.env.prod.example` to `.env.prod` and fill in your real domain and endpoints (`DOMAIN`, `API_HOST`, `SOCKETCLUSTER_HOST`, `CONSOLE_URL`, `STRIPE_KEY`, `ACME_EMAIL`).
2. Ensure `fleetbase-app` is running in production mode (`docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d`) with `DOMAIN` and `FRONTEND_HOSTS=https://portal.<DOMAIN>` configured.
3. Deploy the Customer Portal:

### Option A: Using an existing host reverse proxy (Nginx / Cloudflare / ALB)
Set `PORTAL_BIND_ADDRESS=127.0.0.1` in `.env.prod` and run:

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml --env-file .env.prod up -d --build
```

Use [proxy/nginx.prod.conf.template](proxy/nginx.prod.conf.template) as the template for your edge Nginx server blocks.

### Option B: Using the bundled Caddy automatic-TLS edge proxy
Point DNS records for `portal.<DOMAIN>`, `api.<DOMAIN>`, `socket.<DOMAIN>`, and `<DOMAIN>` to your server and run:

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml --profile proxy --env-file .env.prod up -d --build
```
