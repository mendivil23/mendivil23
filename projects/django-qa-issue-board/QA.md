# QA test plan: Django QA Issue Board

## Coverage

| ID | Scenario | Expected |
| --- | --- | --- |
| QA-01 | Open the board with no filter | Four sample issues are displayed |
| QA-02 | Select In review | Selection stays visible and resolved issues are excluded |
| QA-03 | Request Open and High via the JSON API | Exactly one issue, ID 1 |
| QA-04 | Filter by Resolved and Low | Empty-state message; API returns a count of zero and an empty list |
| QA-05 | Pass an unsupported status | HTTP 400 with a short JSON error |
| QA-06 | Pass an unsupported severity on the board | HTTP 400 with a visible error message |
| QA-07 | Pass conflicting values for the same filter | HTTP 400 rather than silently choosing one |
| QA-08 | Pass an empty severity filter | All four records returned in a stable order |
| QA-09 | POST to the read-only endpoint | HTTP 405; no records are changed |

## Example defect report

**Title:** Combined filters may include issues that match only one value.  
**Status:** Illustrative regression case, not an observed bug in this demo.  
**Reproduce:** Load the sample data. Request `/api/issues/?status=open&severity=high`.  
**Expected:** Only issue ID 1 appears. ID 3 is high but resolved, and ID 4 is open but low.  
**Potential impact:** A reviewer could count resolved issues as outstanding.  
**Regression check:** `test_api_combines_status_and_severity` asserts both the count and exact ID.
