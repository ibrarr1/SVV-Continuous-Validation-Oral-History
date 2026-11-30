# Task 2: Develop Automated Validation Checks

## Digital Oral History Archive

The checks below are designed to run automatically in the CI pipeline after a developer submits a change. They map directly to the quality criteria in Task 1.

**Result-status note:** The lab task provides a scenario and requirements, but no application source code, test environment, or executable test suite. Therefore, the actual-result and Pass/Fail columns are honestly marked **Not Run**. They must be populated with measured output when the checks are executed against the implemented application; they must not be treated as successful test results.

| Quality attribute | Automated validation check | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|
| Functional correctness – publication permission | Automated integration test creates an interview with permission status set to `missing` or `denied`, then calls the publish operation. Assert that the operation is rejected and the interview is not publicly accessible. | Publication is blocked; no public listing or link is generated. | Not Run – application/test environment not supplied. | Not Run |
| Functional correctness – required information | Parameterized API or form tests submit an interview record with each required field omitted, one field per test case. Assert a validation error for every case. | Every incomplete record is rejected and the missing field is identified. | Not Run – application/test environment not supplied. | Not Run |
| Security – private search | Seed a private interview with a unique keyword. Send public search requests for that keyword and assert that the response contains no private title, metadata, or recording URL. | Private interview data is not disclosed in public search results. | Not Run – application/test environment not supplied. | Not Run |
| Security – role authorization | Call publish and permission-management endpoints as an unauthenticated user and as a non-admin user. Assert an authorization-denied response and verify that no data changes occur. | Unauthorized requests are rejected and protected data remains unchanged. | Not Run – application/test environment not supplied. | Not Run |
| Performance – search response time | Load at least 10,000 synthetic interview records. Run 30 representative search requests and calculate the 95th-percentile response time using the test runner or benchmark tool. | 95th-percentile search response time is at most 2 seconds in the agreed CI test environment. | Not Run – application/test environment not supplied. | Not Run |
| Reliability – repeated operations | Run the core create, permission-check, publish, and search regression sequence 100 times with isolated test data. Assert no unhandled exceptions and consistent permission state. | All 100 iterations complete with the expected outcomes and no unexpected failures. | Not Run – application/test environment not supplied. | Not Run |
| Maintainability – static analysis | Execute the repository's configured linter and static-analysis scanner; compare findings with the accepted baseline. | No lint errors and no new critical/high-severity findings. | Not Run – application/test environment not supplied. | Not Run |
| Usability – form feedback | Automated UI test submits the interview form with a required field missing and checks that a visible, field-specific validation message appears. | A clear message identifies the missing field and valid entered values remain available for correction. | Not Run – application/test environment not supplied. | Not Run |

## Suggested CI execution stages

The exact commands depend on the programming language and framework used by the application. A typical pipeline can use these stages:

1. **Checkout:** retrieve the commit under test.
2. **Setup:** install locked dependencies and prepare a test database.
3. **Functional tests:** run publication-permission and required-field tests.
4. **Security tests:** run public-search privacy and role-authorization tests.
5. **Performance tests:** load the synthetic dataset and measure search response times.
6. **Reliability tests:** execute the repeated regression sequence.
7. **Maintainability tests:** run linting and static analysis.
8. **Report:** collect test output, performance measurements, logs, commit SHA, and pipeline status.

## Pass/Fail decision rules

- **Pass:** the measured result satisfies the expected result and the defined threshold.
- **Fail:** the check executes and its measured result violates the expected result.
- **Not Run:** the check has not executed, or the application/test environment is unavailable. Not Run is not a Pass.

A CI run should be marked successful only when all required checks have executed and passed. Any failed required check should make the validation job fail and preserve its diagnostic output.

