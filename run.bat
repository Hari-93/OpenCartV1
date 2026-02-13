@echo off

cd /d D:\PythonProject\OpenCartV1

.venv\Scripts\python -m pytest -s -v -m sanity

pause