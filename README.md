# Medical Diagnostics Laboratory System

A standalone software system for validating biological samples, evaluating biometric ranges, and compiling laboratory diagnostic reports.

## Structure
* `models.py`: Patient samples, reference ranges, metrics, and report entities.
* `exceptions.py`: Laboratory validation and report generation errors.
* `services.py`: Quality assessment and diagnostic evaluation engine.
* `tests/`: Automated unit and parameterized test suite.

## Quick Start
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest
