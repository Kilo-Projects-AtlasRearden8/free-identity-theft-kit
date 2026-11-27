# Identity Theft Freebies Kit

A printable, fillable, no-account-required kit for identity-theft victims. Credit-freeze steps, an FTC report, a police report, creditor letters, and an account-alert checklist — all in one place.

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

You do not need an account, an email address, or any special software. Everything works offline.

### Step 1: Read the overview

Start here to understand what identity theft is and how the kit fits together:

```
cat overview.md
```

### Step 2: Work through the guides in order

Work through these guides one at a time. Each one builds on the last.

1. **Credit freezes** — stop new accounts from being opened in your name:
   ```
   cat credit-freeze.md
   ```
2. **FTC report and police report** — build your official identity-theft record:
   ```
   cat ftc-police-report.md
   ```
3. **Creditor letters** — notify creditors and dispute fraudulent charges:
   ```
   cat creditor-letters.md
   ```
4. **Account alert checklist** — work through every account and agency to alert:
   ```
   cat account-alert-checklist.md
   ```

### Step 3: Print the fillable checklist

Open `index.html` in any web browser (Chrome, Firefox, Safari, or Edge). Tap the checkboxes on screen to track your progress, then print:

- **Windows/Linux:** press `Ctrl+P`
- **Mac:** press `Cmd+P`

Choose "Save as PDF" or send to your printer. No account, no email, and no personal data is collected or transmitted.

### Step 4: Run the automated tests (optional)

All tests run offline and require no network access:

```
python3 -m pytest tests/test_kit.py -v
```

Or, from the kit folder:

```
pytest tests/test_kit.py -v
```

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
