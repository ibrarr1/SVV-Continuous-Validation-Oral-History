# Continuous Validation Evidence in CI Pipelines
## Digital Oral History Archive

**Subject:** Software Verification and Validation (SVV)  
**Project:** Continuous Validation Evidence in CI Pipelines

## Scenario

The Digital Oral History Archive stores recorded interviews, manages publication permissions, and makes approved interviews available to the public. The validation plan addresses the problems described in the lab task:

- Interviews may be published without interviewee permission.
- Private interviews may appear in public search results.
- Incomplete interview information may be accepted.
- Searching a large interview collection may be slow.
- Code changes may introduce unexpected failures.

## Objectives

Define measurable software quality criteria, design automated checks for those criteria, and specify the evidence that must be retained for every CI pipeline execution.

## Repository contents

| File | Description |
|---|---|
| `Task1_Validation_Criteria.md` | Measurable quality attributes, validation criteria, and expected results |
| `Task2_Automated_Validation_Checks.md` | Proposed automated checks, expected outcomes, actual-result recording, and status |
| `Task3_Continuous_Validation_Evidence.md` | Evidence and metadata to preserve for each pipeline run |

## Proposed CI validation sequence

1. Check out the source code for the submitted commit.
2. Install the project's declared dependencies.
3. Run automated functional and security tests.
4. Run reliability/regression tests.
5. Run the interview-search performance test against a defined test dataset.
6. Run static analysis and code-quality checks.
7. Publish a validation summary and retain test reports, logs, and commit/pipeline metadata.

The exact commands and thresholds must be aligned with the eventual application framework and its test environment. The lab task does not provide application source code or an existing test suite.

## Important note about results

This repository contains the validation plan and test designs. No application implementation or executable test suite was supplied with the lab task, so actual execution results cannot honestly be reported yet. In Task 2, checks are marked **Not Run** until they are executed against the application in CI. The CI pipeline should replace these placeholders with real measured results on every run.

## Submission checklist

- [x] Task 1: Validation criteria documented
- [x] Task 2: Automated validation checks designed
- [x] Task 3: Continuous validation evidence defined
- [ ] Execute checks against the application and attach real CI evidence

