.PHONY: help install setup train predict pull push clean mlflow-ui

help:
	@echo "Wine Quality Prediction - Available Commands"
	@echo "=============================================="
	@echo "make install      - Install Python dependencies"
	@echo "make setup        - Setup virtual environment and install dependencies"
	@echo "make pull         - Pull data from DVC remote (S3)"
	@echo "make train        - Train the wine quality prediction model"
	@echo "make predict      - Run prediction with example data"
	@echo "make push         - Push data/models to DVC remote"
	@echo "make mlflow-ui    - Start MLflow UI server"
	@echo "make clean        - Clean generated files and artifacts"
	@echo "=============================================="

install:
	pip install --upgrade pip
	pip install -r requirements.txt

setup:
	python -m venv venv
	@echo "Virtual environment created. Activate it with:"
	@echo "  source venv/bin/activate  (Mac/Linux)"
	@echo "  venv\\Scripts\\activate     (Windows)"
	@echo "Then run: make install"

pull:
	dvc pull

train:
	python train.py

predict:
	python predict.py

push:
	dvc push

mlflow-ui:
	mlflow ui

clean:
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf *.egg-info
	rm -rf build dist
	rm -f predictions.csv
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	@echo "Cleaned up generated files"
