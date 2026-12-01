<p align="center">
  <img src="assets/animated-banner.svg" alt="Smart Life Planner - Pakistan Trip Planner and Monthly Budget Manager (animated banner)" width="100%">
</p>

<p align="center">
  <a href="https://maidaasif.github.io/python-smart-life-planner/"><img alt="Live preview" src="https://img.shields.io/badge/live-preview-F2B84B?style=for-the-badge"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-1F7A6B?style=for-the-badge&logo=python&logoColor=white">
  <a href="https://github.com/MaidaAsif/python-smart-life-planner/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/MaidaAsif/python-smart-life-planner/actions/workflows/tests.yml/badge.svg"></a>
  <img alt="PDF by ReportLab" src="https://img.shields.io/badge/PDF-ReportLab-F2B84B?style=for-the-badge">
  <img alt="Currency PKR" src="https://img.shields.io/badge/currency-PKR-0B2E2A?style=for-the-badge">
  <img alt="Interface CLI" src="https://img.shields.io/badge/interface-CLI-555555?style=for-the-badge">
</p>

<p align="center">
  <b>A modular, object-oriented Python CLI that plans trips across Pakistan and manages your monthly budget.</b><br>
  Every number is calculated, never guessed. Every suggestion is verified against your budget.
</p>

<p align="center">
  <a href="#-overview">Overview</a> ·
  <a href="#-live-preview">Live preview</a> ·
  <a href="#-installation-and-execution">Install</a> ·
  <a href="#-how-it-works">How it works</a> ·
  <a href="#-architecture-and-flowcharts">Diagrams</a> ·
  <a href="#-cost-formulas-and-assumptions">Formulas</a> ·
  <a href="#-testing">Testing</a> ·
  <a href="#-author">Author</a>
</p>

---

## 📑 Contents

