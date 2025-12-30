"""
Wine Quality Prediction Model Training Script
This script trains a Random Forest model to predict wine quality
with MLflow experiment tracking and model versioning.
"""

import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
from sklearn.preprocessing import StandardScaler
import joblib
import mlflow
import mlflow.sklearn
from datetime import datetime


def load_data(data_path='data/wine_sample.csv'):
    """Load wine dataset from CSV file."""
    print(f"Loading data from {data_path}...")
    try:
        df = pd.read_csv(data_path)
        print(f"Data loaded successfully. Shape: {df.shape}")
        return df
    except FileNotFoundError:
        print(f"Error: File {data_path} not found.")
        print("Please run 'dvc pull' to download the dataset.")
        raise


def preprocess_data(df, target_column='quality'):
    """
    Preprocess the wine dataset.
    
    Args:
        df: Input DataFrame
        target_column: Name of the target column
    
    Returns:
        X_train, X_test, y_train, y_test, scaler
    """
    print("\nPreprocessing data...")
    
    # Separate features and target
    X = df.drop(columns=[target_column])
    y = df[target_column]
    
    # Convert quality to binary classification (good/bad wine)
    # Quality >= 6 is considered good (1), otherwise bad (0)
    y = (y >= 6).astype(int)
    
    print(f"Features shape: {X.shape}")
    print(f"Target distribution:\n{y.value_counts()}")
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print(f"Training set size: {X_train_scaled.shape[0]}")
    print(f"Test set size: {X_test_scaled.shape[0]}")
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler


def train_model(X_train, y_train, n_estimators=100, max_depth=10, random_state=42):
    """
    Train a Random Forest Classifier.
    
    Args:
        X_train: Training features
        y_train: Training labels
        n_estimators: Number of trees in the forest
        max_depth: Maximum depth of trees
        random_state: Random seed for reproducibility
    
    Returns:
        Trained model
    """
    print("\nTraining Random Forest model...")
    
    model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=random_state,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    print("Model training completed!")
    
    return model


def evaluate_model(model, X_test, y_test):
    """
    Evaluate the trained model.
    
    Args:
        model: Trained model
        X_test: Test features
        y_test: Test labels
    
    Returns:
        Dictionary of metrics
    """
    print("\nEvaluating model...")
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    metrics = {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred, average='binary'),
        'recall': recall_score(y_test, y_pred, average='binary'),
        'f1_score': f1_score(y_test, y_pred, average='binary')
    }
    
    print("\nModel Performance:")
    print(f"Accuracy:  {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall:    {metrics['recall']:.4f}")
    print(f"F1 Score:  {metrics['f1_score']:.4f}")
    
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Bad Wine', 'Good Wine']))
    
    return metrics


def save_model(model, scaler, model_dir='models'):
    """
    Save the trained model and scaler.
    
    Args:
        model: Trained model
        scaler: Fitted scaler
        model_dir: Directory to save models
    """
    # Create models directory if it doesn't exist
    os.makedirs(model_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_path = os.path.join(model_dir, f'wine_model_{timestamp}.pkl')
    scaler_path = os.path.join(model_dir, f'scaler_{timestamp}.pkl')
    
    # Save model and scaler
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)
    
    print(f"\nModel saved to: {model_path}")
    print(f"Scaler saved to: {scaler_path}")
    
    return model_path, scaler_path


def main():
    """Main training pipeline."""
    print("=" * 60)
    print("Wine Quality Prediction - Model Training")
    print("=" * 60)
    
    # Set MLflow experiment
    mlflow.set_experiment("wine_quality_prediction")
    
    # Start MLflow run
    with mlflow.start_run():
        # Hyperparameters
        n_estimators = 100
        max_depth = 10
        test_size = 0.2
        random_state = 42
        
        # Log parameters
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        mlflow.log_param("test_size", test_size)
        mlflow.log_param("random_state", random_state)
        mlflow.log_param("model_type", "RandomForestClassifier")
        
        # Load data
        df = load_data()
        
        # Preprocess data
        X_train, X_test, y_train, y_test, scaler = preprocess_data(df)
        
        # Train model
        model = train_model(X_train, y_train, n_estimators, max_depth, random_state)
        
        # Evaluate model
        metrics = evaluate_model(model, X_test, y_test)
        
        # Log metrics to MLflow
        mlflow.log_metric("accuracy", metrics['accuracy'])
        mlflow.log_metric("precision", metrics['precision'])
        mlflow.log_metric("recall", metrics['recall'])
        mlflow.log_metric("f1_score", metrics['f1_score'])
        
        # Save model locally
        model_path, scaler_path = save_model(model, scaler)
        
        # Log model to MLflow
        mlflow.sklearn.log_model(
            model, 
            "model",
            registered_model_name="wine_quality_classifier"
        )
        
        # Log artifacts
        mlflow.log_artifact(model_path)
        mlflow.log_artifact(scaler_path)
        
        print("\n" + "=" * 60)
        print("Training completed successfully!")
        print("=" * 60)
        print(f"\nMLflow Run ID: {mlflow.active_run().info.run_id}")
        print("View results: mlflow ui")
        print("=" * 60)


if __name__ == "__main__":
    main()
