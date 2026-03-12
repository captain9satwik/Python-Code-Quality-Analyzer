"""
Enhanced Data Collection - Get to 100+ Files Per Category
This script aggressively expands your dataset to 100+ good and 100+ bad files.
"""

import os
import shutil
import sys
from pathlib import Path


def find_python_lib():
    """Find Python's standard library location"""
    lib_dir = Path(sys.prefix) / 'Lib'
    
    if not lib_dir.exists():
        lib_dir = Path(sys.base_prefix) / 'Lib'
    
    if not lib_dir.exists():
        print("❌ Could not find Python standard library")
        return None
    
    return lib_dir


def collect_all_stdlib_files(lib_dir, dest_dir, target_count=100):
    """Aggressively collect Python files from standard library"""
    os.makedirs(dest_dir, exist_ok=True)
    
    print(f"  🔍 Scanning Python standard library for .py files...")
    
    collected_files = []
    
    # Walk through the entire Lib directory
    for root, dirs, files in os.walk(lib_dir):
        # Skip test directories and private modules
        dirs[:] = [d for d in dirs if not d.startswith('_') and d not in ['test', 'tests', '__pycache__']]
        
        for file in files:
            if file.endswith('.py') and not file.startswith('_'):
                source_path = Path(root) / file
                
                # Create a unique filename based on the path
                relative_path = source_path.relative_to(lib_dir)
                unique_name = str(relative_path).replace(os.sep, '_')
                dest_path = Path(dest_dir) / unique_name
                
                # Skip if already exists
                if dest_path.exists():
                    continue
                
                # Skip very large files (over 500KB)
                try:
                    if source_path.stat().st_size > 500000:
                        continue
                except:
                    continue
                
                # Copy the file
                try:
                    shutil.copy2(source_path, dest_path)
                    collected_files.append(unique_name)
                    print(f"    ✓ Copied: {unique_name}")
                    
                    if len(collected_files) >= target_count:
                        break
                except Exception as e:
                    continue
        
        if len(collected_files) >= target_count:
            break
    
    return len(collected_files)


def generate_comprehensive_bad_code(dest_dir, target_count=100):
    """Generate many varied bad code examples"""
    os.makedirs(dest_dir, exist_ok=True)
    
    # Count existing files
    existing = len(list(Path(dest_dir).glob('*.py')))
    needed = target_count - existing
    
    if needed <= 0:
        print(f"  Already have {existing} files!")
        return 0
    
    print(f"  📝 Generating {needed} bad code files...")
    
    # Many bad code templates
    templates = []
    
    # Category 1: File operations without error handling (10 variations)
    for i in range(10):
        templates.append(f"""
f=open('file_{i}.txt','r')
d=f.read()
f.close()
l=d.split('\\n')
c=0
for x in l:
    c=c+1
print(c)
""")
    
    # Category 2: Database without error handling (10 variations)
    for i in range(10):
        templates.append(f"""
import sqlite3
c=sqlite3.connect('db_{i}.db')
cur=c.cursor()
cur.execute("SELECT * FROM table_{i}")
r=cur.fetchall()
print(r)
c.close()
""")
    
    # Category 3: Single letter variables (10 variations)
    for i in range(10):
        templates.append(f"""
a={i+1}
b={i+2}
c={i+3}
d=a+b
e=c*d
f=e-{i+5}
print(f)
""")
    
    # Category 4: Magic numbers everywhere (10 variations)
    for i in range(10):
        templates.append(f"""
x=[{i+1},{i+2},{i+3},{i+4},{i+5},{i+10},{i+20},{i+30}]
y=[]
for z in x:
    if z>{i+5} and z<{i+25}:
        y.append(z*{i+2})
print(sum(y))
""")
    
    # Category 5: No functions, procedural spaghetti (10 variations)
    for i in range(10):
        templates.append(f"""
d=[{i},{i+1},{i+2},{i+3},{i+4}]
s=0
for x in d:
    s=s+x
m=s/len(d)
n=[]
for x in d:
    if x>m:
        n.append(x)
print(len(n))
""")
    
    # Category 6: Hardcoded paths (10 variations)
    for i in range(10):
        templates.append(f"""
p='C:\\\\Users\\\\user\\\\file{i}.txt'
f=open(p,'r')
d=f.read()
f.close()
print(len(d))
""")
    
    # Category 7: No validation (10 variations)
    for i in range(10):
        templates.append(f"""
def calc(x):
    return x*{i+10}+{i+5}
v={i+1}
r=calc(v)
print(r)
""")
    
    # Category 8: Copy-paste code (10 variations)
    for i in range(10):
        templates.append(f"""
x={i+1}
y=x*2
print(y)
x={i+2}
y=x*2
print(y)
x={i+3}
y=x*2
print(y)
""")
    
    # Category 9: Global variables (10 variations)
    for i in range(10):
        templates.append(f"""
x={i+10}
y={i+20}
def a():
    global x,y
    x=x+{i}
    y=y-{i}
a()
print(x,y)
""")
    
    # Category 10: Poor naming (10 variations)
    for i in range(10):
        templates.append(f"""
def f(a,b):
    return a+b
def g(a,b):
    return a*b
x={i+1}
y={i+2}
z=f(x,y)
w=g(z,{i+3})
print(w)
""")
    
    # Generate files
    generated = 0
    
    for i in range(needed):
        template_idx = i % len(templates)
        code = templates[template_idx]
        
        filename = f"bad_gen_{i+1:03d}.py"
        filepath = Path(dest_dir) / filename
        
        # Add some variation to avoid exact duplicates
        code_with_variation = code.replace("print(", f"# Generated {i}\nprint(")
        
        with open(filepath, 'w') as f:
            f.write(code_with_variation.strip())
        
        generated += 1
        
        if (i + 1) % 10 == 0:
            print(f"    ✓ Generated {i+1}/{needed} files...")
    
    return generated


