@echo off
echo 正在生成静态网站...
echo 如果遇到模块错误，请使用系统Python运行

REM 尝试使用系统Python 3.12
if exist "C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe" (
    echo 使用系统Python 3.12...
    "C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe" generate_site.py
) else (
    echo 未找到系统Python 3.12，尝试使用默认Python...
    python generate_site.py
)

pause