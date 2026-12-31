# Assignment 7 – Goal Question Metric (GQM)

**Student:** Sivan Jainakumar  
**Student ID:** ST91843  
**Project:** BookFinder – Book Search and Reading Helper

## 1. Project Context

BookFinder is a web application developed using Python and Flask. It allows users to search for books, view book information and manage a personal reading list.

The project uses automated tests and software quality tools to support software quality and maintainability.

## 2. GQM Goal

**Goal:** Improve the quality of the BookFinder software by reducing defects and improving reliability and maintainability.

- **Object:** BookFinder software.
- **Purpose:** Improve and evaluate software quality.
- **Quality focus:** Reliability, maintainability and security.
- **Viewpoint:** Developer and software maintenance team.
- **Context:** Python Flask application developed and maintained using Git.

## 3. Questions and Metrics

### Question 1: How often do tests detect regressions?

**Metrics:**
- Number of failed tests per test run.
- Number of regression defects identified.

**Measurement:** Execute the automated test suite and record the number of passed and failed tests.

### Question 2: How much of the application is covered by automated tests?

**Metrics:**
- Line coverage percentage.
- Branch coverage percentage.

**Measurement:** Run a code coverage tool and record the percentage of executed lines and branches.

### Question 3: How many maintainability issues exist in the source code?

**Metrics:**
- Number of Ruff findings.
- Number of findings by rule or category.

**Measurement:** Run Ruff against the project and save the scan output.

### Question 4: How many potential security issues exist?

**Metrics:**
- Total Semgrep findings.
- Findings grouped by severity.

**Measurement:** Run Semgrep security analysis and record the reported findings and their severity.

### Question 5: How stable is the software during integration and release?

**Metrics:**
- Number of failed CI/CD pipelines.
- Number of rollbacks.

**Measurement:** Review pipeline history and deployment records. Record the results for each release.

## 4. Step-by-Step GQM Measurement Procedure

1. **Define the goal:** Establish the objective of improving BookFinder's quality, reliability and maintainability.
2. **Identify questions:** Formulate questions that help evaluate the selected quality characteristics.
3. **Define metrics:** Select measurable indicators for each question.
4. **Select measurement tools:** Use automated tests, code coverage tools, Ruff and Semgrep.
5. **Collect data:** Execute the tools and record their outputs, dates and Git commit identifiers.
6. **Analyse results:** Review the collected measurements to identify defects and possible improvements.
7. **Improve and repeat:** Fix confirmed issues, execute the measurements again and compare the results.

## 5. Initial Static Analysis Evidence

**Static Code Analysis (SCA):**
- Tool: Ruff 0.17.8
- Recorded result: All checks passed.
- Report: `SCA/Sivan_Jainakumar_SCA_Report.txt`

**Static Application Security Testing (SAST):**
- Tool: Semgrep 1.190.0
- Rules executed: 340
- Files scanned: 31
- Findings: 0
- Report: `SAST/Sivan_Jainakumar_SAST_Report.txt`

These are the recorded results of the initial scans. Zero findings means no findings were reported by the rules executed; it does not guarantee that the application is free of vulnerabilities.

## 6. Conclusion

The GQM approach provides a structured method for evaluating the quality of the BookFinder application. The goal was translated into measurable questions and metrics covering testing, code maintainability, security and release stability.

Ruff and Semgrep were used for initial static analysis. Their results were recorded in separate SCA and SAST report files. Future measurements can be compared to evaluate improvements in the quality of the software.
