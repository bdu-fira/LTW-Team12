@echo off
echo Đang khoi tao Git repository...
git init

echo.
echo Đang them tat ca cac file vao commit (BE, FE, DB)...
git add .

echo.
echo Đang tao commit dau tien...
git commit -m "First commit: Toan bo source code BE, FE, DB"

echo.
echo Đang doi ten nhanh thanh main...
git branch -M main

echo.
echo Đang ket noi voi remote repository GitHub...
git remote add origin https://github.com/bdu-fira/LTW-Team12.git

echo.
echo Đang day code len GitHub...
git push -u origin main

echo.
echo Hoan tat! Neu co loi vui long kiem tra lai.
pause
