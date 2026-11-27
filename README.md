# Identity Theft Freebies Kit

A printable, fillable, no-account-required kit for identity-theft victims. Credit-freeze steps, FTC report, police report, creditor letters, and an account-alert checklist &mdash; all in one place.

Created by **Asdale Dynamics, LLC** (Indiana, formed October 2026), founded by Dylan Asdale, a registered nurse turned AI author. Asdale Dynamics publishes beginner-friendly AI education, books, and practical tools, including *The Massive AI Manual* and dylanasdale.github.io, which explain AI "like a friend would": plain English, step by step, never condescending.

## What is in the kit

| File | What it is |
|---|---|
| `overview.md` | Overview of the kit, what identity theft is, and how to use the guides |
| `credit-freeze.md` | Step-by-step credit freezes and fraud alerts at Equifax, Experian, and TransUnion |
| `ftc-police-report.md` | Filing an FTC Identity Theft Report and a police report |
| `creditor-letters.md` | Sample dispute, notification, and cease-communication letters |
| `account-alert-checklist.md` | Printable checklist of every account and agency to alert |
| `index.html` | Printable, fillable HTML checklist (works offline, in any browser) |
| `LICENSE` | MIT License |
| `idea.md` | Product idea and verdict record |
| `STATUS.md` | Build record and verification results |
| `tests/test_kit.py` | Automated offline tests |

## Usage

Read the guides on screen, or print `index.html` and fill it in by hand.

### Option 1: Read the Markdown guides

Open any Markdown file in a text editor, Markdown viewer, or on GitHub:

```
# Start here
cat overview.md

# Credit freezes and fraud alerts
cat credit-freeze.md

# FTC report and police report
cat ftc-police-report.md

# Creditor and dispute letters
cat creditor-letters.md

# Account alert checklist
cat account-alert-checklist.md
```

### Option 2: Print the fillable HTML checklist

1. Open `index.html` in any web browser (Chrome, Firefox, Safari, Edge).
2. Tap the checkboxes on screen to mark progress, or leave them blank to check off on paper.
3. Press `Ctrl+P` (Windows/Linux) or `Cmd+P` (Mac) to print.
4. Choose "Save as PDF" or send to your printer. No account, no email, and no data is collected.

### Option 3: Run the automated tests

```
python3 -m pytest tests/test_kit.py -v
```

Or, from the kit folder:

```
pytest tests/test_kit.py -v
```

All tests run offline and require no network access.

## Who this is for

Identity-theft victims who are non-technical adults and need printable, fillable paperwork without creating any account. Especially useful for anyone who panics and worries about missing steps.

## How it helps

Victims today bounce between IdentityTheft.gov, the FTC's PDF guide, bureau websites, and police stations, hand-writing notes on scrap paper and often missing steps or deadlines. This kit puts every step in order in one printable, fillable package: credit freezes at all three bureaus, FTC and police reports, sample creditor letters, and a complete account-alert checklist.

## Credit

This kit was created by **Asdale Dynamics, LLC**. Copyright (c) 2026 Asdale Dynamics, LLC.

## License

MIT License. See `LICENSE` for details.

## Disclaimer

Educational and informational purposes only. Not legal, financial, or medical advice. Contact an attorney, legal aid organization, or qualified professional for help with your specific situation.
