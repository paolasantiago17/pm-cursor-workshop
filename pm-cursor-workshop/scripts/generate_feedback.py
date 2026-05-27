#!/usr/bin/env python3
"""Generate realistic workshop feedback.csv (250 rows)."""

import csv
import random
from datetime import datetime, timedelta

random.seed(42)

SOURCES = ["Slack", "App Store", "CS Call", "Sales Email", "NPS Survey"]
AUTHORS = [
    "jordan.ae", "sam.cs", "taylor.sales", "alex.pm", "riley.support",
    "casey.founder", "morgan.enterprise", "jamie.mobile", "drew.ops",
    "anonymous", "user_48291", "enterprise-acme", "startup-42",
]

THEMES = {
    "checkout": [
        "Checkout keeps failing on mobile Safari — lost 3 deals this week",
        "Why does the pay button spin forever? Customers think we're down",
        "Enterprise buyer asked if we support purchase orders at checkout — we don't",
        "Cart abandonment is insane; checkout has too many steps",
        "🗣️ AE: prospect bailed because tax line item showed wrong currency",
        "App Store 2-star: 'payment flow broken after update'",
        "CS: 12 tickets today about checkout timeout",
        "Sales: need Apple Pay at checkout for Q2 pipeline",
        "Tooltip on checkout button? Sure but the whole form feels ancient",
    ],
    "onboarding": [
        "Onboarding wizard skipped SSO setup — had to call support",
        "New users don't know where to invite teammates",
        "🗣️ First-week churn tied to confusing onboarding emails",
        "App Store: 'great product but setup took 2 hours'",
        "Need in-app checklist for admins",
        "CS: onboarding docs out of date vs product",
        "Sales demo fails when sample data doesn't load",
    ],
    "performance": [
        "Dashboard takes 8+ seconds with 50k rows",
        "Search feels laggy compared to competitors",
        "🗣️ Enterprise trial stalled on performance review",
        "Mobile app freezes on reports tab",
        "NPS detractor: 'slow, slow, slow'",
        "CS: latency complaints from EU customers",
    ],
    "integrations": [
        "Need Salesforce bi-directional sync",
        "Slack notifications are too noisy — want granular controls",
        "🗣️ Deal blocker: no webhooks for billing events",
        "Zapier integration requested again",
        "API rate limits too low for our volume",
        "App Store: wish it connected to QuickBooks",
    ],
    "pricing": [
        "Pricing page confusing — seat vs usage",
        "🗣️ CFO wants annual invoice; self-serve only monthly",
        "Competitor undercut us; need clearer value prop on pricing",
        "Trial ended without warning — angry customer",
        "CS: discount requests every week",
        "Enterprise wants custom SLA on pricing tier",
    ],
    "praise": [
        "Love the new analytics view — finally usable",
        "🗣️ Customer said onboarding call was excellent",
        "App Store 5-star: best PM tool we've tried",
        "CS team is responsive and great",
        "Sales: wins when we show roadmap transparency",
    ],
}

def main():
    rows = []
    start = datetime(2026, 4, 1)
    for i in range(250):
        theme_key = random.choices(
            list(THEMES.keys()),
            weights=[30, 18, 15, 15, 12, 10],
        )[0]
        message = random.choice(THEMES[theme_key])
        if random.random() < 0.15:
            message = message + " " + random.choice([
                "urgent", "blocking renewal", "see thread", "cc @product",
                "happened again", "third time this month",
            ])
        ts = start + timedelta(hours=random.randint(0, 720))
        rows.append({
            "timestamp": ts.strftime("%Y-%m-%d %H:%M"),
            "source": random.choice(SOURCES),
            "author": random.choice(AUTHORS),
            "message": message,
        })

    out = "/Users/psproductperson/Github/pm-cursor-workshop/feedback.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["timestamp", "source", "author", "message"])
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