def main():
    print("=" * 70)
    print("ENHANCED DATA COLLECTION - TARGET: 100+ FILES PER CATEGORY")
    print("=" * 70)
    print("\nThis script will:")
    print("  1. Scan your ENTIRE Python standard library")
    print("  2. Collect up to 100 good code files")
    print("  3. Generate up to 100 bad code files")
    print("  4. Give you a robust dataset of 200+ total files!")
    print("\n⚠ This may take 1-2 minutes")
    print("=" * 70)
    
    # Find Python library
    lib_dir = find_python_lib()
    if not lib_dir:
        return
    
    print(f"\n📂 Python library: {lib_dir}")
    
    choice = input("\nProceed? (y/n): ").strip().lower()
    if choice != 'y':
        print("Cancelled.")
        return
    
    # Collect good code
    print("\n" + "=" * 70)
    print("STEP 1: COLLECTING GOOD CODE (TARGET: 100 FILES)")
    print("=" * 70)
    good_count = collect_all_stdlib_files(lib_dir, 'data/good_code', target_count=100)
    print(f"\n✓ Collected {good_count} new good code files")
    
    # Generate bad code
    print("\n" + "=" * 70)
    print("STEP 2: GENERATING BAD CODE (TARGET: 100 FILES)")
    print("=" * 70)
    bad_count = generate_comprehensive_bad_code('data/bad_code', target_count=100)
    print(f"\n✓ Generated {bad_count} new bad code files")
    
    # Summary
    total_good = len(list(Path('data/good_code').glob('*.py')))
    total_bad = len(list(Path('data/bad_code').glob('*.py')))
    
    print("\n" + "=" * 70)
    print("🎉 COLLECTION COMPLETE!")
    print("=" * 70)
    print(f"\n📊 FINAL DATASET:")
    print(f"   Good code files: {total_good}")
    print(f"   Bad code files:  {total_bad}")
    print(f"   TOTAL SAMPLES:   {total_good + total_bad}")
    print("\n" + "=" * 70)
    
    if total_good + total_bad >= 150:
        print("✅ EXCELLENT! You have a substantial dataset!")
    elif total_good + total_bad >= 100:
        print("✅ GOOD! You have enough data for robust training!")
    else:
        print("⚠ Consider collecting more data for better results")
    
    print("\n" + "=" * 70)
    print("NEXT STEPS:")
    print("=" * 70)
    print("1. Run: python 2_extract_features.py  (analyze all files)")
    print("2. Run: python 3_train_model.py       (train on larger dataset)")
    print("3. Run: python 4_test_model.py        (test improved model)")
    print("=" * 70)
    print("\nExpected improvements:")
    print("  • More robust model")
    print("  • Better generalization")
    print("  • 85-95% accuracy (more realistic than 100%)")
    print("  • Handles diverse coding styles")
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
