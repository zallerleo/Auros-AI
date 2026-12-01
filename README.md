# MANIFEST — Production Intelligence

Cost analysis tools for live entertainment production companies: touring exhibitions, concerts, theatrical shows. Feed in install costs, consumables orders and truck inventory; get back the gap between current spend and optimal operations, as a one-page executive report.

## Tools

All tools live in `tools/`, run on the Python standard library, and have a `--demo` mode with built-in sample data.

| Tool | What it answers | Input |
|---|---|---|
| `install_analyzer.py` | Where is install money being wasted (labor, overtime, rentals, rework)? | CSV/Excel of install costs |
| `consumables_calculator.py` | How much tape, hardware, cable etc. should we order for this venue, vs. what we usually order? | Venue sq ft, zones, exhibit count; optional order-history CSV |
| `load_planner.py` | How many trucks do we actually need? (first-fit-decreasing bin packing vs. gut-feel count) | Inventory CSV, truck type, cost per truck |
| `savings_dashboard.py` | All three combined into one executive HTML report — the client deliverable | The inputs above |

## Quick start

```bash
# Full demo report → output/savings_report_<company>_<date>.html
python tools/savings_dashboard.py --demo --company "Demo Co" --show "Demo Show"

# Individual tools
python tools/install_analyzer.py --demo --format html -o output/install.html
python tools/consumables_calculator.py --sqft 40000 --zones 15 --exhibits 200 --type convention_center --output-dir output
python tools/load_planner.py --inventory items.csv --truck-type 53ft --cost-per-truck 2500

# Real client data
python tools/savings_dashboard.py --install-data install.csv --consumables-data orders.csv \
  --inventory items.csv --company "Client Name"
```

Run any tool with `--help` for the full option list and expected CSV columns.

### Optional: AI recommendations

`install_analyzer.py --ai` adds a Claude-written executive summary and 90-day action plan.

```bash
pip install -r requirements.txt
cp .env.example .env   # add ANTHROPIC_API_KEY
python tools/install_analyzer.py --data install.csv --ai
```

## Repo layout

```
tools/          The four analysis tools + _llm.py (Claude helper for --ai)
landing-page/   MANIFEST marketing site (static HTML)
output/         Generated reports (gitignored)
archive/        Code from the earlier AUROS agency phases — not maintained, kept for reference
```

## Status and limits

- Savings figures in demo mode come from synthetic data. Validate on a real tour's numbers before quoting them to a client.
- Load planning treats items as volume + weight only; real packing depends on geometry, stacking and load order.
- No tests yet.
