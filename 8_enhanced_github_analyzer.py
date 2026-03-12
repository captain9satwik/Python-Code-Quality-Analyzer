"""
Enhanced GitHub Repository Analyzer with Metadata Analysis
Analyzes both code quality AND repository health metrics.
"""

import os
import sys
import tempfile
import shutil
import joblib
import pandas as pd
from pathlib import Path
import re
from datetime import datetime, timedelta

# Import the CodeAnalyzer (embedded version)
class CodeAnalyzer:
    """Analyzes Python code and extracts quality features"""
    
    def __init__(self, filepath):
        self.filepath = filepath
        self.lines = []
        self.code_lines = []
        self.load_file()
        
    def load_file(self):
        try:
            with open(self.filepath, 'r', encoding='utf-8', errors='ignore') as f:
                self.lines = f.readlines()
            self.code_lines = [line for line in self.lines if line.strip()]
        except:
            self.lines = []
            self.code_lines = []
    
    def count_lines(self):
        return len(self.lines)
    
    def count_blank_lines(self):
        return sum(1 for line in self.lines if not line.strip())
    
    def count_comment_lines(self):
        count = 0
        in_multiline = False
        for line in self.lines:
            stripped = line.strip()
            if '"""' in stripped or "'''" in stripped:
                in_multiline = not in_multiline
                count += 1
            elif in_multiline:
                count += 1
            elif stripped.startswith('#'):
                count += 1
        return count
    
    def comment_ratio(self):
        total = self.count_lines()
        return self.count_comment_lines() / total if total > 0 else 0
    
    def avg_line_length(self):
        if not self.code_lines:
            return 0
        return sum(len(line) for line in self.code_lines) / len(self.code_lines)
    
    def max_line_length(self):
        return max((len(line) for line in self.code_lines), default=0)
    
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
            if stripped.startswith(('if ', 'elif ', 'else:')):
                count += 1
        return count
    
    def count_loops(self):
        return sum(1 for line in self.code_lines if line.strip().startswith(('for ', 'while ')))
    
    def count_try_except(self):
        return sum(1 for line in self.code_lines if line.strip().startswith('try:'))
    
    def has_docstrings(self):
        content = ''.join(self.lines)
        return 1 if '"""' in content or "'''" in content else 0
    
    def count_single_letter_vars(self):
        pattern = r'^[a-z]=|^[a-z]\s*='
        return sum(1 for line in self.code_lines if re.search(pattern, line.strip()))
    
    def count_magic_numbers(self):
        pattern = r'\b\d{2,}\b'
        count = 0
        for line in self.code_lines:
            if not line.strip().startswith('#'):
                count += len(re.findall(pattern, line))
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
                if stripped and not stripped.startswith(('def ', 'class ')):
                    current_func_lines += 1
                elif stripped.startswith(('def ', 'class ')):
                    lengths.append(current_func_lines)
                    current_func_lines = 0
                    in_function = stripped.startswith('def ')
        
        if in_function and current_func_lines > 0:
            lengths.append(current_func_lines)
        
        return lengths
    
    def avg_function_length(self):
        lengths = self.function_lengths()
        return sum(lengths) / len(lengths) if lengths else 0
    
    def max_function_length(self):
        lengths = self.function_lengths()
        return max(lengths) if lengths else 0
    
    def count_very_long_functions(self):
        return sum(1 for length in self.function_lengths() if length > 50)
    
    def extract_all_features(self):
        return {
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


def parse_github_url(url):
    """Extract owner and repo name from GitHub URL"""
    patterns = [
        r'github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$',
        r'github\.com/([^/]+)/([^/]+)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            owner, repo = match.groups()
            repo = repo.replace('.git', '')
            return owner, repo
    
    return None, None


def fetch_repo_metadata(owner, repo, requests):
    """Fetch repository metadata from GitHub API"""
    
    api_url = f"https://api.github.com/repos/{owner}/{repo}"
    
    try:
        response = requests.get(api_url, timeout=10)
        if response.status_code != 200:
            return None
        
        data = response.json()
        
        # Parse dates
        created_at = datetime.strptime(data['created_at'], '%Y-%m-%dT%H:%M:%SZ')
        updated_at = datetime.strptime(data['updated_at'], '%Y-%m-%dT%H:%M:%SZ')
        pushed_at = datetime.strptime(data['pushed_at'], '%Y-%m-%dT%H:%M:%SZ')
        
        now = datetime.utcnow()
        days_since_update = (now - updated_at).days
        days_since_push = (now - pushed_at).days
        repo_age_days = (now - created_at).days
        
        metadata = {
            'name': data['name'],
            'full_name': data['full_name'],
            'description': data.get('description', 'No description'),
            'stars': data['stargazers_count'],
            'forks': data['forks_count'],
            'watchers': data['watchers_count'],
            'open_issues': data['open_issues_count'],
            'size': data['size'],  # KB
            'language': data.get('language', 'Unknown'),
            'created_at': created_at,
            'updated_at': updated_at,
            'pushed_at': pushed_at,
            'days_since_update': days_since_update,
            'days_since_push': days_since_push,
            'repo_age_days': repo_age_days,
            'has_wiki': data['has_wiki'],
            'has_issues': data['has_issues'],
            'license': data.get('license', {}).get('name', 'No license') if data.get('license') else 'No license',
            'default_branch': data['default_branch']
        }
        
        return metadata
    
    except Exception as e:
        print(f"⚠ Error fetching metadata: {e}")
        return None


def fetch_commit_activity(owner, repo, requests):
    """Fetch commit activity for the repository"""
    
    # Get commits from the last year
    api_url = f"https://api.github.com/repos/{owner}/{repo}/commits"
    
    try:
        # Get commits from last month
        one_month_ago = (datetime.utcnow() - timedelta(days=30)).isoformat() + 'Z'
        params = {'since': one_month_ago, 'per_page': 100}
        
        response = requests.get(api_url, params=params, timeout=10)
        if response.status_code != 200:
            return {'commits_last_month': 0, 'commits_last_year': 0}
        
        commits_last_month = len(response.json())
        
        # Get commits from last year
        one_year_ago = (datetime.utcnow() - timedelta(days=365)).isoformat() + 'Z'
        params = {'since': one_year_ago, 'per_page': 100}
        
        response = requests.get(api_url, params=params, timeout=10)
        commits_last_year = len(response.json()) if response.status_code == 200 else 0
        
        return {
            'commits_last_month': commits_last_month,
            'commits_last_year': commits_last_year
        }
    
    except:
        return {'commits_last_month': 0, 'commits_last_year': 0}


def fetch_contributors(owner, repo, requests):
    """Fetch contributor count"""
    
    api_url = f"https://api.github.com/repos/{owner}/{repo}/contributors"
    
    try:
        response = requests.get(api_url, params={'per_page': 100}, timeout=10)
        if response.status_code != 200:
            return 0
        
        return len(response.json())
    
    except:
        return 0


def calculate_repo_health_score(metadata, commit_activity, contributors):
    """Calculate overall repository health score (0-100)"""
    
    score = 0
    factors = []
    
    # Stars (0-20 points)
    if metadata['stars'] >= 10000:
        star_score = 20
    elif metadata['stars'] >= 1000:
        star_score = 15
    elif metadata['stars'] >= 100:
        star_score = 10
    elif metadata['stars'] >= 10:
        star_score = 5
    else:
        star_score = 2
    score += star_score
    factors.append(f"Stars: {star_score}/20")
    
    # Forks (0-15 points)
    if metadata['forks'] >= 1000:
        fork_score = 15
    elif metadata['forks'] >= 100:
        fork_score = 12
    elif metadata['forks'] >= 10:
        fork_score = 8
    else:
        fork_score = 3
    score += fork_score
    factors.append(f"Forks: {fork_score}/15")
    
    # Recent activity (0-25 points)
    if metadata['days_since_push'] <= 7:
        activity_score = 25
    elif metadata['days_since_push'] <= 30:
        activity_score = 20
    elif metadata['days_since_push'] <= 90:
        activity_score = 15
    elif metadata['days_since_push'] <= 180:
        activity_score = 10
    else:
        activity_score = 5
    score += activity_score
    factors.append(f"Recent Activity: {activity_score}/25")
    
    # Commits frequency (0-20 points)
    if commit_activity['commits_last_month'] >= 50:
        commit_score = 20
    elif commit_activity['commits_last_month'] >= 20:
        commit_score = 15
    elif commit_activity['commits_last_month'] >= 5:
        commit_score = 10
    elif commit_activity['commits_last_month'] >= 1:
        commit_score = 5
    else:
        commit_score = 0
    score += commit_score
    factors.append(f"Monthly Commits: {commit_score}/20")
    
    # Contributors (0-10 points)
    if contributors >= 50:
        contrib_score = 10
    elif contributors >= 10:
        contrib_score = 8
    elif contributors >= 3:
        contrib_score = 5
    else:
        contrib_score = 2
    score += contrib_score
    factors.append(f"Contributors: {contrib_score}/10")
    
    # Documentation (0-10 points)
    doc_score = 0
    if metadata['has_wiki']:
        doc_score += 3
    if metadata['description'] and metadata['description'] != 'No description':
        doc_score += 4
    if metadata['license'] != 'No license':
        doc_score += 3
    score += doc_score
    factors.append(f"Documentation: {doc_score}/10")
    
    return score, factors


def print_repo_metadata_report(metadata, commit_activity, contributors):
    """Print repository metadata analysis"""
    
    print("\n" + "=" * 70)
    print("📊 REPOSITORY METADATA ANALYSIS")
    print("=" * 70)
    
    print(f"\n📦 Repository: {metadata['full_name']}")
    print(f"📝 Description: {metadata['description'][:60]}..." if len(metadata['description']) > 60 else f"📝 Description: {metadata['description']}")
    print(f"🔤 Primary Language: {metadata['language']}")
    print(f"📜 License: {metadata['license']}")
    
    print(f"\n⭐ POPULARITY METRICS:")
    print(f"   Stars:        {metadata['stars']:,}")
    print(f"   Forks:        {metadata['forks']:,}")
    print(f"   Watchers:     {metadata['watchers']:,}")
    print(f"   Contributors: {contributors}")
    
    print(f"\n📅 ACTIVITY METRICS:")
    print(f"   Last updated:      {metadata['days_since_update']} days ago")
    print(f"   Last pushed:       {metadata['days_since_push']} days ago")
    print(f"   Repository age:    {metadata['repo_age_days']} days ({metadata['repo_age_days']//365} years)")
    print(f"   Commits (30 days): {commit_activity['commits_last_month']}")
    print(f"   Commits (1 year):  {commit_activity['commits_last_year']}")
    
    print(f"\n🔧 PROJECT HEALTH:")
    print(f"   Open Issues: {metadata['open_issues']}")
    print(f"   Has Wiki:    {'✓' if metadata['has_wiki'] else '✗'}")
    print(f"   Has Issues:  {'✓' if metadata['has_issues'] else '✗'}")
    
    # Calculate health score
    health_score, factors = calculate_repo_health_score(metadata, commit_activity, contributors)
    
    print(f"\n🏥 REPOSITORY HEALTH SCORE: {health_score}/100")
    
    if health_score >= 80:
        rating = "EXCELLENT ⭐⭐⭐⭐⭐"
        color = "🟢"
    elif health_score >= 60:
        rating = "GOOD ⭐⭐⭐⭐"
        color = "🟢"
    elif health_score >= 40:
        rating = "FAIR ⭐⭐⭐"
        color = "🟡"
    else:
        rating = "NEEDS ATTENTION ⭐⭐"
        color = "🔴"
    
    print(f"{color} Health Rating: {rating}")
    
    print(f"\n   Score Breakdown:")
    for factor in factors:
        print(f"   • {factor}")


def download_repo_files(url, temp_dir, requests):
    """Download Python files from GitHub repository"""
    owner, repo = parse_github_url(url)
    
    if not owner or not repo:
        print("❌ Invalid GitHub URL format")
        return [], None, None
    
    print(f"\n📦 Repository: {owner}/{repo}")
    
    # Fetch metadata
    print(f"📊 Fetching repository metadata...")
    metadata = fetch_repo_metadata(owner, repo, requests)
    
    if not metadata:
        print(f"❌ Failed to access repository")
        return [], None, None
    
    # Fetch commit activity
    print(f"📈 Analyzing commit activity...")
    commit_activity = fetch_commit_activity(owner, repo, requests)
    
    # Fetch contributors
    print(f"👥 Counting contributors...")
    contributors = fetch_contributors(owner, repo, requests)
    
    # Get repository contents
    print(f"🔍 Fetching Python files...")
    api_url = f"https://api.github.com/repos/{owner}/{repo}/contents"
    
    python_files = []
    
    def fetch_directory(path=''):
        url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}"
        try:
            resp = requests.get(url, timeout=10)
            if resp.status_code != 200:
                return
            
            items = resp.json()
            for item in items:
                if item['type'] == 'file' and item['name'].endswith('.py'):
                    if not item['name'].startswith('__'):
                        python_files.append({
                            'name': item['name'],
                            'path': item['path'],
                            'download_url': item['download_url']
                        })
                elif item['type'] == 'dir' and not item['name'].startswith('.'):
                    if path.count('/') < 3:
                        fetch_directory(item['path'])
        except:
            pass
    
    fetch_directory()
    
    print(f"✓ Found {len(python_files)} Python files")
    
    if not python_files:
        return [], metadata, (commit_activity, contributors)
    
    # Download files
    print(f"📥 Downloading files...")
    downloaded = []
    
    for i, file_info in enumerate(python_files[:50], 1):
        try:
            response = requests.get(file_info['download_url'], timeout=10)
            if response.status_code == 200:
                filepath = os.path.join(temp_dir, file_info['name'])
                
                counter = 1
                while os.path.exists(filepath):
                    name, ext = os.path.splitext(file_info['name'])
                    filepath = os.path.join(temp_dir, f"{name}_{counter}{ext}")
                    counter += 1
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(response.text)
                
                downloaded.append(filepath)
                if i % 10 == 0:
                    print(f"  Downloaded {i}/{min(len(python_files), 50)} files...")
        except:
            pass
        
        if i >= 50:
            print(f"⚠ Limited to first 50 files")
            break
    
    print(f"✓ Downloaded {len(downloaded)} files successfully")
    
    return downloaded, metadata, (commit_activity, contributors)


def analyze_repository(file_paths, model, feature_names):
    """Analyze all files in the repository"""
    
    if not file_paths:
        return None
    
    print(f"\n🔬 Analyzing {len(file_paths)} files...")
    
    results = []
    
    for filepath in file_paths:
        try:
            analyzer = CodeAnalyzer(filepath)
            features = analyzer.extract_all_features()
            
            features_df = pd.DataFrame([features])
            features_df = features_df[feature_names]
            
            prediction = model.predict(features_df)[0]
            probability = model.predict_proba(features_df)[0]
            confidence = max(probability) * 100
            
            results.append({
                'file': os.path.basename(filepath),
                'prediction': prediction,
                'confidence': confidence,
                'features': features
            })
        except Exception as e:
            pass
    
    return results


def generate_recommendations(results):
    """Generate specific recommendations"""
    
    recommendations = []
    issues = {
        'low_comments': 0,
        'no_docstrings': 0,
        'long_functions': 0,
        'single_letter_vars': 0,
        'magic_numbers': 0,
        'long_lines': 0,
        'no_error_handling': 0
    }
    
    for result in results:
        f = result['features']
        
        if f['comment_ratio'] < 0.05:
            issues['low_comments'] += 1
        if not f['has_docstrings']:
            issues['no_docstrings'] += 1
        if f['very_long_functions'] > 0:
            issues['long_functions'] += 1
        if f['single_letter_vars'] > 5:
            issues['single_letter_vars'] += 1
        if f['magic_numbers'] > 10:
            issues['magic_numbers'] += 1
        if f['long_lines_count'] > 5:
            issues['long_lines'] += 1
        if f['num_try_except'] == 0 and f['total_lines'] > 20:
            issues['no_error_handling'] += 1
    
    total_files = len(results)
    
    if issues['low_comments'] > total_files * 0.5:
        recommendations.append({
            'priority': 'HIGH',
            'issue': 'Insufficient Comments',
            'affected': f"{issues['low_comments']}/{total_files} files",
            'suggestion': 'Add comments explaining complex logic and function purposes'
        })
    
    if issues['no_docstrings'] > total_files * 0.5:
        recommendations.append({
            'priority': 'HIGH',
            'issue': 'Missing Docstrings',
            'affected': f"{issues['no_docstrings']}/{total_files} files",
            'suggestion': 'Add docstrings to functions and classes'
        })
    
    if issues['long_functions'] > total_files * 0.3:
        recommendations.append({
            'priority': 'MEDIUM',
            'issue': 'Very Long Functions',
            'affected': f"{issues['long_functions']}/{total_files} files",
            'suggestion': 'Break down functions longer than 50 lines'
        })
    
    if issues['single_letter_vars'] > total_files * 0.4:
        recommendations.append({
            'priority': 'MEDIUM',
            'issue': 'Poor Variable Naming',
            'affected': f"{issues['single_letter_vars']}/{total_files} files",
            'suggestion': 'Use descriptive variable names'
        })
    
    if issues['magic_numbers'] > total_files * 0.4:
        recommendations.append({
            'priority': 'MEDIUM',
            'issue': 'Magic Numbers',
            'affected': f"{issues['magic_numbers']}/{total_files} files",
            'suggestion': 'Replace hardcoded numbers with named constants'
        })
    
    if issues['no_error_handling'] > total_files * 0.5:
        recommendations.append({
            'priority': 'MEDIUM',
            'issue': 'Lack of Error Handling',
            'affected': f"{issues['no_error_handling']}/{total_files} files",
            'suggestion': 'Add try-except blocks for error handling'
        })
    
    return recommendations


def print_code_quality_report(results, recommendations):
    """Print code quality analysis"""
    
    print("\n" + "=" * 70)
    print("💻 CODE QUALITY ANALYSIS")
    print("=" * 70)
    
    good_count = sum(1 for r in results if r['prediction'] == 1)
    bad_count = len(results) - good_count
    avg_confidence = sum(r['confidence'] for r in results) / len(results)
    
    code_quality_score = (good_count / len(results)) * 100
    
    print(f"\n📊 CODE QUALITY SCORE: {code_quality_score:.1f}%")
    print(f"   Files analyzed:     {len(results)}")
    print(f"   Good quality:       {good_count} ({good_count/len(results)*100:.1f}%)")
    print(f"   Poor quality:       {bad_count} ({bad_count/len(results)*100:.1f}%)")
    print(f"   Avg confidence:     {avg_confidence:.1f}%")
    
    if code_quality_score >= 80:
        rating = "EXCELLENT ⭐⭐⭐⭐⭐"
        color = "🟢"
    elif code_quality_score >= 60:
        rating = "GOOD ⭐⭐⭐⭐"
        color = "🟡"
    elif code_quality_score >= 40:
        rating = "FAIR ⭐⭐⭐"
        color = "🟠"
    else:
        rating = "NEEDS IMPROVEMENT ⭐⭐"
        color = "🔴"
    
    print(f"\n{color} Code Rating: {rating}")
    
    if recommendations:
        print("\n" + "=" * 70)
        print("🔧 CODE QUALITY RECOMMENDATIONS")
        print("=" * 70)
        
        for i, rec in enumerate(recommendations, 1):
            priority_colors = {'HIGH': '🔴', 'MEDIUM': '🟡', 'LOW': '🟢'}
            color = priority_colors.get(rec['priority'], '')
            
            print(f"\n{i}. {color} {rec['priority']}: {rec['issue']}")
            print(f"   Affected: {rec['affected']}")
            print(f"   → {rec['suggestion']}")


def print_final_verdict(code_score, health_score):
    """Print overall verdict combining code quality and repo health"""
    
    overall_score = (code_score + health_score) / 2
    
    print("\n" + "=" * 70)
    print("🏆 FINAL VERDICT")
    print("=" * 70)
    
    print(f"\n📊 OVERALL SCORE: {overall_score:.1f}/100")
    print(f"   Code Quality:      {code_score:.1f}/100")
    print(f"   Repository Health: {health_score:.1f}/100")
    
    if overall_score >= 80:
        verdict = "🟢 EXCELLENT PROJECT - High quality code with active development"
    elif overall_score >= 65:
        verdict = "🟢 GOOD PROJECT - Solid codebase with healthy community"
    elif overall_score >= 50:
        verdict = "🟡 FAIR PROJECT - Decent code but needs improvement"
    elif overall_score >= 35:
        verdict = "🟠 BELOW AVERAGE - Significant issues present"
    else:
        verdict = "🔴 POOR PROJECT - Major improvements needed"
    
    print(f"\n{verdict}")
    
    # Detailed assessment
    print(f"\n📝 ASSESSMENT:")
    
    if code_score >= 70 and health_score >= 70:
        print("   ✓ Well-maintained project with quality code")
        print("   ✓ Active community and regular updates")
        print("   → Recommended for production use")
    elif code_score >= 70 and health_score < 70:
        print("   ✓ Good code quality")
        print("   ⚠ Low activity or popularity")
        print("   → Good for learning, verify maintenance status")
    elif code_score < 70 and health_score >= 70:
        print("   ⚠ Code quality needs improvement")
        print("   ✓ Active and popular project")
        print("   → Consider contributing improvements")
    else:
        print("   ⚠ Both code quality and activity need attention")
        print("   → Use with caution, may be abandoned")


def main():
    print("=" * 70)
    print("🔍 ENHANCED GITHUB REPOSITORY ANALYZER")
    print("=" * 70)
    print("\nAnalyzes BOTH code quality AND repository health metrics:")
    print("  • Code quality (via ML model)")
    print("  • Stars, forks, watchers")
    print("  • Commit activity & frequency")
    print("  • Contributors & community health")
    print("  • Last update & maintenance status")
    print("=" * 70)
    
    # Load model
    print("\n🤖 Loading trained model...")
    try:
        model = joblib.load('model/quality_classifier.pkl')
        feature_names = joblib.load('model/feature_names.pkl')
        print("✓ Model loaded")
    except:
        print("❌ Model not found! Run 3_train_model.py first")
        return
    
    # Import requests
    try:
        import requests
    except ImportError:
        print("\n❌ 'requests' library not installed")
        print("Install with: pip install requests")
        return
    
    # Get URL
    print("\n" + "=" * 70)
    if len(sys.argv) > 1:
        github_url = sys.argv[1]
    else:
        print("\nExamples:")
        print("  https://github.com/psf/requests")
        print("  https://github.com/pallets/flask")
        github_url = input("\nEnter GitHub repository URL: ").strip()
    
    if not github_url:
        print("❌ No URL provided")
        return
    
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Download and fetch metadata
        file_paths, metadata, activity_data = download_repo_files(github_url, temp_dir, requests)
        
        if not metadata:
            return
        
        commit_activity, contributors = activity_data
        
        # Print metadata analysis
        print_repo_metadata_report(metadata, commit_activity, contributors)
        
        # Calculate health score
        health_score, _ = calculate_repo_health_score(metadata, commit_activity, contributors)
        
        if not file_paths:
            print("\n⚠ No Python files to analyze")
            return
        
        # Analyze code
        results = analyze_repository(file_paths, model, feature_names)
        
        if not results:
            print("\n❌ Code analysis failed")
            return
        
        # Generate recommendations
        recommendations = generate_recommendations(results)
        
        # Print code quality report
        print_code_quality_report(results, recommendations)
        
        # Calculate code score
        good_count = sum(1 for r in results if r['prediction'] == 1)
        code_score = (good_count / len(results)) * 100
        
        # Print final verdict
        print_final_verdict(code_score, health_score)
        
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
