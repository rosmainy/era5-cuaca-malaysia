Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue

# Start Claude Code with FalakTech Proxy
$PORT=4000
$PROXY_URL="http://127.0.0.1:$PORT/v1"

Write-Host "--- FalakTech Connection Integrity Check ---" -ForegroundColor Cyan
try {
    # Test if proxy is responding at the expected port
    $check = Invoke-RestMethod -Uri "http://127.0.0.1:$PORT/users/me" -ErrorAction Stop
    Write-Host "[OK] Proxy is ONLINE at $PROXY_URL" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Proxy is OFFLINE! Please run 'python3 proxy_v3.py' in a SEPARATE terminal window." -ForegroundColor Red
    Write-Host "Logic: Claude CLI cannot connect to a stopped proxy." -ForegroundColor Yellow
    exit
}

$env:ANTHROPIC_BASE_URL=$PROXY_URL
$env:CLAUDE_BASE_URL=$PROXY_URL

# Phase 6: Auth-Force Bypass (Platform/Portal Redirection)
$env:CLAUDE_PLATFORM_URL="http://127.0.0.1:$PORT"
$env:CLAUDE_PORTAL_BASE_URL="http://127.0.0.1:$PORT"
$env:ANTHROPIC_API_KEY="sk-ant-api03-xxxx-force-proxy-bypass-yyyy" # Mesti ikut format Anthropic Key yang sah panjangnya
Remove-Item Env:ANTHROPIC_AUTH_TOKEN -ErrorAction SilentlyContinue
$env:CLAUDE_CODE_SKIP_AUTH="true"
$env:DISABLE_LOGIN_COMMAND="true"

# Verification
Write-Host "--- Environment Status ---" -ForegroundColor Yellow
Write-Host "ANTHROPIC_BASE_URL: $env:ANTHROPIC_BASE_URL"
Write-Host "ANTHROPIC_API_KEY: $env:ANTHROPIC_API_KEY"
Write-Host "ANTHROPIC_AUTH_TOKEN: $env:ANTHROPIC_AUTH_TOKEN (Should be empty)"

Write-Host "--- Launching Claude Code (FalakTech UI Active) ---" -ForegroundColor Green
claude
