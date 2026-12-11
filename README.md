# which-win

On Windows, python is sometimes the Microsoft Store alias. which-win prints every PATH hit and which one runs.

```
python which-win.py python
```

```
C:\Users\drc_3\AppData\Local\Programs\Python\Python314\python.exe
C:\Users\drc_3\AppData\Local\Microsoft\WindowsApps\python.exe  windowsapps
C:\Users\drc_3\AppData\Local\Microsoft\WinGet\Packages\PyPy.PyPy.3.11_Microsoft.Winget.Source_8wekyb3d8bbwe\pypy3.11-v8.0.1-win64\python.exe
runs: C:\Users\drc_3\AppData\Local\Programs\Python\Python314\python.exe
```

The first hit is the one Windows runs. A path under WindowsApps is marked windowsapps. Exit code is 1 when the command is not on PATH.

```
python test_which-win.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): The App Execution Alias reparse point, which looks like a file and is not one.
