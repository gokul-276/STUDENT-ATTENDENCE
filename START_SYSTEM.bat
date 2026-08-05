@echo off
title Student Attendance System - Single Launcher
color 0A
echo ========================================================
echo  STARTING STUDENT ATTENDANCE SYSTEM (FACE & VOICE)
echo ========================================================
echo.

cd /d "%~dp0"
python run_app.py

pause
