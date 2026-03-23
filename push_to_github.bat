@echo off
cd /d "C:\Users\bgopi\OneDrive\Desktop\ayurveda consultation"

echo Checking git status...
git status

echo.
echo Adding files...
git add -A

echo.
echo Committing changes...
git commit -m "Fix critical bugs: admin URLs, rating field, and register models

- Fix invalid admin.site.core_admin reference in urls.py
- Fix DecimalField validation for rating (max_digits 2->3)
- Register Doctor, Appointment, Question, Answer models in admin
- Add run_server.bat for easy server startup
- Code is now runnable

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"

echo.
echo Pushing to GitHub...
git push

echo.
echo Done! Changes pushed to GitHub.
pause
