@echo off
rem Copy this file to envvars.bat and fill in your own SMTP settings.
rem envvars.bat is in .gitignore, so your password is never committed.
set SMTP_HOST=in-v3.mailjet.com
set SMTP_PORT=587
set SMTP_USER=<your API key>
set SMTP_PASSWORD=<your secret key>

rem Start aimms from this window, so it sees the variables above.
start "" "%~dp0AIMMS-project\413_sending_email\413_sending_email.aimms"
