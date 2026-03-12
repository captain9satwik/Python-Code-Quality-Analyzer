"""
Code Quality Predictor - Step 4: Test Model
This script uses the trained model to predict code quality of new files.
"""

import os
import sys
import joblib
import pandas as pd
from pathlib import Path

# Import the CodeAnalyzer from step 2
sys.path.append('.')
try:
    from extract_features_module import CodeAnalyzer
except:
    # If import fails, use the embedded version
    import re
    
    class CodeAnalyzer:
        """Analyzes Python code and extracts quality features"""
        
        def __init__(self, filepath):
            self.filepath = filepath
            self.lines = []
            self.code_lines = []
            self.load_file()
            
        def load_file(self):
            """Read the file contents"""
            try:
                with open(self.filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    self.lines = f.readlines()
                self.code_lines = [line for line in self.lines if line.strip()]
            except Exception as e:
                print(f"Error reading {self.filepath}: {e}")
                self.lines = []
                self.code_lines = []
        
        def count_lines(self):
            return len(self.lines)
        
        def count_blank_lines(self):
            return sum(1 for line in self.lines if not line.strip())
        
        def count_comment_lines(self):
            count = 0
            in_multiline_comment = False
            for line in self.lines:
                stripped = line.strip()
                if '"""' in stripped or "'''" in stripped:
                    in_multiline_comment = not in_multiline_comment
                    count += 1
                elif in_multiline_comment:
                    count += 1
                elif stripped.startswith('#'):
                    count += 1
            return count
        
        def comment_ratio(self):
            total = self.count_lines()
            if total == 0:
                return 0
            return self.count_comment_lines() / total
        
        def avg_line_length(self):
            if not self.code_lines:
                return 0
            return sum(len(line) for line in self.code_lines) / len(self.code_lines)
        
        def max_line_length(self):
            if not self.code_lines:
                return 0
            return max(len(line) for line in self.code_lines)
        
        def count_long_lines(self):
            return sum(1 for line in self.code_lines if len(line) > 80)
        
        def max_indentation_depth(self):
            max_depth = 0
            for line in self.code_lines:
                if line.strip():
                    leading_spaces = len(line) - len(line.lstrip())
                    depth = leading_spaces // 4
                    max_depth = max(max_depth, depth)
            return max_depth
        
        def count_functions(self):
            return sum(1 for line in self.code_lines if line.strip().startswith('def '))
        
        def count_classes(self):
            return sum(1 for line in self.code_lines if line.strip().startswith('class '))
        
        def count_control_structures(self):
            count = 0
            for line in self.code_lines:
                stripped = line.strip()
                if (stripped.startswith('if ') or 
                    stripped.startswith('elif ') or 
                    stripped.startswith('else:')):
                    count += 1
            return count
        
        def count_loops(self):
            count = 0
            for line in self.code_lines:
                stripped = line.strip()
                if stripped.startswith('for ') or stripped.startswith('while '):
                    count += 1
            return count
        
        def count_try_except(self):
            return sum(1 for line in self.code_lines if line.strip().startswith('try:'))
        
        def has_docstrings(self):
            content = ''.join(self.lines)
            return 1 if '"""' in content or "'''" in content else 0
        
        def count_single_letter_vars(self):
            pattern = r'^[a-z]=|^[a-z]\s*='
            count = 0
            for line in self.code_lines:
                if re.search(pattern, line.strip()):
                    count += 1
            return count
        
        def count_magic_numbers(self):
            pattern = r'\b\d{2,}\b'
            count = 0
            for line in self.code_lines:
                if not line.strip().startswith('#'):
                    matches = re.findall(pattern, line)
                    count += len(matches)
            return count
        
        def function_lengths(self):
            lengths = []
            current_func_lines = 0
            in_function = False
            
            for line in self.code_lines:
                stripped = line.strip()
                if stripped.startswith('def '):
                    if in_function and current_func_lines > 0:
                        lengths.append(current_func_lines)
                    in_function = True
                    current_func_lines = 0
                elif in_function:
                    if stripped and not stripped.startswith('def ') and not stripped.startswith('class '):
                        current_func_lines += 1
                    elif stripped.startswith('def ') or stripped.startswith('class '):
                        lengths.append(current_func_lines)
                        current_func_lines = 0
                        in_function = stripped.startswith('def ')
            
            if in_function and current_func_lines > 0:
                lengths.append(current_func_lines)
            
            return lengths
        
        def avg_function_length(self):
            lengths = self.function_lengths()
            if not lengths:
                return 0
            return sum(lengths) / len(lengths)
        
        def max_function_length(self):
            lengths = self.function_lengths()
            if not lengths:
                return 0
            return max(lengths)
        
        def count_very_long_functions(self):
            lengths = self.function_lengths()
            return sum(1 for length in lengths if length > 50)
        
        def extract_all_features(self):
            """Extract all features into a dictionary"""
            features = {
                'file_name': os.path.basename(self.filepath),
                'total_lines': self.count_lines(),
                'blank_lines': self.count_blank_lines(),
                'comment_lines': self.count_comment_lines(),
                'comment_ratio': self.comment_ratio(),
                'avg_line_length': self.avg_line_length(),
                'max_line_length': self.max_line_length(),
                'long_lines_count': self.count_long_lines(),
                'max_indentation': self.max_indentation_depth(),
                'num_functions': self.count_functions(),
                'num_classes': self.count_classes(),
                'num_if_else': self.count_control_structures(),
                'num_loops': self.count_loops(),
                'num_try_except': self.count_try_except(),
                'has_docstrings': self.has_docstrings(),
                'single_letter_vars': self.count_single_letter_vars(),
                'magic_numbers': self.count_magic_numbers(),
                'avg_func_length': self.avg_function_length(),
                'max_func_length': self.max_function_length(),
                'very_long_functions': self.count_very_long_functions()
            }
            return features


def load_model():
    """Load the trained model"""
    model_file = 'model/quality_classifier.pkl'
    features_file = 'model/feature_names.pkl'
    
    if not os.path.exists(model_file):
        print("❌ Error: Model not found!")
        print("Please run 3_train_model.py first.")
        return None, None
    
    model = joblib.load(model_file)
    feature_names = joblib.load(features_file)
    
    print("✓ Model loaded successfully!")
    return model, feature_names


def predict_file(filepath, model, feature_names):
    """Predict quality of a single file"""
    
    if not os.path.exists(filepath):
        print(f"❌ Error: File not found: {filepath}")
        return None
    
    # Extract features
    analyzer = CodeAnalyzer(filepath)
    features_dict = analyzer.extract_all_features()
    
    # Convert to DataFrame with correct feature order
    features_df = pd.DataFrame([features_dict])
    features_df = features_df[feature_names]  # Ensure correct order
    
    # Make prediction
    prediction = model.predict(features_df)[0]
    probability = model.predict_proba(features_df)[0]
    
    return {
        'file': os.path.basename(filepath),
        'prediction': 'GOOD' if prediction == 1 else 'BAD',
        'confidence': max(probability) * 100,
        'features': features_dict
    }


def print_prediction(result):
    """Pretty print the prediction result"""
    
    if result is None:
        return
    
    print("\n" + "=" * 70)
    print("PREDICTION RESULT")
    print("=" * 70)
    print(f"\nFile: {result['file']}")
    print(f"\n{'🟢 QUALITY: GOOD CODE' if result['prediction'] == 'GOOD' else '🔴 QUALITY: BAD CODE'}")
    print(f"Confidence: {result['confidence']:.1f}%")
    
    print("\n" + "-" * 70)
    print("KEY METRICS:")
    print("-" * 70)
    f = result['features']
    print(f"  Lines of code:     {f['total_lines']}")
    print(f"  Comment ratio:     {f['comment_ratio']:.2%}")
    print(f"  Has docstrings:    {'Yes' if f['has_docstrings'] else 'No'}")
    print(f"  Avg func length:   {f['avg_func_length']:.1f} lines")
    print(f"  Functions:         {f['num_functions']}")
    print(f"  Classes:           {f['num_classes']}")
    print(f"  Max indentation:   {f['max_indentation']} levels")
    
    print("\n" + "-" * 70)
    print("CODE SMELLS:")
    print("-" * 70)
    issues = []
    if f['comment_ratio'] < 0.05:
        issues.append("⚠️  Very few comments")
    if not f['has_docstrings']:
        issues.append("⚠️  No docstrings")
    if f['single_letter_vars'] > 3:
        issues.append(f"⚠️  {f['single_letter_vars']} single-letter variables")
    if f['magic_numbers'] > 5:
        issues.append(f"⚠️  {f['magic_numbers']} magic numbers")
    if f['very_long_functions'] > 0:
        issues.append(f"⚠️  {f['very_long_functions']} very long functions (>50 lines)")
    if f['long_lines_count'] > 5:
        issues.append(f"⚠️  {f['long_lines_count']} lines over 80 characters")
    
    if issues:
        for issue in issues:
            print(f"  {issue}")
    else:
        print("  ✓ No major issues detected!")
    
    print("=" * 70)


def test_directory(directory):
    """Test all Python files in a directory"""
    
    model, feature_names = load_model()
    if model is None:
        return
    
    python_files = list(Path(directory).glob('*.py'))
    
    if not python_files:
        print(f"No Python files found in {directory}")
        return
    
    print(f"\n{'=' * 70}")
    print(f"TESTING {len(python_files)} FILES FROM: {directory}")
    print(f"{'=' * 70}")
    
    results = []
    for filepath in python_files:
        result = predict_file(str(filepath), model, feature_names)
        if result:
            results.append(result)
            print(f"\n{result['file']:40s} → {result['prediction']:4s} ({result['confidence']:.0f}%)")
    
    # Summary
    good_count = sum(1 for r in results if r['prediction'] == 'GOOD')
    bad_count = sum(1 for r in results if r['prediction'] == 'BAD')
    
    print(f"\n{'=' * 70}")
    print("SUMMARY")
    print(f"{'=' * 70}")
    print(f"  Good Code: {good_count} files")
    print(f"  Bad Code:  {bad_count} files")
    print(f"{'=' * 70}")


def interactive_mode():
    """Interactive testing mode"""
    
    model, feature_names = load_model()
    if model is None:
        return
    
    print("\n" + "=" * 70)
    print("INTERACTIVE MODE - Test Individual Files")
    print("=" * 70)
    print("\nEnter a Python file path to analyze (or 'quit' to exit)")
    print("Examples:")
    print("  data/good_code/random.py")
    print("  data/bad_code/bad_calculator.py")
    print("  test_samples/my_code.py")
    
    while True:
        print("\n" + "-" * 70)
        filepath = input("\nFile path: ").strip()
        
        if filepath.lower() in ['quit', 'exit', 'q']:
            print("Goodbye! 👋")
            break
        
        if not filepath:
            continue
        
        result = predict_file(filepath, model, feature_names)
        print_prediction(result)


def main():
    print("=" * 70)
    print("CODE QUALITY PREDICTOR - TEST MODEL")
    print("=" * 70)
    
    if len(sys.argv) > 1:
        # Command line argument provided
        path = sys.argv[1]
        
        if os.path.isfile(path):
            # Single file
            model, feature_names = load_model()
            if model:
                result = predict_file(path, model, feature_names)
                print_prediction(result)
        elif os.path.isdir(path):
            # Directory
            test_directory(path)
        else:
            print(f"❌ Error: {path} is not a valid file or directory")
    else:
        # Interactive mode
        interactive_mode()


if __name__ == "__main__":
    main()
