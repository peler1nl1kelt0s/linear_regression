
PYTHON = python3
VENV = env
VENV_PYTHON = $(VENV)/bin/python
REQUIREMENTS = requirements.txt

.PHONY: setup install train predict precision clean help

setup:
	@if [ ! -d "$(VENV)" ]; then \
		echo ">>> Creating virtual environment..."; \
		$(PYTHON) -m venv $(VENV); \
	fi
	@echo ">>> Installing dependencies..."
	@$(VENV_PYTHON) -m pip install -r $(REQUIREMENTS)
	@echo ">>> Environment ready!"

install: setup

train: 
	@echo ">>> Training model..."
	cd src && ../$(VENV_PYTHON) train.py

predict: 
	@echo ">>> Running predictions..."
	cd src && ../$(VENV_PYTHON) predict.py

precision: 
	@echo ">>> Running precision..."
	cd src && ../$(VENV_PYTHON) precision.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf src/results.png src/gradients.json

fclean: clean
	rm -rf env

help:
	@echo "make setup     - Setup environment"
	@echo "make train     - Train model"
	@echo "make predict   - Run predictions"
	@echo "make precision - Calculate precision"
	@echo "make clean     - Clean cache"
