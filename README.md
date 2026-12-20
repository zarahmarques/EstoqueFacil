# Estoque Fácil

A local inventory management prototype developed to support small business owners in the clothing and apparel industry in Santa Cruz do Capibaribe, Pernambuco, Brazil.

## About the Project

Estoque Fácil is an academic extension project developed as part of the Systems Analysis and Development program.

The project aims to make inventory management more organized and accessible for small business owners, particularly those who work with clothing products and need to manage different product variations.

Its development was informed by challenges reported by local small business owners, including manual inventory tracking, difficulty identifying available products, and organizing stock by size, color, and model.

## Features

- Product registration with reference, audience, age group, segment, garment type, and model.
- Product variations by size and color.
- Consolidated inventory overview with detailed product variations.
- Stock entry and exit registration.
- Stock movement history.
- Low-stock identification based on minimum stock levels.
- Validation to prevent stock withdrawals greater than the available quantity.
- Product deactivation and reactivation.
- Dashboard with inventory summary indicators.

## Technologies

- **Python** — application logic.
- **Streamlit** — user interface.
- **SQLite** — local data storage.
- **Pandas** — tabular data organization and display.

## Project Structure

```text
EstoqueFacil/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
└── documentacao/
    ├── 01-plano-de-testes.md
    ├── 02-resultado-dos-testes.md
    ├── 03-evidencias/
    └── 04-historico-de-alteracoes.md
```

- `app.py`: Streamlit application interface.
- `database.py`: SQLite database initialization and data operations.
- `requirements.txt`: Python project dependencies.
- `documentacao/`: functional test plan, test results, and screenshots.

## Screenshots

### Dashboard

![Dashboard](documentacao/03-evidencias/01-dashboard-first-view.png)

### Product Registration

![Product registration](documentacao/03-evidencias/02-product-registration.png)

### Product Variations

![Product variations](documentacao/03-evidencias/03-product-variations.png)

### Stock Movement History

![Stock movement history](documentacao/03-evidencias/09-stock-entry-history.png)

### Low-Stock Alert

![Low-stock alert](documentacao/03-evidencias/10-low-stock-alert.png)

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/zarahmarques/EstoqueFacil.git
cd EstoqueFacil
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install the dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser at the local address provided by Streamlit.

## Data Storage

The application uses SQLite to store inventory information locally.

The database file (`estoque.db`) is created automatically in the project directory when the application initializes. It is not included in the repository, since each local installation creates its own database.

Once the dependencies are installed, the application can perform its local operations without an internet connection.

## Testing and Documentation

The project includes functional testing documentation and screenshots covering the main inventory operations.

See the `documentacao/` directory for:

- Functional test plan.
- Functional test results.
- Visual evidence of the tests.
- Project change history.

## Project Background

Estoque Fácil was developed as an extension project for the Systems Analysis and Development program, focusing on practical inventory management challenges faced by small clothing businesses in Santa Cruz do Capibaribe, Pernambuco, Brazil.