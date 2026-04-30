"""Generate corporate policies (expense, travel, remote-work, equity)."""

from __future__ import annotations

import os

import anthropic
from tenacity import retry, stop_after_attempt, wait_exponential

MODEL = "claude-sonnet-4-6"

POLICY_TYPES = {
    "expense": "Corporate expense reimbursement policy",
    "travel": "Business travel policy (flights, hotels, per diem)",
    "remote_work": "Remote work / hybrid work policy",
    "equity_grants": "Equity grant + vesting policy",
    "vacation": "Vacation / PTO policy",
    "code_of_conduct": "Code of conduct",
    "data_security": "Data security + acceptable use policy",
}


SYSTEM_PROMPT = """You generate corporate policies for early-to-mid-stage US tech startups.

Output: clean Markdown — the policy body, ready to paste into a Notion/handbook page.

Sections (vary by policy type but generally):
1. Purpose
2. Scope (who it applies to)
3. Specific rules with concrete numbers/limits
4. Approval / exception process
5. Effective date + revision cadence

Rules:
- US-baseline. State-specific (CA non-compete, NY pay transparency) flagged in a "review notes" appendix.
- Specific dollar limits / day counts where the intake provides them.
- Plain English. No legalese unless required for enforceability.
- After the policy body, include: ## Review Notes — bullet points for the
  user's attorney to verify (always include "have a licensed attorney review
  in your jurisdiction").
"""


@retry(stop=stop_after_attempt(2), wait=wait_exponential(min=1, max=4))
def generate_policy(*, policy_type: str, intake: dict, api_key: str | None = None) -> str:
    if policy_type not in POLICY_TYPES:
        raise ValueError(f"unsupported policy: {policy_type}")
    api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY not set")
    client = anthropic.Anthropic(api_key=api_key)

    intake_block = "\n".join(f"- {k}: {v}" for k, v in intake.items())
    user = f"""Generate a {POLICY_TYPES[policy_type]}.

## Intake
{intake_block}"""

    resp = client.messages.create(
        model=MODEL, max_tokens=4500,
        system=[{"type": "text", "text": SYSTEM_PROMPT, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": user}],
    )
    return resp.content[0].text.strip()
