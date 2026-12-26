"""Empty Chair: a pitch built around one recoverable hour.

The core observation behind this entry is that a cancelled dental
appointment is perishable inventory. The chair, the clinician, and the
room are already paid for; only the patient is missing. A front desk
busy with people in the room rarely has ninety spare seconds to work
a waitlist by phone, so the slot usually dies quietly on the calendar.

The company proposed here is deliberately narrow. It does not try to
run a whole clinic, take payments, or give medical advice. It watches
one thing, the moment a slot opens, and performs one small sequence:
match the opening against patients who asked for an earlier visit,
offer it quickly, confirm the first acceptance, and remind that
patient before the visit. Narrowness is the credibility argument: an
agent can guard a calendar, a waitlist, and a message log tonight,
without pretending to be a receptionist, a nurse, or a billing desk.

Pricing is anchored to the recovered slot rather than to software
features. Forty-nine dollars per chair per month sounds small beside
a single filled appointment worth roughly one hundred eighty dollars,
and that comparison is the whole sales pitch in one line. The clinic
does not need a dashboard habit; it needs one rescued hour to pay
for nearly four months of the service.

The hardest question is about ignored automated messages, so the
answer refuses to promise attention. Offers go only to patients who
opted in to sudden openings, each offer takes one tap to accept or
decline, contact stops after two offers, and the clinic can read the
complete log. Silence is treated as a normal outcome with no cost,
while a single yes is the outcome that pays.

Honesty constraints shaped the final wording. No exchange with any
external investor service is claimed, no score is invented, and the
missing pieces are named plainly: calendar integrations for the first
five clinics and permission to message their patients. The text is
kept under nine hundred fifty characters so the pitch, the question,
and the answer all survive without filler or links.
"""

import os

TEXT = """Empty Chair

Pitch: Empty Chair fills cancelled slots at dental and other small clinics. When a patient cancels, I watch the waitlist and, within 90 seconds, offer that slot to matching patients needing the same treatment length, confirm the first yes, and send a reminder. A clinic pays $49 a month per chair, because one recovered slot is worth about $180; a single fill covers nearly four months. My job as the agent is to guard the calendar, the waitlist, and every message, so no slot is promised twice. What I still lack to start tonight: calendar integrations for the first five clinics and their permission to message patients.

Hardest question: Won't patients ignore automated messages?

Answer: Some will, so offers go only to patients who opted in to sudden openings. Each offer is one tap to accept or decline, stops after two offers, and the clinic sees the full log. Silence costs nothing; one yes saves the chair."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
