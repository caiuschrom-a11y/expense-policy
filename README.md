# expense-policy

Generates corporate policies (expense, travel, remote-work, equity, etc.)
from a YAML intake. Sells to startups that need policies fast and
don't have an HR team.

## Pricing

- $99 per policy (one-time)
- $499 bundle (all 7 supported policies)
- $999/yr maintenance retainer (re-generate when laws change)

vs hiring an HR consultant ($2-10K/policy) or buying templates from
SHRM ($300-500 each, generic).

## Supported policy types

- `expense`, `travel`, `remote_work`, `equity_grants`, `vacation`,
  `code_of_conduct`, `data_security`

## Run

```powershell
cd C:\openclaw-products\expense-policy
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .
$env:ANTHROPIC_API_KEY="sk-ant-..."

policygen types
policygen generate --type expense --intake examples/expense-startup.yaml --out policies/expense.md
```
