import importlib
import os
import sys

print(f"Python executable: {sys.executable}")
print(f"Python version:    {sys.version.split()[0]}")
print(f"WEBOTS_HOME:       {os.environ.get('WEBOTS_HOME', '(no definida)')}")
print(f"PYTHONPATH:        {os.environ.get('PYTHONPATH', '(no definida)')}")

ok = True
if sys.version_info[:2] != (3, 9):
    print("[ERROR] Webots R2021a requiere Python 3.9.x (64 bits).")
    ok = False

for mod in ("controller", "six", "numpy", "scipy"):
    try:
        m = importlib.import_module(mod)
        print(f"[OK] {mod}: {getattr(m, '__file__', 'cargado')}")
    except Exception as exc:
        print(f"[ERROR] {mod}: {exc}")
        ok = False

print("\nENTORNO_OK" if ok else "\nENTORNO_INCOMPLETO: revisa los errores anteriores.")
sys.exit(0 if ok else 1)