@echo off
rem Портативный запуск: работает без установки пакета и изменения PATH.
setlocal
set "PYTHONPATH=%~dp0..\src;%PYTHONPATH%"
python -m arglab %*
