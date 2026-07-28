@echo off
setlocal enabledelayedexpansion

cd /d "%~dp0"

echo [1/7] Criando ambiente virtual...
if not exist ".venv" (
  py -m venv .venv
  if errorlevel 1 goto :fail
)

call ".venv\Scripts\activate.bat"
if errorlevel 1 goto :fail

echo [2/7] Atualizando pip...
python -m pip install --upgrade pip
if errorlevel 1 goto :fail

echo [3/7] Instalando dependencias...
python -m pip install -r requirements.txt
if errorlevel 1 goto :fail

echo [4/7] Gerando bases de perguntas...
python scripts\generate_questions.py
if errorlevel 1 goto :fail
python scripts\generate_fixation_content.py
if errorlevel 1 goto :fail

echo [5/7] Executando smoke test...
python scripts\smoke_test.py
if errorlevel 1 goto :fail

echo [6/7] Verificando se o executavel esta em uso...
tasklist /FI "IMAGENAME eq AWS-AIF-Quiz-V2.exe" | find /I "AWS-AIF-Quiz-V2.exe" >nul
if not errorlevel 1 (
  echo.
  echo Feche o AWS-AIF-Quiz-V2.exe antes de compilar novamente.
  echo O arquivo em dist\AWS-AIF-Quiz-V2.exe esta em uso e nao pode ser sobrescrito.
  exit /b 1
)

echo [7/7] Gerando executavel...
pyinstaller --noconfirm --clean aws_aif_quiz.spec
if errorlevel 1 goto :fail

echo [8/8] Validando executavel...
set QT_QPA_PLATFORM=offscreen
"dist\AWS-AIF-Quiz-V2.exe" --self-test
if errorlevel 1 goto :fail

echo.
echo Compilacao concluida com sucesso.
echo Executavel em: dist\AWS-AIF-Quiz-V2.exe
exit /b 0

:fail
echo.
echo Compilacao falhou. Revise as mensagens acima.
exit /b 1
