# Sample Datasets

These sample datasets are provided for **demo purposes** — they do not require the full 
CICIDS 2017 dataset to run the dashboard.

## Files

| File | Rows | Description |
|------|------|-------------|
| `sample_traffic.csv` | 1,000 | Balanced sample across all 12 attack classes. Contains `Label` column. |
| `sample_attack_scenario.csv` | 100 | Simulated incident: 80% BENIGN + 20% mixed attacks. Contains `Label` column. |
| `sample_input_nolabel.csv` | 10 | Feature-only sample for Live Detection upload (no `Label`). |

## Usage

### In Dashboard (DEMO_MODE)

Set `DEMO_MODE = True` in `dashboard/config.py` to load sample data instead of the full dataset:

```python
# dashboard/config.py
DEMO_MODE = True
```

### In Live Detection

Upload `sample_input_nolabel.csv` to the **Live Detection** view to see predictions without 
providing your own network traffic data.

### Feature Columns (48 features)

All sample CSVs use the same 48 feature columns as the trained models:

- `Destination Port`, `Flow Duration`, `Total Fwd Packets`, `Total Backward Packets`
- Packet length statistics (Max, Min, Mean, Std) for Fwd and Bwd
- `Flow Bytes/s`, `Flow Packets/s`
- Inter-arrival time (IAT) statistics
- Flag counts (FIN, SYN, RST, PSH, ACK)
- And more...

> **Note:** These are synthetically generated samples for demonstration. 
> For real model evaluation, use the actual CICIDS 2017 dataset from 
> [UNB CIC](https://www.unb.ca/cic/datasets/ids-2017.html).
