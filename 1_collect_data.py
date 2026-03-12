"""
Code Quality Predictor - Step 1: Setup Project Structure
This script creates the necessary folders for our project.
"""

import os

def setup_project_structure():
    """Create all necessary folders for the project"""
    
    # Define folder structure
    folders = [
        'data/good_code',
        'data/bad_code',
        'model',
        'test_samples'
    ]
    
    print("=" * 60)
    print("CODE QUALITY PREDICTOR - PROJECT SETUP")
    print("=" * 60)
    print()
    
    # Create each folder
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"✓ Created folder: {folder}")
    
    print()
    print("=" * 60)
    print("📁 Project structure ready!")
    print("=" * 60)
    print()
    print("NEXT STEPS:")
    print("-" * 60)
    print("1. Add Python files (.py) to 'data/good_code/' folder")
    print("   - These should be well-written code examples")
    print("   - Aim for at least 15-20 files")
    print()
    print("2. Add Python files (.py) to 'data/bad_code/' folder")
    print("   - These should be poorly-written code examples")
    print("   - Aim for at least 15-20 files")
    print()
    print("3. When ready, run the next script: 2_extract_features.py")
    print("=" * 60)
    print()
    
    # Create a sample README file
    readme_content = """# Code Quality Predictor

## Project Structure:
- data/good_code/  - Place high-quality Python files here
- data/bad_code/   - Place low-quality Python files here
- model/           - Trained model will be saved here
- test_samples/    - Place files to test predictions here

## Where to Find Code Samples:

### Good Code:
1. GitHub popular projects (search: "python stars:>1000")
2. Python standard library (C:\\Python3x\\Lib\\)
3. Well-known packages (requests, flask, django)

### Bad Code:
1. Beginner projects on GitHub
2. Code with no documentation
3. Intentionally create bad examples (remove comments, use bad names, etc.)

## Running the Project:
1. python 1_collect_data.py   - Setup folders (already done!)
2. python 2_extract_features.py - Analyze code files
3. python 3_train_model.py    - Train the ML model
4. python 4_test_model.py     - Test predictions
"""
    
    with open('README.md', 'w') as f:
        f.write(readme_content)
    print("✓ Created README.md with instructions")
    print()

if __name__ == "__main__":
    setup_project_structure()
