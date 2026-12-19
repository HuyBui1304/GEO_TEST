# GeoTech test

## Files

- `data/customers.csv` – customer list with usual device
- `data/transactions.csv` – raw transactions
- `explore_data.ipynb` – main notebook: clean data, travel speed, shared device / IP, risk score
- `checks.py` – check functions for ip, lat, lon
- `unit_test.py` – unit tests for `checks.py`
- `requirements.txt` – libraries needed

## Run

```bash
pip install -r requirements.txt
# open explore_data.ipynb -> Run All
pytest
```
