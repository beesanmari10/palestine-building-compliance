# CodeForm

### Rule-Based Building Compliance Checker for Palestine

CodeForm is an early-stage web application that translates
selected Palestinian building regulations into computable rules,
allowing architects to identify potential regulatory violations
before submitting building designs for review.

The project originated from my professional experience as an
architectural engineer and was presented at Falling Walls Lab
Palestine 2026, where it placed third.

## Live Demo

[Try CodeForm](https://codeform-palestine.onrender.com/)

The application is hosted on Render's free tier.
The first request may take approximately one minute
if the server has been inactive.

## Features

- Four residential zoning categories: A, B, C and D
- Eight regulatory parameters per zone (32 encoded limits)
- Automated minimum and maximum threshold checks
- Calculation of violation margins
- Detection of missing design parameters
- Regulatory source references for each result
- Arabic right-to-left web interface
- Responsive design
- Automated unit and integration tests

## Screenshots

### Application Interface

![CodeForm interface](screenshots/interface.png)

### Compliance Report

![Compliance report](screenshots/compliance-report.png)

### Incomplete Assessment

![Incomplete report](screenshots/incomplete-report.png)

## Technology Stack

- Python
- Flask
- HTML
- CSS
- Jinja
- unittest
- Git and GitHub

## System Architecture

```mermaid
flowchart TD
    A[Web Interface] --> B[Flask Application]
    B --> C[Input Validation]
    C --> D[Compliance Engine]
    D --> E[Regulatory Data]
    E --> D
    D --> F[Structured Results]
    F --> B
    B --> G[Compliance Report]
```

The regulatory data, compliance logic and presentation layer
are separated so that each component can be independently
maintained and tested.

## Regulatory Scope

The prototype encodes selected baseline values from Palestinian
Council of Ministers Decision No. 6 of 2011, primarily Table 2
and Article 20(1).

The following parameters are checked:

1. Maximum building coverage
2. Maximum floor-area ratio
3. Maximum number of floors
4. Maximum building height
5. Minimum front setback
6. Minimum rear setback
7. Minimum side setback
8. Minimum garden area

## Installation

Clone the repository:

```bash
git clone https://github.com/beesanmari10/palestine-building-compliance.git
cd palestine-building-compliance
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open http://127.0.0.1:5001 in your browser.

## Testing

Run all automated tests:

```bash
python -m unittest discover -v
```

The current prototype has passed 14 automated test methods,
covering regulatory limits, boundary conditions, compliant
and non-compliant designs, missing parameters, invalid inputs
and Flask application behaviour.

Validation against anonymized real building projects is planned.

## Project Structure

```text
palestine-building-compliance/
├── app.py
├── engine.py
├── rules_data.py
├── test_engine.py
├── test_app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── practice/
├── README.md
├── LIMITS.md
└── VALIDATION.md
```

## Limitations

CodeForm is a preliminary compliance screening tool, not a
comprehensive building code assessment system.

It does not currently account for all regulatory exceptions,
conditional provisions, municipal amendments or special
planning requirements.

See [LIMITS.md](LIMITS.md) for further technical limitations.

The results do not constitute official building approval.

## Development

This project is part of my transition from architectural
engineering to computer science. It applies programming concepts
from CS50 and independent study to a practical engineering problem.

AI assistants were used for programming guidance, technical
explanations, code generation and debugging throughout development.

## Author

Bisan Maree

Architectural Engineer — Birzeit University

Ramallah, Palestine