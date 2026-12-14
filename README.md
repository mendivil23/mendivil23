![Alejandro Mendivil — Python automation and backend engineering](assets/profile-banner.svg)

# Alejandro Mendivil

**Python automation, backend development, and software QA**

I build internal tools that turn manual operations into repeatable workflows: ingest records, validate and transform them, and deliver results through APIs, spreadsheets, or reports. These public samples use mock or synthetic data, not employer systems or records.

**Start here:** [Backend API](#1-automation-control-center) · [Data validation and QA](#2-portal-sync-bot) · [Reporting output](#3-ops-reporting-pipeline)

## 1. Automation Control Center

**Python · FastAPI · REST API · unit tests**

A backend demo that runs a CRM summary job, groups records by stage and owner, and writes dashboard rows through a spreadsheet interface. The included tests use an in-memory gateway; no live CRM or Google account is needed to inspect them.

[Repository](https://github.com/mendivil23/automation-control-center) · [Example API response](https://github.com/mendivil23/automation-control-center#example-api-response) · [Job tests](https://github.com/mendivil23/automation-control-center/blob/main/tests/test_jobs.py)

## 2. Portal Sync Bot

**Python · Selenium scaffold · data validation · unit tests**

A scaffold for portal-to-spreadsheet automation. The runnable transformation tests show how status values are normalized and how duplicate records are removed while entries for different locations are kept. The public sample does not connect to a real portal.

[Repository](https://github.com/mendivil23/portal-sync-bot) · [Sync example](https://github.com/mendivil23/portal-sync-bot#example-sync-result) · [Normalization and deduplication tests](https://github.com/mendivil23/portal-sync-bot/blob/main/tests/test_transformers.py)

## 3. Ops Reporting Pipeline

**Python · CLI · JSON · CSV · Markdown**

A reporting demo that turns sample work items into a weekly summary by owner and status, along with CSV rows. The sample input is public, so reviewers can compare the records with the example report before running anything.

[Repository](https://github.com/mendivil23/ops-reporting-pipeline) · [Sample input](https://github.com/mendivil23/ops-reporting-pipeline/blob/main/sample_data/report_payload.json) · [Example report](https://github.com/mendivil23/ops-reporting-pipeline#example-report-snippet)

## Technical focus

- **Backend:** Python, REST APIs, FastAPI, Flask, SQL and MySQL. Django fundamentals; the projects above use the stacks listed for each.
- **QA:** functional testing, bug reproduction, documenting expected vs. actual behavior, data validation, and Python unit tests.
- **Automation:** Selenium, Google Sheets integrations, CSV/Excel workflows, Linux and Git.

## Contact

- GitHub: [mendivil23](https://github.com/mendivil23)
- Email: alejandromendivil01@gmail.com
- Availability: open to freelance and contract work
