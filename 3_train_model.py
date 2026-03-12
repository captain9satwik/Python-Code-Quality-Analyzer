"""
Code Quality Predictor - Step 3: Train Model
This script trains a machine learning model to predict code quality.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os

def load_data():
    """Load the extracted features"""
    features_file = 'data/features.csv'
    
    if not os.path.exists(features_file):
        print("❌ Error: features.csv not found!")
        print("Please run 2_extract_features.py first.")
        return None
    
    df = pd.read_csv(features_file)
    print(f"✓ Loaded {len(df)} samples from {features_file}")
    return df

def prepare_data(df):
    """Prepare features and labels for training"""
    
    # Remove non-numeric columns
    feature_columns = df.columns.drop(['file_name', 'label'])
    
    X = df[feature_columns]  # Features
    y = df['label']          # Labels (0=bad, 1=good)
    
    print(f"\n✓ Features: {list(feature_columns)}")
    print(f"✓ Total features: {len(feature_columns)}")
    print(f"✓ Good code samples: {sum(y == 1)}")
    print(f"✓ Bad code samples: {sum(y == 0)}")
    
    return X, y, feature_columns

def train_model(X, y):
    """Train the Random Forest classifier"""
    
    # Split data: 80% training, 20% testing
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n✓ Training samples: {len(X_train)}")
    print(f"✓ Testing samples: {len(X_test)}")
    
    # Create and train the model
    print("\n🤖 Training Random Forest Classifier...")
    model = RandomForestClassifier(
        n_estimators=100,      # Number of trees
        max_depth=10,          # Maximum tree depth
        random_state=42,
        n_jobs=-1              # Use all CPU cores
    )
    
    model.fit(X_train, y_train)
    print("✓ Model training complete!")
    
    return model, X_train, X_test, y_train, y_test

def evaluate_model(model, X_train, X_test, y_train, y_test):
    """Evaluate model performance"""
    
    # Predictions
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    # Calculate accuracy
    train_accuracy = accuracy_score(y_train, y_train_pred)
    test_accuracy = accuracy_score(y_test, y_test_pred)
    
    print("\n" + "=" * 70)
    print("MODEL PERFORMANCE")
    print("=" * 70)
    print(f"\nTraining Accuracy: {train_accuracy:.2%}")
    print(f"Testing Accuracy:  {test_accuracy:.2%}")
    
    # Confusion Matrix
    print("\n" + "-" * 70)
    print("CONFUSION MATRIX (Test Set)")
    print("-" * 70)
    cm = confusion_matrix(y_test, y_test_pred)
    print(f"\n                Predicted")
    print(f"              Bad    Good")
    print(f"Actual Bad    {cm[0][0]:3d}     {cm[0][1]:3d}")
    print(f"      Good    {cm[1][0]:3d}     {cm[1][1]:3d}")
    
    # Classification Report
    print("\n" + "-" * 70)
    print("DETAILED METRICS")
    print("-" * 70)
    print("\nClassification Report:")
    print(classification_report(y_test, y_test_pred, 
                                target_names=['Bad Code', 'Good Code']))
    
    return test_accuracy

def show_feature_importance(model, feature_columns):
    """Show which features are most important"""
    
    # Get feature importances
    importances = model.feature_importances_
    
    # Create dataframe and sort
    feature_importance_df = pd.DataFrame({
        'feature': feature_columns,
        'importance': importances
    }).sort_values('importance', ascending=False)
    
    print("\n" + "=" * 70)
    print("TOP 10 MOST IMPORTANT FEATURES")
    print("=" * 70)
    print("\nThese features matter most for predicting code quality:\n")
    
    for idx, row in feature_importance_df.head(10).iterrows():
        bar_length = int(row['importance'] * 50)
        bar = "█" * bar_length
        print(f"{row['feature']:25s} {bar} {row['importance']:.3f}")
    
    return feature_importance_df

def save_model(model, feature_columns, accuracy):
    """Save the trained model"""
    
    model_dir = 'model'
    os.makedirs(model_dir, exist_ok=True)
    
    # Save model
    model_file = os.path.join(model_dir, 'quality_classifier.pkl')
    joblib.dump(model, model_file)
    
    # Save feature names
    features_file = os.path.join(model_dir, 'feature_names.pkl')
    joblib.dump(list(feature_columns), features_file)
    
    # Save metadata
    metadata = {
        'accuracy': accuracy,
        'model_type': 'RandomForestClassifier',
        'features': list(feature_columns)
    }
    metadata_file = os.path.join(model_dir, 'metadata.pkl')
    joblib.dump(metadata, metadata_file)
    
    print("\n" + "=" * 70)
    print("MODEL SAVED")
    print("=" * 70)
    print(f"✓ Model: {model_file}")
    print(f"✓ Features: {features_file}")
    print(f"✓ Metadata: {metadata_file}")

def main():
    print("=" * 70)
    print("CODE QUALITY PREDICTOR - MODEL TRAINING")
    print("=" * 70)
    print()
    
    # Load data
    df = load_data()
    if df is None:
        return
    
    # Prepare data
    print("\n" + "=" * 70)
    print("PREPARING DATA")
    print("=" * 70)
    X, y, feature_columns = prepare_data(df)
    
    # Train model
    print("\n" + "=" * 70)
    print("TRAINING MODEL")
    print("=" * 70)
    model, X_train, X_test, y_train, y_test = train_model(X, y)
    
    # Evaluate model
    accuracy = evaluate_model(model, X_train, X_test, y_train, y_test)
    
    # Show feature importance
    feature_importance = show_feature_importance(model, feature_columns)
    
    # Save model
    save_model(model, feature_columns, accuracy)
    
    print("\n" + "=" * 70)
    print("SUCCESS! 🎉")
    print("=" * 70)
    print("\nYour code quality predictor is ready!")
    print("\nWhat this means:")
    print("  • The model learned to distinguish good code from bad code")
    print(f"  • It can predict with {accuracy:.1%} accuracy")
    print("  • It's now saved and ready to use")
    print("\n" + "=" * 70)
    print("NEXT STEP: Run 4_test_model.py to test predictions!")
    print("=" * 70)

if __name__ == "__main__":
    main()
