import sys
import traceback

print('Python executable:', sys.executable)
print('\nsys.path:')
for p in sys.path:
    print(' ', p)

def try_import(name, asname=None):
    try:
        module = __import__(name) if asname is None else __import__(name, fromlist=[asname])
        print(f"\n{name} imported from", getattr(module, '__file__', repr(module)))
    except Exception as e:
        print(f"\n{name} import failed: {type(e).__name__}: {e}")
        traceback.print_exc()

try_import('openai')
try_import('PySimpleGUI')
