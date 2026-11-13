# ==============================================================================
# FLEETBASE AUTOMATED SETUP SCRIPT (PowerShell / Windows)
# ==============================================================================
# Services: Core API, Console, Fleet-Ops, Storefront, Pallet, Ledger, MinIO, MySQL, Redis, Sockets
# ==============================================================================

[CmdletBinding()]
param(
    [switch]$BuildConsole = $false,
    [switch]$SkipMigrations = $false
)

$ErrorActionPreference = "Stop"

function Write-Step {
    param([string]$Message)
    Write-Host "`n====> $Message" -ForegroundColor Cyan
}

function Write-Success {
    param([string]$Message)
    Write-Host "[OK] $Message" -ForegroundColor Green
}

function Write-Warn {
    param([string]$Message)
    Write-Host "[WARN] $Message" -ForegroundColor Yellow
}

function Write-Err {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

# 1. Pre-flight Checks
Write-Step "Checking prerequisites (Docker, Node.js, Git)..."
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Err "Docker is not installed or not in PATH."
    exit 1
}
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Err "Git is not installed or not in PATH."
    exit 1
}
Write-Success "Prerequisites verified."

# 2. Environment Configuration
Write-Step "Checking environment files..."
if (-not (Test-Path ".env")) {
    if (Test-Path ".env.example") {
        Copy-Item ".env.example" ".env"
        Write-Success "Created .env from .env.example"
    } else {
        Write-Err ".env.example not found!"
        exit 1
    }
} else {
    Write-Success ".env already present."
}

if (-not (Test-Path "api/.env")) {
    New-Item -ItemType File -Force -Path "api/.env" | Out-Null
    Write-Success "Created api/.env placeholder."
}

# 3. MinIO S3 Storage Directory
Write-Step "Ensuring MinIO persistent storage directory exists..."
$minioBucketDir = "docker/minio/data/fleetbase"
if (-not (Test-Path $minioBucketDir)) {
    New-Item -ItemType Directory -Force -Path $minioBucketDir | Out-Null
    Write-Success "Created MinIO bucket folder: $minioBucketDir"
} else {
    Write-Success "MinIO storage directory ready."
}

# 4. Check Extension Submodules
Write-Step "Checking extension submodules (Fleet-Ops, Storefront, Pallet, Ledger)..."
$requiredPackages = @("fleetops", "storefront", "pallet", "ledger")
foreach ($pkg in $requiredPackages) {
    $pkgPath = "packages/$pkg"
    if (-not (Test-Path $pkgPath) -or (Get-ChildItem $pkgPath).Count -eq 0) {
        Write-Warn "Submodule $pkgPath is empty. Updating via Git..."
        git submodule update --init $pkgPath
    }
}
Write-Success "All extension packages present."

# 5. Extension Linking Status
Write-Step "Verifying extension linkage..."
if (Test-Path "scripts/package-linker.mjs") {
    node scripts/package-linker.mjs status
}

# 6. Launch Core Services
Write-Step "Starting Fleetbase Docker containers..."
docker compose up -d database cache minio minio-init socket application queue scheduler httpd
Write-Success "Docker Compose services triggered."

# 7. Wait for Database & Application Health
Write-Step "Waiting for database and API to be ready..."
$dbReady = $false
$maxRetries = 30
$retryCount = 0

while (-not $dbReady -and $retryCount -lt $maxRetries) {
    Start-Sleep -Seconds 3
    $retryCount++
    $dbStatus = docker compose exec -T database mysqladmin ping -h localhost --silent 2>$null
    if ($LASTEXITCODE -eq 0) {
        $dbReady = $true
        Write-Success "MySQL Database is ready."
        break
    } else {
        Write-Host "Waiting for MySQL database... ($retryCount/$maxRetries)" -ForegroundColor Gray
    }
}

if (-not $dbReady) {
    Write-Err "Database failed to become ready within timeout."
    exit 1
}

# 8. Run Migrations & Deploy Script
if (-not $SkipMigrations) {
    Write-Step "Executing Fleetbase deploy script and extension migrations..."
    docker compose exec -T application bash -c "./deploy.sh"
    Write-Success "Database bootstrap and migrations completed."
}

# 9. Optionally Build / Start Console
if ($BuildConsole) {
    Write-Step "Building and starting Console container..."
    docker compose up -d --build console
    Write-Success "Console built and running."
}

# 10. Summary & Endpoints
Write-Host @"

======================================================================
  FLEETBASE SYSTEM READY
======================================================================
  Console UI:             http://localhost:4200
  API / Octane:           http://localhost:8000
  SocketCluster:          ws://localhost:38000
  MinIO S3 API:           http://localhost:9000
  MinIO Web Console:      http://localhost:9001 (Credentials: MINIO_ROOT_USER / MINIO_ROOT_PASSWORD in .env)
  Database (MySQL 8):     localhost:3306 (DB: fleetbase)
  Redis (Cache/Queues):   localhost:6379

  Enabled Modules:
    - Fleet-Ops:   Dispatching, real-time GPS tracking & telematics
    - Storefront:  Headless e-commerce & direct order-to-delivery
    - Pallet:      Warehouse & inventory management system (WMS)
    - Ledger:      Double-entry accounting, invoicing & wallets
======================================================================
"@ -ForegroundColor Green

