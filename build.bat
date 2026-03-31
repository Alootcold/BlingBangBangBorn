@echo off
chcp 65001 >nul
echo ==========================================
echo Bling-Bang-Bang-Born PyInstaller Build
echo ==========================================
echo.

cd /d "%~dp0"

echo [1/3] Checking dependencies...
python -c "import cv2" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)
echo.

echo [2/3] Cleaning old files...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
echo.

echo [3/3] Building...
python -m pyinstaller BlingBangBangBorn.spec --clean
echo.

if exist "dist\BlingBangBangBorn\BlingBangBangBorn.exe" (
    echo ==========================================
    echo Build SUCCESS!
    echo Location: dist\BlingBangBangBorn\BlingBangBangBorn.exe
    echo ==========================================
) else (
    echo ==========================================
    echo Build may have failed. Check errors above.
    echo ==========================================
)
pause
