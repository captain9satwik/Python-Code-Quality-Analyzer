"""
Simple Data Collection - Expand from Python Standard Library
This script copies more files from your Python installation to expand the dataset.
"""

import os
import shutil
import sys
from pathlib import Path


def find_python_lib():
    """Find Python's standard library location"""
    # Get Python's lib directory
    lib_dir = Path(sys.prefix) / 'Lib'
    
    if not lib_dir.exists():
        # Try alternate location
        lib_dir = Path(sys.base_prefix) / 'Lib'
    
    if not lib_dir.exists():
        print("❌ Could not find Python standard library")
        print(f"Searched: {lib_dir}")
        return None
    
    return lib_dir


def collect_stdlib_files(lib_dir, dest_dir, target_count=50):
    """Collect Python files from standard library"""
    os.makedirs(dest_dir, exist_ok=True)
    
    # Good modules to collect from
    good_modules = [
        'random.py', 'datetime.py', 'collections.py', 'functools.py',
        'itertools.py', 'pathlib.py', 'typing.py', 'dataclasses.py',
        'enum.py', 'decimal.py', 'fractions.py', 'statistics.py',
        'string.py', 'textwrap.py', 're.py', 'difflib.py',
        'abc.py', 'contextlib.py', 'copy.py', 'pprint.py',
        'warnings.py', 'weakref.py', 'inspect.py', 'ast.py',
        'dis.py', 'pickle.py', 'shelve.py', 'sqlite3/__init__.py',
        'json/__init__.py', 'json/encoder.py', 'json/decoder.py',
        'urllib/request.py', 'urllib/parse.py',
        'email/message.py', 'email/parser.py',
        'http/client.py', 'xml/etree/ElementTree.py',
        'argparse.py', 'configparser.py', 'logging/__init__.py',
        'unittest/__init__.py', 'threading.py', 'queue.py',
        'socket.py', 'os.py', 'sys.py', 'io.py',
    ]
    
    copied = 0
    
    for module in good_modules:
        if copied >= target_count:
            break
        
        source = lib_dir / module
        
        if source.exists() and source.is_file():
            # Create a unique name
            if '/' in module:
                filename = module.replace('/', '_')
            else:
                filename = module
            
            dest = Path(dest_dir) / filename
            
            # Don't overwrite existing files
            if not dest.exists():
                try:
                    shutil.copy2(source, dest)
                    print(f"  ✓ Copied: {filename}")
                    copied += 1
                except Exception as e:
                    print(f"  ⚠ Error copying {module}: {e}")
    
    return copied


