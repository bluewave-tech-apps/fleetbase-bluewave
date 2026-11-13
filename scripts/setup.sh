#!/usr/bin/env bash
# ==============================================================================
# FLEETBASE AUTOMATED SETUP SCRIPT (Bash / Linux / macOS)
# ==============================================================================
# Services: Core API, Console, Fleet-Ops, Storefront, Pallet, Ledger, MinIO, MySQL, Redis, Sockets
# ==============================================================================

set -eo pipefail

info()    { echo -e "\033[0;36mℹ \033[0m$*"; }
success() { echo -e "\033[0;32m✔ \033[0m$*"; }
warn()    { echo -e "\033[1;33m⚠ \033[0m$*"; }
error()   { echo -e "\033[0;31m✖ \033[0m$*" >&2; }

# 1. Pre-flight Checks
info "Checking prerequisites (docker, git)..."
command -v docker >/dev/null 2>&1 || { error "Docker is required but not installed."; exit 1; }
command -v git >/dev/null 2>&1 || { error "Git is required but not installed."; exit 1; }
success "Prerequisites verified."

# 2. Environment Configuration
info "Checking environment configuration..."
if [ ! -f .env ]; then
    if [ -f .env.example ]; then
        cp .env.example .env
        success "Created .env from .env.example"
    else
        error ".env.example not found!"
        exit 1
    fi
fi

mkdir -p api
touch api/.env
success "api/.env present."

# 3. MinIO S3 Storage Directory
info "Ensuring MinIO persistent storage directory exists..."
mkdir -p docker/minio/data/fleetbase
success "MinIO storage directory ready."

# 4. Check Extension Submodules
info "Checking extension submodules..."
for pkg in fleetops storefront pallet ledger; do
    if [ ! -d "packages/$pkg" ] || [ -z "$(ls -A packages/$pkg 2>/dev/null)" ]; then
        warn "Submodule packages/$pkg is empty. Initializing..."
        git submodule update --init "packages/$pkg"
    fi
done
success "All extension submodules present."

# 5. Extension Linking Status
if [ -f scripts/package-linker.mjs ]; then
    node scripts/package-linker.mjs status || true
fi

# 6. Launch Core Services
info "Starting Fleetbase Docker Compose containers..."
docker compose up -d database cache minio minio-init socket application queue scheduler httpd
success "Containers triggered."

# 7. Wait for Database
info "Waiting for MySQL database to become healthy..."
until docker compose exec -T database mysqladmin ping -h localhost --silent >/dev/null 2>&1; do
    sleep 3
    echo -n "."
done
echo
success "Database is ready."

# 8. Run Migrations & Deploy Script
info "Executing Fleetbase deploy script and extension migrations..."
docker compose exec -T application bash -c "./deploy.sh"
success "Migrations and bootstrap complete."

echo
echo "======================================================================"
echo "  FLEETBASE SYSTEM READY"
echo "======================================================================"
echo "  Console UI:             http://localhost:4200"
echo "  API / Octane:           http://localhost:8000"
echo "  SocketCluster:          ws://localhost:38000"
echo "  MinIO S3 API:           http://localhost:9000"
echo "  MinIO Web Console:      http://localhost:9001 (Credentials: MINIO_ROOT_USER / MINIO_ROOT_PASSWORD in .env)"
echo "  Database (MySQL 8):     localhost:3306 (DB: fleetbase)"
echo "  Redis (Cache/Queues):   localhost:6379"
echo ""
echo "  Enabled Modules:"
echo "    - Fleet-Ops:   Dispatching, real-time GPS tracking & telematics"
echo "    - Storefront:  Headless e-commerce & direct order-to-delivery"
echo "    - Pallet:      Warehouse & inventory management system (WMS)"
echo "    - Ledger:      Double-entry accounting, invoicing & wallets"
echo "======================================================================"

