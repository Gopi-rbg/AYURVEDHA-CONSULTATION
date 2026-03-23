@echo off
cd /d "C:\Users\bgopi\OneDrive\Desktop\ayurveda consultation"
call venv\Scripts\activate.bat
python manage.py migrate
python manage.py runserver
pause
