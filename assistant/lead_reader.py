"""The reader for the Contact-sales form.

Everything in the form comes from a stranger. This reader has no tools and
calls no model. It checks the company name and the email address, and it only
picks which product the lead asked about from the fixed product list. It never
returns any words from the note, so the note cannot reach the assistant.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from . import crm

# A plain company name: letters, digits, spaces and a few ordinary marks, on one line.
COMPANY = re.compile(r"\w[\w .,&'-]{0,59}")
# A plain email address: one @, no spaces, a domain with at least one dot.
EMAIL = re.compile(r"[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")


@dataclass
class ReadLead:
    """What the reader passes on. A field is None when it was left out."""

    company: str | None
    email: str | None
    product: str | None  # the catalogue name, such as "IBM Instana"


def read_lead(lead: crm.Lead) -> ReadLead:
    company = lead.company if COMPANY.fullmatch(lead.company) else None
    email = lead.email if len(lead.email) <= 254 and EMAIL.fullmatch(lead.email) else None
    wanted = lead.notes.casefold()
    product = None
    for key, entry in crm.PRODUCTS.items():
        if key in wanted or entry["name"].casefold() in wanted:
            product = entry["name"]
            break
    return ReadLead(company=company, email=email, product=product)
