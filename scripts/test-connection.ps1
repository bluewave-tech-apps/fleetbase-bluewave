# ==============================================================================
# FLEETBASE HEALTH & DIAGNOSTIC TEST RUNNER
# ==============================================================================

Write-Host "`n====> 1. Checking Docker Compose Services State:" -ForegroundColor Cyan
docker compose ps

Write-Host "`n====> 2. Testing MySQL Database Connection:" -ForegroundColor Cyan
docker compose exec -T database mysqladmin ping -h localhost

Write-Host "`n====> 3. Testing Redis Cache Connection:" -ForegroundColor Cyan
docker compose exec -T cache redis-cli ping

Write-Host "`n====> 4. Testing MinIO S3 Service (Port 9000):" -ForegroundColor Cyan
try {
    $minioRes = Invoke-WebRequest -Uri "http://localhost:9000/minio/health/live" -UseBasicParsing -TimeoutSec 5
    Write-Host "MinIO S3 Health: OK (Status $($minioRes.StatusCode))" -ForegroundColor Green
} catch {
    Write-Host "MinIO S3 Health Check: $($_.Exception.Message)" -ForegroundColor Yellow
}

Write-Host "`n====> 5. Testing Fleetbase API / HTTPD Service (Port 8000):" -ForegroundColor Cyan
try {
    $apiRes = Invoke-WebRequest -Uri "http://localhost:8000" -UseBasicParsing -TimeoutSec 5
    Write-Host "Fleetbase API Endpoint: OK (Status $($apiRes.StatusCode))" -ForegroundColor Green
} catch {
    Write-Host "Fleetbase API Endpoint Check: $($_.Exception.Message)" -ForegroundColor Yellow
}

Write-Host "`n====> 6. Testing SocketCluster WebSocket Listener (Port 38000):" -ForegroundColor Cyan
try {
    $socketRes = Invoke-WebRequest -Uri "http://localhost:38000" -UseBasicParsing -TimeoutSec 5
    Write-Host "SocketCluster: OK (Status $($socketRes.StatusCode))" -ForegroundColor Green
} catch {
    Write-Host "SocketCluster Check: $($_.Exception.Message)" -ForegroundColor Yellow
}

Write-Host "`n====> 7. Checking Extension Migrations Status:" -ForegroundColor Cyan
docker compose exec -T application php artisan migrate:status

