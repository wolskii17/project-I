import os
import json

# Get the current backend directory automatically
backend_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(backend_dir, "src")

def get_content(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

cells = []

# 1. Setup Instructions
cells.append({
    "cell_type": "markdown",
    "metadata": {},
    "source": ["# IGP-RAG Calibration\nRun all cells to setup the environment and execute the calibration on a free T4 GPU."]
})

# 2. Package Installation & Folder Setup
cells.append({
    "cell_type": "code",
    "metadata": {},
    "outputs": [],
    "source": [
        "!pip install -q transformers torch bitsandbytes sentence-transformers faiss-cpu scikit-learn accelerate\n",
        "import os\n",
        "os.makedirs('src', exist_ok=True)"
    ]
})

# 3. Pack all files inside src/
for file in os.listdir(src_dir):
    if file.endswith(".py"):
        content = get_content(os.path.join(src_dir, file))
        lines = [f"%%writefile src/{file}\n"] + [line + "\n" for line in content.split("\n")]
        cells.append({"cell_type": "code", "metadata": {}, "outputs": [], "source": lines})

# 4. Pack eval_calibration.py
eval_content = get_content(os.path.join(backend_dir, "eval_calibration.py"))
lines = [f"%%writefile eval_calibration.py\n"] + [line + "\n" for line in eval_content.split("\n")]
cells.append({"cell_type": "code", "metadata": {}, "outputs": [], "source": lines})

# 5. Execution Command
cells.append({
    "cell_type": "code",
    "metadata": {},
    "outputs": [],
    "source": ["!python eval_calibration.py"]
})

# Save Notebook
notebook = {"cells": cells, "metadata": {}, "nbformat": 4, "nbformat_minor": 0}
out_path = os.path.join(backend_dir, "IGP_RAG_Calibration.ipynb")

with open(out_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=2)

print(f"Success! Created: {out_path}")
