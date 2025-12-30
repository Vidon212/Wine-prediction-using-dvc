"""
Wine Quality Prediction Script
Load a trained model and make predictions on new wine data.
"""

import os
import pandas as pd
import joblib
import argparse
from pathlib import Path


def load_latest_model(model_dir='models'):
    """
    Load the most recently trained model and scaler.
    
    Args:
        model_dir: Directory containing saved models
    
    Returns:
        model, scaler
    """
    model_dir = Path(model_dir)
    
    if not model_dir.exists():
        raise FileNotFoundError(f"Model directory '{model_dir}' not found. Please train a model first.")
    
    # Find the latest model and scaler files
    model_files = sorted(model_dir.glob('wine_model_*.pkl'))
    scaler_files = sorted(model_dir.glob('scaler_*.pkl'))
    
    if not model_files or not scaler_files:
        raise FileNotFoundError("No trained model found. Please run train.py first.")
    
    model_path = model_files[-1]
    scaler_path = scaler_files[-1]
    
    print(f"Loading model from: {model_path}")
    print(f"Loading scaler from: {scaler_path}")
    
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
    
    return model, scaler


def predict_wine_quality(model, scaler, wine_data):
    """
    Predict wine quality for given wine features.
    
    Args:
        model: Trained model
        scaler: Fitted scaler
        wine_data: DataFrame or dict with wine features
    
    Returns:
        predictions and probabilities
    """
    # Convert to DataFrame if dict
    if isinstance(wine_data, dict):
        wine_data = pd.DataFrame([wine_data])
    
    # Scale features
    wine_data_scaled = scaler.transform(wine_data)
    
    # Make predictions
    predictions = model.predict(wine_data_scaled)
    probabilities = model.predict_proba(wine_data_scaled)
    
    return predictions, probabilities


def main():
    """Main prediction pipeline."""
    parser = argparse.ArgumentParser(description='Predict wine quality')
    parser.add_argument('--data', type=str, help='Path to CSV file with wine data')
    parser.add_argument('--model-dir', type=str, default='models', help='Directory containing trained models')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("Wine Quality Prediction")
    print("=" * 60)
    
    # Load model and scaler
    model, scaler = load_latest_model(args.model_dir)
    
    if args.data:
        # Load data from file
        print(f"\nLoading data from: {args.data}")
        wine_data = pd.read_csv(args.data)
        
        # Remove quality column if present
        if 'quality' in wine_data.columns:
            wine_data = wine_data.drop(columns=['quality'])
        
        print(f"Number of samples: {len(wine_data)}")
        
        # Make predictions
        predictions, probabilities = predict_wine_quality(model, scaler, wine_data)
        
        # Display results
        print("\n" + "=" * 60)
        print("Predictions:")
        print("=" * 60)
        
        for i, (pred, prob) in enumerate(zip(predictions, probabilities)):
            quality = "Good Wine" if pred == 1 else "Bad Wine"
            confidence = prob[pred] * 100
            print(f"Sample {i+1}: {quality} (Confidence: {confidence:.2f}%)")
        
        # Save predictions
        results_df = wine_data.copy()
        results_df['prediction'] = predictions
        results_df['prediction_label'] = ['Good Wine' if p == 1 else 'Bad Wine' for p in predictions]
        results_df['confidence'] = [prob[pred] * 100 for pred, prob in zip(predictions, probabilities)]
        
        output_path = 'predictions.csv'
        results_df.to_csv(output_path, index=False)
        print(f"\nPredictions saved to: {output_path}")
        
    else:
        # Example prediction with sample data
        print("\nNo data file provided. Using example wine data...")
        
        example_wine = {
            'fixed acidity': 7.4,
            'volatile acidity': 0.7,
            'citric acid': 0.0,
            'residual sugar': 1.9,
            'chlorides': 0.076,
            'free sulfur dioxide': 11.0,
            'total sulfur dioxide': 34.0,
            'density': 0.9978,
            'pH': 3.51,
            'sulphates': 0.56,
            'alcohol': 9.4
        }
        
        print("\nExample wine features:")
        for feature, value in example_wine.items():
            print(f"  {feature}: {value}")
        
        predictions, probabilities = predict_wine_quality(model, scaler, example_wine)
        
        quality = "Good Wine" if predictions[0] == 1 else "Bad Wine"
        confidence = probabilities[0][predictions[0]] * 100
        
        print("\n" + "=" * 60)
        print(f"Prediction: {quality}")
        print(f"Confidence: {confidence:.2f}%")
        print("=" * 60)
        
        print("\nTo predict on your own data, use:")
        print("  python predict.py --data path/to/your/wine_data.csv")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
