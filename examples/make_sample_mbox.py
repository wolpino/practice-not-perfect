#!/usr/bin/env python3
"""Rebuild examples/sample.mbox: a made-up job search for Bea Winters.

Every company, person, and address here is fictional. Company domains use the
reserved `.example` ending, so they can never belong to a real company.

    python3 examples/make_sample_mbox.py

What the sample covers:

| Company                | What happens                                            |
|------------------------|---------------------------------------------------------|
| Stakeholder Health     | Full loop -> offer (the example company in data/)       |
| Magic Box Software     | Recruiter -> HM -> coding assessment -> rejected        |
| Scythe Security        | Recruiter -> HM -> Bea withdraws after her offer        |
| Bronze Analytics       | Recruiter call -> rejected                              |
| Slayground             | Recruiter call -> rejected (role glued onto the name)  |
| Garlic Press           | Invited to a call, then silence (confirmation check)   |
| Mayor's Office Digital | Call canceled before the loop (withdrew, not interview) |
| Crossfunctional        | Application -> rejected, no interview                   |
| Sunnyday Scheduling    | Application only, no reply                              |
| Watchtower Recruiting  | Agency email (noise: wrong company)                     |
| "Bea Winters"          | Scheduling tool puts her name where a company goes      |
"""

from __future__ import annotations

import mailbox
from email.message import EmailMessage
from email.utils import format_datetime
from datetime import datetime, timezone
from pathlib import Path

BEA = "Bea Winters <bea.winters@example.com>"
SH = "stakeholderhealth.example"

