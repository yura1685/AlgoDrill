@echo off
rem Find pypy3 / pypy / py / python (in this order) and run judge.py with it.
for %%P in (pypy3 pypy py python) do (
  where %%P >nul 2>nul && (
    %%P "%~dp0judge.py" %*
    goto :eof
  )
)
echo Python or PyPy was not found.
exit /b 1
