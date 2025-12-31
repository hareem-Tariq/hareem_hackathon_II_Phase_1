# Task T-019: Documentation
# Test script for Windows PowerShell

$env:PYTHONPATH = $PWD
python -m unittest discover tests -v
