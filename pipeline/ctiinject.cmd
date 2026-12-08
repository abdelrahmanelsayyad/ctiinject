@echo off
rem Runs the pipeline with the project's own Python environment, from any folder.
rem Example:  ctiinject status
"%~dp0.venv\Scripts\python.exe" -m ctiinject %*
