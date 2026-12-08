@echo off
echo ============================================================
echo  FalakTech Multi-Agent Development Framework
echo  Starting Agent Servers...
echo ============================================================

echo.
echo [1/2] Starting Claude Code Proxy (port 4000)...
start "Claude Code Proxy" powershell -NoExit -Command "cd C:\Users\rosma\github\era5-cuaca-malaysia; .\.venv\Scripts\Activate.ps1; python proxy_v3.py"

timeout /t 2 /nobreak >nul

echo.
echo [2/2] Starting MCP Obsidian Server...
start "MCP Obsidian" powershell -NoExit -Command "cd C:\Users\rosma\github\era5-cuaca-malaysia; obsidian-mcp 'C:\Users\rosma\github\era5-cuaca-malaysia\knowledge'"

echo.
echo ============================================================
echo  Both servers started in separate windows
echo  Keep both windows OPEN during session
echo ============================================================
echo.
echo Press any key to close this launcher...
pause >nul