- [Overview](#-overview)
- [Live preview](#-live-preview)
- [Installation and execution](#-installation-and-execution)
- [Features](#-features)
- [How it works](#-how-it-works)
- [Architecture and flowcharts](#-architecture-and-flowcharts)
- [Optimization approach](#-optimization-approach)
- [Cost formulas and assumptions](#-cost-formulas-and-assumptions)
- [Project structure](#-project-structure)
- [Edge cases and validation](#-edge-cases-and-validation)
- [PDF reports](#-pdf-reports)
- [Sample output](#-sample-output)
- [Testing](#-testing)
- [FAQ and troubleshooting](#-faq-and-troubleshooting)
- [Author](#-author)

---

## 📖 Overview

Planning a trip or a month of household spending usually means redoing a spreadsheet every time something changes. **Smart Life Planner** replaces that with two tools in one menu-driven app:

| Tool | What it does |
|---|---|
| 🏔️ **Pakistan Trip Planner** | Itemized PKR cost estimate, strict feasibility check, calculated alternatives for over-budget trips, safe draft/confirm/cancel editing, day-wise itinerary, PDF report |
| 💰 **Monthly Budget Manager** | Home & Kitchen and Personal Finance budgets, custom categories, planned vs. actual spending, overspending alerts, net savings, PDF report |

**Why it is different**

- **Deterministic model.** All costs are in PKR with documented assumptions.
- **Calculated optimization.** Each alternative is fully recalculated and rejected if it still exceeds your budget.
- **Safe editing.** Changes happen on a draft clone. Cancel and your confirmed plan is untouched.
- **Resilient storage.** JSON persistence recovers from missing or corrupt files. PDFs are only generated for confirmed plans.

<p align="center">
  <img src="assets/flow.svg" alt="Animated pipeline: input, validate, calculate, check feasibility, optimize, confirm, export PDF" width="100%">
</p>

### Problem statement

Planning a trip in Pakistan and managing a month of spending share the same hard part: costs change whenever a decision changes. Add a traveller, drop a night or buy something unplanned, and the whole sheet needs redoing. When the money falls short, a plain total does not say *why*, or what to change. Smart Life Planner answers four questions with calculation instead of guesswork:

1. What will this trip cost, itemized, in PKR?
2. Is it affordable, and by exactly how much is it not?
3. Which changes (fewer people, fewer days, another destination, other preferences) would make it affordable, with each one fully re-priced?
4. Where is this month's money going, and are we saving or overspending?

---

## 🌐 Live preview

Try the app's calculations in your browser, with nothing to install.

<p align="center">
  <a href="https://maidaasif.github.io/python-smart-life-planner/"><img alt="Open the live preview" src="https://img.shields.io/badge/%E2%96%B6%20Open%20the%20live%20preview-1F7A6B?style=for-the-badge"></a>
</p>

| Tool | Direct link | What you can do |
|---|---|---|
| Start screen | [Open](https://maidaasif.github.io/python-smart-life-planner/) | Choose a tool |
| 🏔️ Trip Planner | [Open](https://maidaasif.github.io/python-smart-life-planner/#trip) | Change budget, travellers, days and nights. Watch the itemized cost, the summit gauge, the feasibility verdict and the live alternatives |
| 💰 Budget Manager | [Open](https://maidaasif.github.io/python-smart-life-planner/#budget) | Switch between Home & Kitchen and Personal Finance, add categories and expenses, see alerts and net savings, confirm the budget, then download its PDF |
| ⬇ Download PDF | Button in the top bar and at the end of each tool | Saves a real A4 PDF of your current trip or budget, built in your browser with the author footer and page numbers on every page |

**Publish it yourself (GitHub Pages)**

1. Push the repository to GitHub.
2. Open **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, pick `main` and the `/docs` folder, then **Save**.
4. After about a minute the preview is live at `https://maidaasif.github.io/python-smart-life-planner/`.

Other ways to open it:

- Open [`docs/index.html`](docs/index.html) directly in any browser.
- Use [htmlpreview.github.io](https://htmlpreview.github.io/?https://github.com/MaidaAsif/python-smart-life-planner/blob/main/docs/index.html) without enabling Pages.

> The preview is a standalone page that re-implements the documented formulas for demonstration. The Python application remains the source of truth.

---

## 🚀 Installation and execution

**Requirements:** Python 3.10 or newer.

```bash
# 1. Clone
git clone https://github.com/MaidaAsif/python-smart-life-planner.git
cd python-smart-life-planner

# 2. (Optional) create a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies (pytest, reportlab)
pip install -r requirements.txt

# 4. Run
python main.py
```

### Developer configuration

Before generating PDFs, edit `config/developer.json`:

```json
{
  "developer_name": "Your Name",
  "github_username": "MaidaAsif",
  "email": "your-email@example.com"
}
```

Every PDF page footer shows these details plus the page number. Never add passwords or API keys.

### Main menu

```text
MAIN MENU
1. Pakistan Trip Planner
2. Monthly Budget Manager
3. View Previous Reports
4. Developer Information
5. Exit
```

---

## ✨ Features

| 🏔️ Trip planner | 💰 Budget manager |
|---|---|
| Nine sample destinations: Murree, Nathiagali, Swat, Kalam, Hunza, Skardu, Naran, Lahore, Islamabad | Home & Kitchen and Personal Finance monthly budgets |
| Separate trip days and nights; zero-night trips supported | Default and custom categories, rename and remove unused ones |
| Rooms use ceiling division; zero nights give zero accommodation | Dated actual expenses with unique IDs, safe update and delete |
| Emergency allowance is 10% of the estimated subtotal | Planned vs. actual per category, remaining balance |
| Budget, Standard and Premium tiers adjust accommodation, transport and activities | Category-wise and overall overspending alerts |
| Status: Within Budget, Exactly Within Budget, Over Budget | Net savings amount and percentage, unallocated budget |
| Alternatives are recalculated and filtered against the full budget | JSON persistence |
| Draft, confirm or cancel before anything is saved | Confirmed budgets export to a multi-page PDF |

---

## 🔍 How it works

**Trip Planner, step by step**

1. Each input is checked by `utils/validators.py` as it is typed. Invalid values print an `[Input Error]` and re-prompt, so bad data never reaches the calculators.
2. `TripPlanner` looks up the destination in `data/destinations.json` and builds a **draft** plan.
3. `TripCostCalculator` prices transport, rooms, food, activities and the 10% emergency allowance. `TripFeasibilityChecker` compares the total with the budget.
4. If the plan is over budget, `TripOptimizer` generates candidates. Each is re-priced by the same calculator and re-checked by the same checker. Only those that fit are kept and ranked.
5. Edits apply to a **clone** of the plan. **Confirm** saves it to `data/trips.json`. **Cancel** discards it, so the earlier confirmed plan is never touched.
6. Only a confirmed plan can be exported to PDF.

**Budget Manager, step by step**

1. A budget is created for a month and type, with default categories (or custom ones you add).
2. Planned amounts are set per category. If planned totals exceed the available amount you are warned, and the unallocated amount goes negative rather than being hidden.
3. Each expense gets a unique ID. `Counter` totals actual spending per category and `defaultdict` groups the records.
4. The summary flags overspending and computes remaining balance, net savings and savings percentage.
5. Confirming the budget generates the monthly PDF.

```mermaid
mindmap
  root((Smart Life Planner))
    Trip Planner
      Cost model
        Rooms by ceiling
        Days versus nights
        Ten percent emergency allowance
      Feasibility
        Within Budget
        Exactly Within Budget
        Over Budget
      Optimization
        Verified alternatives
        Hundred point score
      Safe editing
        Draft clone
        Confirm or cancel
    Budget Manager
      Planned versus actual
      Overspending alerts
      Net savings
      Custom categories
    Engineering
      OOP classes
      collections module
      Input validation
      JSON persistence
      pytest
    Output
      ReportLab PDF
      Developer footer
```

---

## 🧭 Architecture and flowcharts

The app has four layers. The UI never touches files directly, and services never print.

![Smart Life Planner architecture diagram](assets/architecture.svg)

```mermaid
flowchart TB
    subgraph UI["Interface layer"]
        M["main.py<br/>SmartLifePlanner CLI"]
    end

    subgraph SVC["Service layer"]
        TP["TripPlanner"]
        TC["TripCostCalculator"]
        TF["TripFeasibilityChecker"]
        TO["TripOptimizer"]
        BM["MonthlyBudgetManager"]
        RG["ReportGenerator"]
    end

    subgraph DOM["Domain models"]
        BR["BaseRecord"]
        D["Destination"]
        T["TripPlan"]
        B["Budget"]
        E["Expense"]
    end

    subgraph INF["Infrastructure"]
        DM["DataManager<br/>JSON persistence"]
        PDF["PDFReportGenerator<br/>ReportLab"]
        V["validators / calculations"]
    end

    M --> TP
    M --> BM
    M --> RG
    M --> PDF
    TP --> TC --> TF --> TO
    TP --> DM
    BM --> DM
    RG --> DM
    PDF --> RG
    SVC --> DOM
    M --> V
    DM --> FILES[("data/*.json")]
    PDF --> OUT[("reports/*.pdf")]
```

### Application flow

```mermaid
flowchart TD
    START(["python main.py"]) --> MENU{"Main menu"}
    MENU -->|1| TRIP["Pakistan Trip Planner"]
    MENU -->|2| BUDGET["Monthly Budget Manager"]
    MENU -->|3| REPORTS["View previous reports"]
    MENU -->|4| DEV["Developer information"]
    MENU -->|5| EXIT(["Exit"])
    TRIP --> MENU
    BUDGET --> MENU
    REPORTS --> MENU
    DEV --> MENU
```

### Trip planning pipeline

```mermaid
flowchart LR
    IN["User inputs"] --> VAL["Validate"]
    VAL --> CALC["Calculate PKR cost"]
    CALC --> FEAS{"Within budget?"}
    FEAS -->|Yes| DRAFT["Draft plan"]
    FEAS -->|No| OPT["Generate alternatives"]
    OPT --> CHECK["Recalculate and verify each one"]
    CHECK --> RANK["Rank by 100-point score"]
    RANK --> DRAFT
    DRAFT --> CONF{"Confirm?"}
    CONF -->|Yes| SAVE["Save to trips.json"]
    SAVE --> PDF["Generate PDF"]
    CONF -->|No| BACK["Keep previous plan"]
```

### Draft, confirm and cancel safety

Edits never touch the confirmed plan until you say so.

```mermaid
stateDiagram-v2
    [*] --> Draft: Create plan
    Draft --> Confirmed: Confirm
    Confirmed --> Editing: Modify (clone made)
    Editing --> Confirmed: Confirm (replaces previous)
    Editing --> Confirmed: Cancel (previous kept)
    Confirmed --> PDFReady: Generate PDF
    PDFReady --> [*]
```

### Budget manager flow

```mermaid
flowchart TD
    A["Create or select budget"] --> B["Set categories and planned amounts"]
    B --> C["Record expenses"]
    C --> D["Analyze: Counter + defaultdict"]
    D --> E{"Overspending?"}
    E -->|Category| F["Category alert"]
    E -->|Overall| G["Overall alert"]
    E -->|No| H["Net savings and savings %"]
    F --> H
    G --> H
    H --> I["Confirm budget"]
    I --> J["Monthly PDF report"]
```

### Recording an expense

```mermaid
flowchart TD
    A(["Start"]) --> B["Choose category"]
    B --> C{"Category exists?"}
    C -->|No| E1["Show error"] --> Z(["End"])
    C -->|Yes| D["Enter amount"]
    D --> F{"Positive number?"}
    F -->|No| E2["Show input error and re-prompt"] --> D
    F -->|Yes| G["Enter description"]
    G --> H{"Not empty?"}
    H -->|No| E3["Show input error and re-prompt"] --> G
    H -->|Yes| I{"Date given?"}
    I -->|Yes| J["Validate date"]
    I -->|No| K["Use today"]
    J --> L["Create unique expense ID"]
    K --> L
    L --> M["Add expense to the budget"]
    M --> N["Recount category totals"]
    N --> O{"Category or total over plan?"}
    O -->|Yes| P["Show overspending alert"]
    O -->|No| Q["Show recorded message"]
    P --> R["Save budget"]
    Q --> R
    R --> Z
```

### Planning and optimizing a trip (sequence)

```mermaid
sequenceDiagram
    actor U as User
    participant CLI as SmartLifePlanner
    participant TP as TripPlanner
    participant TC as TripCostCalculator
    participant TF as TripFeasibilityChecker
    participant TO as TripOptimizer
    participant DM as DataManager

    U->>CLI: Enter trip details
    CLI->>TP: create_trip_plan(...)
    TP->>TC: calculate(...)
    TC-->>TP: TripCostBreakdown
    TP->>TF: check(...)
    TF-->>TP: FeasibilityResult
    alt Over Budget
        TP->>TO: build alternatives
        loop each candidate
            TO->>TC: recalculate in full
            TO->>TF: verify within budget
        end
        TO-->>TP: ranked alternatives
    end
    TP-->>CLI: draft plan with analysis
    CLI-->>U: Show cost, shortage, alternatives
    U->>CLI: Confirm
    CLI->>TP: confirm_plan()
    TP->>DM: save to trips.json
    DM-->>CLI: saved
```

### PDF generation (sequence)

```mermaid
sequenceDiagram
    actor U as User
    participant CLI as SmartLifePlanner
    participant RG as ReportGenerator
    participant DM as DataManager
    participant PDF as PDFReportGenerator

    U->>CLI: Generate PDF
    CLI->>RG: Validate confirmed record
    RG-->>CLI: OK or error
    CLI->>DM: Load developer.json (validate)
    DM-->>CLI: Name, GitHub, email
    CLI->>PDF: Render report
    PDF->>PDF: Build tables, itinerary, footers
    PDF-->>CLI: reports/*.pdf (unique name)
    CLI->>RG: Save report metadata
    CLI-->>U: Path to PDF
```

### Class relationships

```mermaid
classDiagram
    direction LR

    class BaseRecord {
        +record_id
        +created_at
        +to_dict()
        +from_dict()
    }
    BaseRecord <|-- Destination
    BaseRecord <|-- TripPlan
    BaseRecord <|-- Expense
    BaseRecord <|-- Budget

    class SmartLifePlanner {
        +run()
    }
    class TripPlanner
    class MonthlyBudgetManager
    class ReportGenerator
    class PDFReportGenerator
    class DataManager
    class TripCostCalculator
    class TripFeasibilityChecker
    class TripOptimizer

    SmartLifePlanner --> TripPlanner
    SmartLifePlanner --> MonthlyBudgetManager
    SmartLifePlanner --> ReportGenerator
    SmartLifePlanner --> PDFReportGenerator
    SmartLifePlanner --> DataManager
    TripPlanner --> TripCostCalculator
    TripPlanner --> TripFeasibilityChecker
    TripPlanner --> TripOptimizer
    TripPlanner --> DataManager
    MonthlyBudgetManager --> DataManager
    PDFReportGenerator --> ReportGenerator
    PDFReportGenerator --> DataManager
```

### Data model

```mermaid
erDiagram
    DESTINATION ||--o{ TRIP_PLAN : "is visited in"
    TRIP_PLAN ||--o| COST_BREAKDOWN : "is priced by"
    BUDGET ||--o{ EXPENSE : contains
    TRIP_PLAN ||--o{ REPORT : "exported as"
    BUDGET ||--o{ REPORT : "exported as"

    TRIP_PLAN {
        string plan_id
        string destination_name
        int days
        int nights
        int travellers
        string feasibility_status
        bool confirmed
    }
    COST_BREAKDOWN {
        float subtotal
        float emergency
        float total_cost
    }
    BUDGET {
        string budget_type
        string month
        bool confirmed
    }
    EXPENSE {
        string expense_id
        string category
        float amount
        string description
        string date
    }
    REPORT {
        string report_id
        string report_type
        string generated_at
        string pdf_path
    }
```

### User journey

```mermaid
journey
    title Planning a trip, start to PDF
    section Plan
      Enter trip details: 5: User
      Review cost and feasibility: 4: User
    section Optimize
      Compare verified alternatives: 5: User
      Apply one alternative: 4: User
    section Finish
      Confirm the plan: 5: User
      Export the PDF: 5: User
```

---

## 🎯 Optimization approach

Nothing the optimizer shows is hardcoded. Each strategy builds a candidate plan, and the candidate is re-priced from scratch. Four strategies rebuild the plan and are re-verified. "Increase budget" is the exact shortage.

```mermaid
flowchart TD
    OVER(["Plan is Over Budget"]) --> S1["Increase budget<br/>exact shortage"]
    OVER --> S2["Reduce travellers<br/>largest affordable group"]
    OVER --> S3["Reduce duration<br/>longest affordable trip"]
    OVER --> S4["Change destination<br/>cheaper matches"]
    OVER --> S5["Adjust preferences<br/>tier, transport, hotel"]
    S2 --> V
    S3 --> V
    S4 --> V
    S5 --> V
    V{"Recalculate in full<br/>total within budget?"}
    V -->|No| DROP["Rejected"]
    V -->|Yes| SCORE["Score out of 100"]
    SCORE --> TOP["Top ranked alternatives"]
```

If nothing fits (for example, even one traveller exceeds the budget), the app says so instead of inventing a recommendation. Survivors get a 100-point score:

| Criterion | Points | Formula |
|---|---|---|
| Travellers preserved | 30 | `(alt_travellers / original_travellers) × 30` |
| Duration preserved | 25 | `(alt_days / original_days) × 25` |
| Destination match | 25 | `25` same destination · `18` preferred type · `15` same category · `6` otherwise |
| Affordability margin | 20 | `min(20.0, (remaining / budget) × 40 + 5)` |

```mermaid
pie showData title Score weights (100 points)
    "Travellers preserved" : 30
    "Duration preserved" : 25
    "Destination match" : 25
    "Affordability margin" : 20
```

---

## 🧮 Cost formulas and assumptions

| Item | Formula |
|---|---|
| Transportation | `transport_rate_per_person × travellers` |
| Rooms required | `ceil(travellers / room_capacity)` |
| Accommodation | `room_rate_per_night × required_rooms × nights` (`PKR 0.00` if `nights == 0`) |
| Food | `food_rate_per_person_day × travellers × days` |
| Activities and misc | `(activities_per_person × travellers) + (misc_per_day × days)` |
| Emergency allowance | `10% × Subtotal` |
| **Total** | `Subtotal + Emergency allowance` |
| Cost per person | `Total / travellers` |

**Tier multipliers.** `Standard + Bus + Standard Hotel` uses the baseline destination rates (`1.0×`). `Budget` scales rates by `0.75×-0.85×` and `Premium` by `1.40×-1.65×`. Transport and accommodation options adjust their own components.

**Assumptions**

- **Estimates only.** Every rate in `data/destinations.json` is a planning estimate in PKR, not a live market price or guaranteed quotation. The app does not query live transport or hotel rates.
- **Days and nights are separate.** Food is charged per **day**, rooms per **night**. A trip with `0` nights has `PKR 0.00` accommodation.
- **Nights never exceed days.** Allowed ranges are `1-50` travellers and `1-30` days.
- **Activities** are charged once per person. **Miscellaneous** costs are charged per day.
- **The emergency allowance** is part of the total compared with the budget.
- **Boundaries are exact.** Total equal to budget is *Exactly Within Budget*. PKR 1 more is *Over Budget*. PKR 1 less is *Within Budget*.

### Worked examples

Hunza sample rates, standard tier, bus, standard hotel:

| Scenario | Inputs | Expected result |
|---|---|---|
| Baseline cost | 4 travellers, 5 days, 4 nights | Transport `58,000`, accommodation `100,000` (2 rooms), food `56,000`, activities and misc `28,000`, subtotal `242,000`, emergency `24,200`, **total `266,200`**, per person `66,550` |
| Exact budget | Budget `266,200` | *Exactly Within Budget*, remaining `0` |
| PKR 1 below | Budget `266,199` | *Over Budget*, shortage `PKR 1.00` |
| PKR 1 above | Budget `266,201` | *Within Budget*, remaining `PKR 1.00` |
| Allowance tips it over | Budget `250,000` | Subtotal `242,000` fits but total `266,200` does not: shortage `16,200` |
| Zero-night trip | 4 travellers, 5 days, 0 nights | Accommodation `PKR 0.00`, subtotal `142,000`, total `156,200` |

Budget Manager (Home & Kitchen, same data as the live preview):

| Measure | Value |
|---|---|
| Available amount | `120,000` |
| Planned total | `115,500` (unallocated `4,500`) |
| Expenses | Grocery `18,500` and `14,200`, Electricity `13,400`, Rent `35,000`, Internet `3,500` |
| Actual total | `84,600` |
| Remaining balance | `35,400` |
| Net savings | `29.5%` |
| Overspending | Grocery over by `2,700`, Electricity over by `1,400` |

---

## 🧩 Project structure

```text
python-smart-life-planner/
├── main.py                  # menus, prompts and routing (the only place that prints or reads input)
├── requirements.txt
├── config/
│   └── developer.json       # name, GitHub, email for PDF footers
├── models/                  # BaseRecord, Destination, TripPlan, Budget, Expense
├── services/                # calculator, feasibility, optimizer, planner, budget manager, reports
├── utils/                   # validators, calculations, DataManager (JSON)
├── pdf/                     # ReportLab PDF generator
├── data/                    # destinations.json, trips.json, budgets.json, reports.json
├── reports/                 # generated PDFs (git-ignored)
├── tests/                   # pytest suite
├── docs/
│   └── index.html           # live preview, served by GitHub Pages
├── assets/                  # banner, animated banner, flow and architecture SVGs
└── .github/workflows/
    └── tests.yml            # CI on Python 3.10 to 3.13
```

| Package | Responsibility |
|---|---|
| `models/` | Data classes. `BaseRecord` gives shared `record_id`, `created_at`, `to_dict` / `from_dict` |
| `services/` | Business rules: `TripCostCalculator`, `TripFeasibilityChecker`, `TripOptimizer`, `TripPlanner`, `MonthlyBudgetManager`, `ReportGenerator` |
| `utils/` | `validators.py`, `calculations.py` (pure helpers), `data_manager.py` (only module that touches JSON) |
| `pdf/` | `PDFReportGenerator`: multi-page PDFs with numbered footers |

| Concern | Owner | Never done by |
|---|---|---|
| Reading input and printing | `main.py` | Services, models |
| Money math | `trip_calculator.py`, `calculations.py` | The CLI |
| Judging affordability | `feasibility_checker.py` | The optimizer (it asks the checker) |
| Saving and loading JSON | `data_manager.py` | Planner, budget manager |
| Rendering PDFs | `pdf_generator.py` | Services |

**Python concepts used:** OOP with a shared base class, `collections` (`Counter` for category totals, `defaultdict` for grouping expenses, `deque` for bounded history, `namedtuple` for immutable result records), comprehensions, UTF-8 JSON handling, custom exceptions (`ValidationError`, `DataPersistenceError`, `PDFGenerationError`), and pytest fixtures with `tmp_path`.

---

## 🧱 Edge cases and validation

| Area | Scenario | Behaviour |
|---|---|---|
| Input | Empty, alphabetic, zero or negative budget | Rejected with `[Input Error]`, then re-prompt |
| Input | Travellers outside `1-50`, days outside `1-30`, nights negative or above days | Rejected with the allowed range |
| Trip money | Budget exactly equal to cost, PKR 1 below, PKR 1 above | Classified exactly |
| Trip money | Emergency allowance tips an affordable subtotal over budget | Message says the allowance caused it |
| Trip money | Even one traveller or any destination is unaffordable | Reports no feasible option |
| Adjustments | Cancel, confirm or leave with an unconfirmed draft | Cancel keeps the previous plan |
| Budget | Planned total above available amount | Warning shown, unallocated amount reported |
| Budget | Spending above a category or the total | Category-wise and overall overspending flagged |
| Budget | Duplicate categories, update or delete a nonexistent expense | Clear error, nothing changes |
| Files | Missing, empty or corrupted JSON | Safe recovery with a startup notice |
| PDF | Requested before confirmation | Blocked, no file created |
| PDF | Invalid developer config or email | Blocked with a fix hint |
| PDF | Existing file with the same name | A unique name is used, nothing is overwritten |
| Session | Ctrl+C or closed input | `Session terminated safely.` |

---

## 📄 PDF reports

PDFs are built with **ReportLab** and exist only for *confirmed* plans and budgets. Generating one never changes your data.

1. Fill in `config/developer.json`.
2. Trip: create a plan, review it, confirm it, then generate the trip PDF.
3. Budget: record expenses, then confirm the budget and generate the monthly PDF.
4. The file appears in `reports/`, and its ID, date and path are saved to `data/reports.json` so **View Previous Reports** can list it.

Every PDF has section headings, PKR-formatted tables, a unique report ID and date, a unique non-overwriting filename, and a footer on **every page** with developer name, GitHub username, email and the page number.

| Trip PDF | Monthly budget PDF |
|---|---|
| Report ID and date | Budget month, report date and report ID |
| Destination, departure city, travellers, days, nights | Budget type and total available amount |
| Transport, accommodation, food, activities, misc, emergency allowance | Category-wise planned, actual and difference |
| Total cost and cost per person | Total planned and total actual |
| Budget and remaining balance or shortage | Remaining balance, savings and savings percentage |
| Final feasibility status | Overspending categories and unallocated amount |
| Day-wise itinerary | Recorded expenses ledger |

---

## 🖥️ Sample output

```text
--- Trip Cost Summary ---
Destination     : Hunza (from Islamabad)
Travellers      : 4 | Duration: 5D / 4N
Preferences     : Standard | Bus | Standard Hotel
Transportation  : PKR 58,000.00
Accommodation   : PKR 100,000.00 (2 room(s))
Food            : PKR 56,000.00
Activities/Misc : PKR 28,000.00
Subtotal        : PKR 242,000.00
Emergency (10%) : PKR 24,200.00
TOTAL EST. COST : PKR 266,200.00 (PKR 66,550.00/person)
Available Budget: PKR 150,000.00
Shortage        : PKR 116,200.00
Feasibility     : Over Budget

Top Ranked Feasible Alternatives (All Verified Within Budget):
  1. Switch destination to Murree with Bus & Standard Hotel | PKR 138,820.00 | Score 80.98
  2. Reduce group size to 2 traveller(s) for Hunza          | PKR 138,600.00 | Score 73.04
  3. Shorten trip to 2 day(s), 1 night(s) in Hunza          | PKR 140,140.00 | Score 72.63
```

Prefer clicking to typing? The [live preview](https://maidaasif.github.io/python-smart-life-planner/) runs the same cost and budget logic in your browser.

---

## 🧪 Testing

```bash
python -m pytest -v
```

Run it from the repository root so the package imports resolve. Tests use temporary folders, so they never modify `data/` or `reports/`.

```mermaid
flowchart LR
    A["Pure logic<br/>validators, calculator,<br/>feasibility, optimizer"] --> B["Services + storage<br/>planner, budget manager,<br/>DataManager (tmp_path)"]
    B --> C["Output<br/>PDF generator"]
    C --> D["CLI controller<br/>menus, routing, safety prompts"]
```

| Test file | Covers |
|---|---|
| `test_validators.py` | Budgets, travellers, days and nights, expenses, categories, emails, dates, menus |
| `test_trip_calculator.py` | Exact PKR formulas, room ceiling, zero-night trips, multipliers |
| `test_feasibility_checker.py` | Exact-budget and PKR 1 boundaries, emergency allowance tipping point |
| `test_trip_optimizer.py` | Dynamic alternatives, strict affordability checks, ranking order |
| `test_trip_planner.py` | Destinations, multi-parameter edits, cancel preserves plan, itineraries |
| `test_budget_manager.py` | Categories, expense CRUD, `Counter` / `defaultdict`, savings, overspending |
| `test_data_manager.py` | Save and load, missing/empty/corrupt JSON recovery, developer config checks |
| `test_pdf_generator.py` | Confirmation gate, unique filenames, multi-page footers |
| `test_main_cli.py` | Menu routing, invalid options, confirmation prompts, Ctrl+C handling |

Useful commands:

```bash
python -m pytest tests/test_main_cli.py -v     # one file
python -m pytest -k "pdf" -v                   # tests whose name contains "pdf"
python -m pytest -x                            # stop at the first failure
python -m pytest --lf                          # re-run only last failures
```

**Continuous integration.** [`.github/workflows/tests.yml`](.github/workflows/tests.yml) runs the suite on every push to `main` and every pull request, on Python 3.10, 3.11, 3.12 and 3.13. The **Tests** badge at the top shows the latest result.

---

## ❓ FAQ and troubleshooting

<details>
<summary><b>PDF generation says the developer config is invalid</b></summary>

Open `config/developer.json` and set a real `developer_name`, `github_username` and a valid `email`. PDFs are blocked until all three are valid.
</details>

<details>
<summary><b><code>ModuleNotFoundError: No module named 'reportlab'</code></b></summary>

Install dependencies in the same Python you run the app with: `pip install -r requirements.txt`. If you use a virtual environment, activate it first.
</details>

<details>
<summary><b><code>ModuleNotFoundError: No module named 'models'</code> or <code>'services'</code></b></summary>

Run the app and the tests from the repository root: `python main.py` and `python -m pytest`.
</details>

<details>
<summary><b>My trip is "Over Budget" but the subtotal looks affordable</b></summary>

The 10% emergency allowance is part of the total. The feasibility message tells you when that allowance alone pushed the plan over budget.
</details>

<details>
<summary><b>Are the prices real?</b></summary>

No. They are planning estimates in PKR from `data/destinations.json`. Edit that file to match current prices.
</details>

<details>
<summary><b>Can I add my own destination?</b></summary>

Add an entry to `data/destinations.json` using the same fields as the existing nine, then restart the app.
</details>

---

## 👤 Author

<table>
  <tr>
    <td width="110" align="center">
      <img src="https://github.com/MaidaAsif.png" width="96" alt="Author avatar">
    </td>
    <td>
      <b>Maida Asif</b><br>
      GitHub: <a href="https://github.com/MaidaAsif">@MaidaAsif</a><br>
      Individual project · Python 3.10+ · pytest
    </td>
  </tr>
</table>

These details should match `config/developer.json`, which is what appears in every PDF footer.

---

<p align="center">
  Built with Python and ReportLab · Estimates are for planning only, not guaranteed prices.
</p>
