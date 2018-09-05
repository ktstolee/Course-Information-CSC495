# Research Questions

## Topic 1: How can we improve the reliability of front-end testing and continuous integration?
   * What impact does WebDriver choice have on Selenium tests?  Chrome vs PhantomJS vs HTMLUnit vs Firefox.  Do some give more reliable tests?  Does this happen at the cost of worse performance?
   * How do we wait for elements to appear? Thread.sleep vs wait.until vs waitForAngularRequests.  Do the more dynamic approaches give better performance and similar reliability?
   * Are headless browsers more prone to flakiness than regular browsers?
   * How do we detect tests that are flaky due to Selenium, and not some other reason? If possible,
     can we automatically repare flaky tests?
   * How much flakiness is caused by fragile locators, and can locators be automatically fixed?
   * Is it easier to wait until the old page is stale, rather than the new page to load?
   * Does test system performance inversely correlate to test flakiness? What about database performance?
   * Can coverage + unit test flakiness be used to detect when a Selenium test is not flaky due to the GUI?
   * Can data access or processing time be used to detect when a Selenium test is being flaky?
   * Does a front-end testing tool like Karma help?

## Topic 2: Can non-programmers write Cucumber tests?
   * Do non-programmers write thorough tests?  Do the tests that they write cover multiple equivalence classes, boundary values, diabolical inputs, etc?
   * Do non-programmers write redundant tests?  Do they create multiple tests that add little or nothing beyond redundancy?
   * Do non-programmers write consistent tests?  If the Cucumber feature files are used as a way to express requirements, are there contradictory requirements introduced?


# Chosen Topic: Front-end flaky tests

## Question 1: What impact does WebDriver choice have on Selenium tests?  Chrome vs PhantomJS vs HTMLUnit vs Firefox.  Do some give more reliable tests?  Does this happen at the cost of worse performance?

### Metrics
 * Test flakiness: How many of the tests _do_ fail when run repeatedly?  What tests are most flaky?  What are the characteristics of these.
 * Build flakiness: How many tests fail in a given build (as a percentage of the total number).  How many builds fail due to one or more failing tests?
 * Performance: How long does the build take to complete?  How much memory is consumed while doing so?

### Test Subjects
 * [iTrust2-v2](https://github.ncsu.edu/kpresle/iTrust2/)
 * [iTrust-v23](https://github.ncsu.edu/kpresle/iTrust-v23/)
 * TODO: Find More

### Related Papers
 * TODO

## New Knowledge
  * A survey of available WebDrivers for Selenium and Java and the characteristics and merits of each.
  * An thorough comparison of several headless Selenium WebDrivers for Java, focusing on their performance (as measured in execution time) and stability (as measured in the percentage of tests that consistently pass on a known-functional subject application)
  * An understanding of the "best" WebDriver for a scenario
  
## Question 2: How do we wait for elements to appear? Thread.sleep vs wait.until vs waitForAngularRequests vs purely implicit waits.  Do the more dynamic approaches give better performance and similar reliability?

### Metrics
 * Test flakiness: How many of the tests _do_ fail when run repeatedly?  What tests are most flaky?  What are the characteristics of these.
 * Build flakiness: How many tests fail in a given build (as a percentage of the total number).  How many builds fail due to one or more failing tests?
 * Performance: How long does the build take to complete?  How much memory is consumed while doing so?

### Test Subjects
 * [iTrust2-v2](https://github.ncsu.edu/kpresle/iTrust2/)
 * [iTrust-v23](https://github.ncsu.edu/kpresle/iTrust-v23/)
 * TODO: Find More

### Related Papers
 * TODO


### New Knowledge
 * Merits of different methods of waiting for elements in today's dynamic web applications
 * An understanding of the runtime tradeoffs from different methods of waiting for elements
 * An understanding of the reliability of different methods of waiting for elements.
