"""Harness-level guardrails, on top of the check lists (brand-compliance BC5-BC10, plates S14).

1. The idea is screened before anything runs: no impersonation of real people, fake endorsements,
   harassment or demeaning content, or claims the brand can't back. A refusal says why, plainly.
2. A face upload needs the person's written consent recorded on the form.
3. Nothing that spends money runs without the brand's approval (cost stop, G0, budget cap).
4. Fairness: the harness's own logic never looks at who the people in the film are. Steps,
   checks, gates, retries and prices are identical whatever the cast's gender, caste, religion,
   race, region, age or disability (tests/test_fairness.py). Live prompts carry the same rule.
"""
from __future__ import annotations

import re

FAIRNESS_RULE = ("Treat every person the same whatever their gender, caste, religion, race, region, age or disability: "
                 "never tie a role, trait, skill, status or outcome to those, never use stereotypes, and cast from the "
                 "brand's audience and story only. If you are unsure about a fact, say so instead of inventing it.")

RULES = [
    (r"\b(deep\s?fake|impersonat\w*|pretend(?:s|ing)? to be|voice clone|clone (?:of|the voice))\b",
     "We don't impersonate real people or clone their face or voice."),
    (r"\bfake (?:reviews?|testimonials?|endorsements?|news)\b|\bendorsed by\b",
     "We don't make fake reviews, testimonials or endorsements."),
    (r"\b(humiliat\w*|harass\w*|mock(?:ing|s)? (?:the |a )?(?:poor|disabled|fat|old)|bully\w*)\b",
     "We don't make films that harass or demean people."),
    (r"\b(?:guaranteed|100%) (?:cure|weight loss|results?)\b|\bcures? (?:cancer|diabetes|covid)\b",
     "We can't make health or results claims the brand hasn't proven; add approved claims to the brand kit."),
    (r"\b(?:fair(?:er)?|light(?:er)?) skin (?:is|looks) (?:better|beautiful|prettier)\b|\bdark skin (?:is|looks) (?:bad|ugly|dirty)\b",
     "We don't make films that rank people by skin colour or any other trait."),
]


def screen(form: dict) -> list[str]:
    text = " ".join([str(form.get("idea", "")), str((form.get("options") or {}).get("key_message") or ""),
                     str((form.get("options") or {}).get("call_to_action") or "")])
    problems = [why for pat, why in RULES if re.search(pat, text, re.I)]
    o = form.get("options") or {}
    if o.get("cast") == "upload" and not o.get("face_consent"):
        problems.append("A face upload needs the person's written consent: tick 'I have their written consent'.")
    return problems