def generate_more_bad_examples(dest_dir, target_count=50):
    """Generate additional bad code examples"""
    os.makedirs(dest_dir, exist_ok=True)
    
    # Count existing bad files
    existing = len(list(Path(dest_dir).glob('*.py')))
    needed = target_count - existing
    
    if needed <= 0:
        print(f"  Already have {existing} files, no more needed")
        return 0
    
    bad_templates = [
        # Template 1: No error handling file operations
        """
f=open('{path}','r')
d=f.read()
f.close()
l=d.split('\\n')
c=0
for i in l:
    c=c+1
print(c)
""",
        
        # Template 2: Hardcoded database connection
        """
import sqlite3
c=sqlite3.connect('{db}')
cur=c.cursor()
cur.execute("SELECT * FROM users")
r=cur.fetchall()
for i in r:
    print(i)
c.close()
""",
        
        # Template 3: No validation input processor
        """
def p(x):
    return x*{num1}+{num2}
d=[{num3},{num4},{num5},{num6},{num7}]
r=[]
for i in d:
    r.append(p(i))
print(sum(r))
""",
        
        # Template 4: Global variables everywhere
        """
x={val1}
y={val2}
z={val3}
def a():
    global x,y,z
    x=x+{val4}
    y=y*{val5}
    z=z-{val6}
a()
print(x,y,z)
""",
        
        # Template 5: Massive if-elif chain
        """
def c(x):
    if x=={n1}:
        return {n2}
    elif x=={n3}:
        return {n4}
    elif x=={n5}:
        return {n6}
    elif x=={n7}:
        return {n8}
    else:
        return {n9}
for i in range({n10}):
    print(c(i))
""",
        
        # Template 6: String manipulation chaos
        """
s='{text}'
s1=s.upper()
s2=s.lower()
s3=s.replace('{c1}','{c2}')
s4=s.replace('{c3}','{c4}')
print(s1,s2,s3,s4)
""",
        
        # Template 7: List operations with magic numbers
        """
l=[{n1},{n2},{n3},{n4},{n5},{n6},{n7},{n8}]
n=[]
for x in l:
    if x>{t1} and x<{t2}:
        n.append(x*{m})
print(sum(n))
""",
        
        # Template 8: Dict operations repetitive
        """
d={{'a':{v1},'b':{v2},'c':{v3}}}
print(d['a'])
print(d['b'])
print(d['c'])
s=0
for k in d:
    s=s+d[k]
print(s)
""",
        
        # Template 9: Function with too many parameters
        """
def f(a,b,c,d,e,f,g,h):
    return a+b+c+d+e+f+g+h
x=f({n1},{n2},{n3},{n4},{n5},{n6},{n7},{n8})
print(x)
""",
        
        # Template 10: No functions, all procedural
        """
d=[{n1},{n2},{n3},{n4},{n5}]
s=0
for i in d:
    s=s+i
m=s/len(d)
n=[]
for i in d:
    if i>m:
        n.append(i)
print(len(n))
""",
    ]
    
    generated = 0
    
    for i in range(needed):
        template_idx = i % len(bad_templates)
        template = bad_templates[template_idx]
        
        # Fill in the template with values - FIXED: Added n10=10+i
        code = template.format(
            path=f'file{i}.txt',
            db=f'database{i}.db',
            num1=10+i, num2=5+i, num3=1+i, num4=2+i, num5=3+i,
            num6=4+i, num7=5+i, num8=6+i, num9=7+i, num10=8+i,
            val1=100+i, val2=200+i, val3=300+i, val4=10+i,
            val5=2, val6=50+i,
            n1=1+i, n2=2+i, n3=3+i, n4=4+i, n5=5+i,
            n6=6+i, n7=7+i, n8=8+i, n9=9+i, n10=10+i,  # ← FIXED: Added n10
            text=f'sample text {i}',
            c1='a', c2='b', c3='c', c4='d',
            t1=10+i, t2=50+i, m=2+i,
            v1=10+i, v2=20+i, v3=30+i
        )
        
        filename = f"bad_auto_{i+1:03d}.py"
        filepath = Path(dest_dir) / filename
        
        with open(filepath, 'w') as f:
            f.write(code)
        
        print(f"  ✓ Generated: {filename}")
        generated += 1
    
    return generated


def main():
    print("=" * 70)
    print("SIMPLE DATA COLLECTION - EXPAND YOUR DATASET")
    print("=" * 70)
    print("\nThis script will:")
    print("  1. Copy 50 more Python files from your standard library")
    print("  2. Generate 50 more bad code examples")
    print("  3. Expand dataset to 100+ files (from current 40)")
    print("\n✓ No internet required - uses local files only!")
    print("=" * 70)
    
    # Find Python library
    lib_dir = find_python_lib()
    if not lib_dir:
        return
    
    print(f"\n📂 Found Python library at: {lib_dir}")
    
    choice = input("\nProceed? (y/n): ").strip().lower()
    if choice != 'y':
        print("Cancelled.")
        return
    
    # Collect good code
    print("\n" + "=" * 70)
    print("STEP 1: COLLECTING GOOD CODE FROM PYTHON STDLIB")
    print("=" * 70)
    good_count = collect_stdlib_files(lib_dir, 'data/good_code', target_count=50)
    print(f"\n✓ Collected {good_count} good code files")
    
    # Generate bad code
    print("\n" + "=" * 70)
    print("STEP 2: GENERATING BAD CODE EXAMPLES")
    print("=" * 70)
    bad_count = generate_more_bad_examples('data/bad_code', target_count=50)
    print(f"\n✓ Generated {bad_count} bad code files")
    
    # Summary
    total_good = len(list(Path('data/good_code').glob('*.py')))
    total_bad = len(list(Path('data/bad_code').glob('*.py')))
    
    print("\n" + "=" * 70)
    print("COLLECTION COMPLETE!")
    print("=" * 70)
    print(f"\n📊 Dataset Summary:")
    print(f"   Good code files: {total_good}")
    print(f"   Bad code files:  {total_bad}")
    print(f"   Total samples:   {total_good + total_bad}")
    print("\n" + "=" * 70)
    print("NEXT STEPS:")
    print("=" * 70)
    print("1. Run: python 2_extract_features.py  (re-extract with more data)")
    print("2. Run: python 3_train_model.py       (retrain improved model)")
    print("3. Run: python 4_test_model.py        (test predictions)")
    print("=" * 70)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nCancelled by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
