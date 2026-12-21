# GeoTech test

## Files

- `report.pdf` – write-up (Parts 1–3, appendix: verdict table for Part 1)
- `data/customers.csv` – customer list with usual device
- `data/transactions.csv` – raw transactions
- `explore_data.ipynb` – main notebook: data validation, travel speed, shared device (SQL) / shared IP, risk score, Part 2 shared-device signal (retrospective and real-time)
- `checks.py` – check functions for ip, lat, lon, and `flag_shared_device` (Part 2 Q2 signal)
- `unit_test.py` – unit tests for `checks.py`
- `agent_flow.drawio.png` – Part 3 agent flow diagram
- `requirements.txt` – libraries needed

## Run

```bash
pip install -r requirements.txt
# open explore_data.ipynb -> Run All
pytest
```

Thank you for taking the time to review my work.
