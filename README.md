# Wait Wait. No, Tell Me.

This is the source code for Wait Wait, an investigation into the effect of Selenium configuration
options on web UI test flakiness. We investigate the effect of hardware, driver, and wait strategy.

Test artifacts are kept as git submodules under the `artifacts/` directory. To properly initialize
after cloning, run

```
git submodule init
git submodule update
```

## Environment Configuration

Wait Wait needs a few basic things to run.

* Python 3.6 + Pip
* Java SE Development Kit (JDK) 1.8
* Maven 3.3.3
* MySQL 5.7 or MariaDB 10.2+

Refer to instructions for individual artifacts for any additional setup needed.

Python dependencies can be installed with `pip3 install -r requirements.txt`. We recommend running
in a virtual environment.

Please note that for Jetty to run properly you must setup MySQL/MariaDB with a blank root password.

### iTrust2 Setup
iTrust2 requires a few minor setup steps as well, as detailed [here](https://github.ncsu.edu/engr-csc326-staff/iTrust2-v2/wiki/developers-guide#itrust2-properties).  In short, you need to copy the `db.properties.template` to `db.properties` and `hibernate.properties.template` to `hibernate.properties` (no changes are required within them) and the `email.properties.template` to `email.properties` and then add credentials for a Gmail account.  The rest of the instructions from the link can be safely ignored.

Maven will handle downloading all of the dependencies required for the build, and the Python script (detailed below) will build the database required with test data.

## Replicating Experiments

To replicate an experiment, check out the desired artifact configuration using `git checkout <branch>`.
Then, run experiments with `python scripts/run_flakiness_tests.py`. Results of a single execution will
be output to a `log/` directory. We recommend saving the following files.

| File | Description |
| ---- | ----------- |
| flakiness_tests.log | Human readable log format containing execution results. |
| build_stats.csv | CSV file containing times for each test run. |
| failing_tests.csv | CSV file containing all test failures from all executions. |
| flaky_tests.csv | CSV file containing all tests which had at least one failure and at least one success. |

## Generating Figures

Generate figures by running `python scripts/generate_figures`. Figure generation parses results from
the data directory, and expects to find results in the following directory structure:
`<driver>/<wait>/<csv-file>`.

## Reports

`project-ideas/`, `project-proposal/`, and `report/` contain latex files documenting our initial idea
for the project, the formal proposal, and our final report, respectively. The Makefile within each
directory can be used to compile each document with `pdflatex`.

We make use of the latex `minted` package, which in turn requires the Python `Pygments` package
to be installed. This should work so long as you have completed the Python setup steps under
environment configuration.