EMAILS = [
    # --- Stakeholder Health: the full loop ---
    ("2026-08-04", f"Stakeholder Health Careers <careers@{SH}>", BEA,
     "Thank you for applying to Stakeholder Health!",
     "Hi Bea,\n\nThanks for applying for Senior Full-Stack Engineer. Every stakeholder, one calendar.\n"
     "Our team will review your application and reach out if there's a fit.\n\nStakeholder Health Recruiting"),
    ("2026-08-07", f"Katya <katya@{SH}>", BEA,
     "Intro call with Stakeholder Health",
     "Hi Bea,\n\nI'm Katya, the recruiter for the Senior Full-Stack Engineer role. Do you have 30 minutes "
     "for a phone screen next week? I'd love to hear what you're looking for, and I'll want to talk "
     "compensation expectations early, so have a range in mind.\n\nKatya"),
    ("2026-08-13", f"Katya <katya@{SH}>", BEA,
     "Next steps with Stakeholder Health",
     "Hi Bea,\n\nGreat talking yesterday! Bertram Gale, our hiring manager, would like to meet you. "
     "He runs the scheduling platform team. Here's his calendar link.\n\nKatya"),
    ("2026-08-20", f"Katya <katya@{SH}>", BEA,
     "Interview with Stakeholder Health: The Powerless Round",
     "Hi Bea,\n\nBertram enjoyed your conversation. Next is what we call The Powerless Round: a 60-minute "
     "live coding interview with Juniper Rosewood. No AI assistants and no autocomplete. Just you, a plain "
     "editor, and one problem. Talk through your thinking.\n\nKatya"),
    ("2026-08-26", f"Katya <katya@{SH}>", BEA,
     "Next steps with Stakeholder Health: The Trials",
     "Hi Bea,\n\nYou passed The Powerless Round! Next is The Trials, our three-part take-home: (1) fix a "
     "double-booking bug, (2) add a waitlist endpoint, (3) write up what you'd do with another week. "
     "Plan on about 3 hours. Lupe and Leander Harper will review it with you.\n\nKatya"),
    ("2026-08-27", f"Lupe <lupe@{SH}>", BEA,
     "Rescheduling your take-home review",
     "Hi Bea,\n\nSorry, I can't do the 28th (I never schedule anything on a full moon). Could we move your "
     "take-home review to September 2 at the same time?\n\nLupe"),
    ("2026-09-03", f"Katya <katya@{SH}>", BEA,
     "Interview with Stakeholder Health: final round (Library Session)",
     "Hi Bea,\n\nThe team loved your Trials write-up. Your final round is the Library Session: a 90-minute "
     "system design conversation with Juniper Rosewood, Leander Harper, Cornelia (our product lead), and "
     "Thorne, who is our bar raiser for this loop.\n\nKatya"),
    ("2026-09-09", f"Katya <katya@{SH}>", BEA,
     "Your offer from Stakeholder Health",
     "Hi Bea,\n\nI'm thrilled to say we're extending you an offer for Senior Full-Stack Engineer! The offer "
     "letter is attached. Compensation details are in the letter. Can we talk tomorrow?\n\nKatya"),
    ("2026-09-10", BEA, f"Katya <katya@{SH}>",
     "Re: Your offer from Stakeholder Health",
     "Hi Katya,\n\nThank you! I'm happy to accept. Looking forward to it.\n\nBea"),

    # --- Magic Box Software: rejected at the technical round ---
    ("2026-08-06", "Magic Box Software <jobs@magicbox.example>", BEA,
     "Thanks for applying to Magic Box Software",
     "We received your application for Software Engineer and will be in touch."),
    ("2026-08-14", "Rowan at Magic Box <rowan@magicbox.example>", BEA,
     "Interview with Magic Box Software",
     "Hi Bea, I'd like to set up a 30-minute recruiter phone screen. Does Thursday work?"),
    ("2026-08-21", "Rowan at Magic Box <rowan@magicbox.example>", BEA,
     "Next steps with Magic Box Software",
     "Hi Bea, next up is a conversation with our hiring manager. Booking link below."),
    ("2026-08-28", "Rowan at Magic Box <rowan@magicbox.example>", BEA,
     "Coding assessment from Magic Box Software",
     "Hi Bea, please complete the 90-minute coding assessment within the next week."),
    ("2026-09-08", "Rowan at Magic Box <rowan@magicbox.example>", BEA,
     "Update from Magic Box Software",
     "Hi Bea, thank you for completing the coding assessment. Unfortunately, we've decided not to move "
     "forward at this time."),

    # --- Scythe Security: Bea withdraws after her offer ---
    ("2026-08-15", "Scythe Security Talent <talent@scythesecurity.example>", BEA,
     "Thank you for your interest in Scythe Security",
     "We received your application and will review it shortly."),
    ("2026-08-22", "Quinn <quinn@scythesecurity.example>", BEA,
     "Interview with Scythe Security",
     "Hi Bea, can we do a 30-minute intro call this week? I'm the recruiter for the full-stack role."),
    ("2026-09-01", "Quinn <quinn@scythesecurity.example>", BEA,
     "Next steps with Scythe Security",
     "Hi Bea, the hiring manager would like to meet. Interview invite to follow."),
    ("2026-09-11", BEA, "Quinn <quinn@scythesecurity.example>",
     "Withdrawing my application",
     "Hi Quinn, thank you for your time. I've accepted another offer, so I'd like to withdraw from the "
     "process. I enjoyed meeting the team.\n\nBea"),

    # --- Bronze Analytics: rejected after the recruiter call ---
    ("2026-08-05", "Bronze Analytics <careers@bronzeanalytics.example>", BEA,
     "Thank you for applying to Bronze Analytics",
     "We received your application."),
    ("2026-08-12", "Sam at Bronze <sam@bronzeanalytics.example>", BEA,
     "Intro call with Bronze Analytics",
     "Hi Bea, I'd love to set up a 20-minute intro call about the Product Engineer role."),
    ("2026-08-20", "Sam at Bronze <sam@bronzeanalytics.example>", BEA,
     "Following up from Bronze Analytics",
     "Hi Bea, thanks for chatting. Unfortunately, we're moving forward with other candidates whose "
     "experience is closer to the role."),

    # --- Slayground: sent through an ATS, so the subject carries the company name (misparse) ---
    ("2026-08-20", "Slayground <no-reply@ashbyhq.com>", BEA,
     "Thanks for applying to Slayground - Senior Full-Stack Engineer",
     "Thanks for applying! We'll review your application soon."),
    ("2026-08-28", "Slayground <no-reply@ashbyhq.com>", BEA,
     "Interview with Slayground : Bea Winters",
     "Your interview is confirmed: 30-minute recruiter screen."),
    ("2026-09-05", "Slayground <no-reply@ashbyhq.com>", BEA,
     "Your application to Slayground",
     "Hi Bea, unfortunately we won't be moving forward with your application."),

    # --- Garlic Press: invited, then nothing (confirmation check) ---
    ("2026-08-12", "Garlic Press Jobs <jobs@garlicpress.example>", BEA,
     "Thanks for applying to Garlic Press",
     "We received your application."),
    ("2026-08-19", "Dev at Garlic Press <dev@garlicpress.example>", BEA,
     "Intro call with Garlic Press",
     "Hi Bea, pick any time on my calendar for a quick intro call."),

    # --- Mayor's Office Digital: canceled before the loop started ---
    ("2026-08-18", "Mayor's Office Digital <hiring@mayorsoffice.example>", BEA,
     "Thank you for applying to Mayor's Office Digital",
     "We received your application."),
    ("2026-08-25", "Google Calendar <calendar-notification@google.com>", BEA,
     "Invitation: Intro call with Mayor's Office Digital",
     "You have been invited to: Intro call with Mayor's Office Digital, Aug 29."),
    ("2026-08-27", "Google Calendar <calendar-notification@google.com>", BEA,
     "Canceled event: Intro call with Mayor's Office Digital",
     "This event has been canceled. Bea Winters declined."),

    # --- Crossfunctional: rejected with no interview ---
    ("2026-08-10", "Crossfunctional <jobs@crossfunctional.example>", BEA,
     "Thank you for applying to Crossfunctional",
     "We received your application."),
    ("2026-08-25", "Crossfunctional <jobs@crossfunctional.example>", BEA,
     "Your application to Crossfunctional",
     "Unfortunately, we've decided to move forward with other candidates."),

    # --- Sunnyday Scheduling: application only ---
    ("2026-08-11", "Sunnyday Scheduling <no-reply@hire.lever.co>", BEA,
     "Thank you for applying to Sunnyday Scheduling",
     "We received your application and will be in touch."),

    # --- Noise ---
    ("2026-08-16", "Hank <hank@watchtowerrecruiting.example>", BEA,
     "Senior Full-Stack role, client confidential",
     "Hi Bea, I'm recruiting for a confidential client. Open to an interview this week?"),
    ("2026-08-27", "GoodTime <no-reply@goodtime.io>", BEA,
     "Interview with Bea Winters",
     "Your interview with Magic Box Software has been scheduled."),
    ("2026-11-20", "LinkedIn Job Alerts <jobs-noreply@linkedin.com>", BEA,
     "12 new jobs for Senior Full-Stack Engineer",
     "New jobs that match your search."),
]


def build(path: Path) -> int:
    if path.exists():
        path.unlink()
    box = mailbox.mbox(str(path))
    for i, (day, frm, to, subject, body) in enumerate(EMAILS):
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = frm, to, subject
        hour = 9 + i % 8
        msg["Date"] = format_datetime(datetime.fromisoformat(f"{day}T{hour:02d}:00:00").replace(tzinfo=timezone.utc))
        msg["Message-ID"] = f"<sample-{i}@sample.example>"
        msg["X-Gmail-Labels"] = "job hunt"
        msg.set_content(body)
        mmsg = mailbox.mboxMessage(msg)
        mmsg.set_from("MAILER-DAEMON", datetime.fromisoformat(day).timetuple())  # fixed, so the file is reproducible
        box.add(mmsg)
    box.flush()
    box.close()
    return len(EMAILS)


if __name__ == "__main__":
    out = Path(__file__).with_name("sample.mbox")
    print(f"Wrote {build(out)} emails to {out}")
