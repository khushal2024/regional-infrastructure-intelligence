## Installation

Clone the repository:

git clone <repository-url>

cd regional-infrastructure-intelligence

Create a virtual environment:

python3 -m venv .venv

Activate it:

source .venv/bin/activate

Install dependencies:

pip install -e .

## Running Tests

pytest

## Running the CLI

python -m app.cli \
  --input data/input/sample.json \
  --output data/output/sample_output.json \
  --stats data/output/sample_statistics.json
