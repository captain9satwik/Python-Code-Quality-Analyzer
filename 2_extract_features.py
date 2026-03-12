"""
Code Quality Predictor - Step 2: Extract Features
This script analyzes Python files and extracts quality indicators.
"""

import os
import re
import ast
import pandas as pd
from pathlib import Path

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
            # Remove blank lines for code-only analysis
            self.code_lines = [line for line in self.lines if line.strip()]
        except Exception as e:
            print(f"Error reading {self.filepath}: {e}")
            self.lines = []
            self.code_lines = []
    
    def count_lines(self):
        """Count total lines"""
        return len(self.lines)
    
    def count_blank_lines(self):
        """Count blank/whitespace-only lines"""
        return sum(1 for line in self.lines if not line.strip())
    
    def count_comment_lines(self):
        """Count lines with comments"""
        count = 0
        in_multiline_comment = False
        for line in self.lines:
            stripped = line.strip()
            # Check for multiline strings/comments
            if '"""' in stripped or "'''" in stripped:
                in_multiline_comment = not in_multiline_comment
                count += 1
            elif in_multiline_comment:
                count += 1
            elif stripped.startswith('#'):
                count += 1
        return count
    
    def comment_ratio(self):
        """Ratio of comments to total lines"""
        total = self.count_lines()
        if total == 0:
            return 0
        return self.count_comment_lines() / total
    
    def avg_line_length(self):
        """Average character count per line"""
        if not self.code_lines:
            return 0
        return sum(len(line) for line in self.code_lines) / len(self.code_lines)
    
    def max_line_length(self):
        """Longest line in the file"""
        if not self.code_lines:
            return 0
        return max(len(line) for line in self.code_lines)
    
    def count_long_lines(self):
        """Lines over 80 characters (PEP 8 violation)"""
        return sum(1 for line in self.code_lines if len(line) > 80)
    
    def max_indentation_depth(self):
        """Maximum nesting level"""
        max_depth = 0
        for line in self.code_lines:
            if line.strip():
                leading_spaces = len(line) - len(line.lstrip())
                depth = leading_spaces // 4  # Assuming 4 spaces per indent
                max_depth = max(max_depth, depth)
        return max_depth
    
    def count_functions(self):
        """Count number of function definitions"""
        return sum(1 for line in self.code_lines if line.strip().startswith('def '))
    
    def count_classes(self):
        """Count number of class definitions"""
        return sum(1 for line in self.code_lines if line.strip().startswith('class '))
    
    def count_control_structures(self):
        """Count if/else/elif statements"""
        count = 0
        for line in self.code_lines:
            stripped = line.strip()
            if (stripped.startswith('if ') or 
                stripped.startswith('elif ') or 
                stripped.startswith('else:')):
                count += 1
        return count
    
    def count_loops(self):
        """Count for/while loops"""
        count = 0
        for line in self.code_lines:
            stripped = line.strip()
            if stripped.startswith('for ') or stripped.startswith('while '):
                count += 1
        return count
    
    def count_try_except(self):
        """Count exception handling blocks"""
        return sum(1 for line in self.code_lines if line.strip().startswith('try:'))
    
    def has_docstrings(self):
        """Check if file has docstrings"""
        content = ''.join(self.lines)
        return 1 if '"""' in content or "'''" in content else 0
    
    def count_single_letter_vars(self):
        """Count single-letter variable assignments (bad practice)"""
        pattern = r'^[a-z]=|^[a-z]\s*='
        count = 0
        for line in self.code_lines:
            if re.search(pattern, line.strip()):
                count += 1
        return count
    
    def count_magic_numbers(self):
        """Count hardcoded numbers (excluding 0, 1, -1)"""
        pattern = r'\b\d{2,}\b'  # Numbers with 2+ digits
        count = 0
        for line in self.code_lines:
            # Skip comment lines
            if not line.strip().startswith('#'):
                matches = re.findall(pattern, line)
                count += len(matches)
        return count
    
    def function_lengths(self):
        """Analyze function lengths"""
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
        """Average lines per function"""
        lengths = self.function_lengths()
        if not lengths:
            return 0
        return sum(lengths) / len(lengths)
    
    def max_function_length(self):
        """Longest function in lines"""
        lengths = self.function_lengths()
        if not lengths:
            return 0
        return max(lengths)
    
    def count_very_long_functions(self):
        """Functions over 50 lines (code smell)"""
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


def analyze_directory(directory_path, label):
    """Analyze all Python files in a directory"""
    features_list = []
    
    directory = Path(directory_path)
    python_files = list(directory.glob('*.py'))
    
    print(f"\nAnalyzing {len(python_files)} files in {directory_path}...")
    
    for filepath in python_files:
        print(f"  Processing: {filepath.name}")
        analyzer = CodeAnalyzer(filepath)
        features = analyzer.extract_all_features()
        features['label'] = label  # Add quality label
        features_list.append(features)
    
    return features_list


def main():
    print("=" * 70)
    print("CODE QUALITY PREDICTOR - FEATURE EXTRACTION")
    print("=" * 70)
    
    # Check if data directories exist
    good_dir = 'data/good_code'
    bad_dir = 'data/bad_code'
    
    if not os.path.exists(good_dir):
        print(f"\n❌ Error: Directory '{good_dir}' not found!")
        print("Please run 1_collect_data.py first and add code samples.")
        return
    
    if not os.path.exists(bad_dir):
        print(f"\n❌ Error: Directory '{bad_dir}' not found!")
        print("Please run 1_collect_data.py first and add code samples.")
        return
    
    # Analyze good code
    print("\n" + "=" * 70)
    print("ANALYZING GOOD CODE")
    print("=" * 70)
    good_features = analyze_directory(good_dir, label=1)  # 1 = good
    
    # Analyze bad code
    print("\n" + "=" * 70)
    print("ANALYZING BAD CODE")
    print("=" * 70)
    bad_features = analyze_directory(bad_dir, label=0)  # 0 = bad
    
    # Combine all features
    all_features = good_features + bad_features
    
    if not all_features:
        print("\n❌ No files found! Please add Python files to the data directories.")
        return
    
    # Create DataFrame
    df = pd.DataFrame(all_features)
    
    # Save to CSV
    output_file = 'data/features.csv'
    df.to_csv(output_file, index=False)
    
    print("\n" + "=" * 70)
    print("FEATURE EXTRACTION COMPLETE!")
    print("=" * 70)
    print(f"\n✓ Analyzed {len(good_features)} good code files")
    print(f"✓ Analyzed {len(bad_features)} bad code files")
    print(f"✓ Total samples: {len(all_features)}")
    print(f"✓ Features extracted: {len(df.columns) - 2}")  # Exclude file_name and label
    print(f"✓ Saved to: {output_file}")
    
    # Show sample statistics
    print("\n" + "=" * 70)
    print("SAMPLE STATISTICS")
    print("=" * 70)
    print("\nGood Code Average:")
    print(df[df['label'] == 1][['comment_ratio', 'avg_func_length', 'has_docstrings']].mean())
    print("\nBad Code Average:")
    print(df[df['label'] == 0][['comment_ratio', 'avg_func_length', 'has_docstrings']].mean())
    
    print("\n" + "=" * 70)
    print("NEXT STEP: Run 3_train_model.py to train the classifier!")
    print("=" * 70)


if __name__ == "__main__":
    main()
