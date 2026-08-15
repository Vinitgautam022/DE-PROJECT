import sys, traceback

print('executable:', sys.executable)
print('sys.path:')
for p in sys.path:
    print(' ', p)

try:
    import pyspark
    print('pyspark import OK; version:', getattr(pyspark, '__version__', 'unknown'))
except Exception:
    print('pyspark import failed:')
    traceback.print_exc()
