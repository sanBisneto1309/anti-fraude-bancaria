#!/bin/bash

# Sistema Anti-Fraude Bancária
# Uso: bash run.sh <input.json> <output.json>

INPUT=${1:-data/input_basico.json}
OUTPUT=${2:-data/output.json}

echo "Executando Sistema Anti-Fraude Bancária..."
echo "Input:  $INPUT"
echo "Output: $OUTPUT"
echo ""

python src/main.py "$INPUT" "$OUTPUT"

echo ""
echo "Output salvo em: $OUTPUT"