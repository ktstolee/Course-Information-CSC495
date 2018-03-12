# Project
In this project you are going to test open source software using the tools and techniques learned in the course. This project will run from March 12 - April 20 (approx. 6 weeks). 

## Group size
Groups are composed of 2 people. 

It is recommended that you self-organize yourself into a group. If you cannot find a group, contact your instructor _and_ TA via email. If there is an odd number of people in the class, there may be one group of 3. 

## Deliverables Schedule
Due Date | Deliverable  | Percent of project grade |  Submission Link
------------|-----------|----------|----------------
March 23 | [Subject Identification](README.md#subject-identification) | 5% | [Submission form](https://goo.gl/forms/Jekd8BGMvaZFTj7l1) (one per team)
April 6 | [Test Plans](README.md#test-requirements) | 45% |
April 20 | [Final Report](README.md#code-and-final-report)  | 10\% | [Submission form TBD]() (one per team)
April 20 | [Demo to Teaching Staff](#demo) |  15\% | Scheduling information TBD.
April 23/25 | [Presentation](#presentation) |  15\% | [Submission form TBD]() (one per team)
April 27 | Peer Evaluation |  10\% | [Submission form TBD]() (one per person)


## Recommended Progress Schedule
Due Date |  Activity
-----|-----
March 23 | Identify subject for evaluation
March 30 |  Generate graphs and test requirements; write graph tests
April 6 |  Define input space partitions and test requirements; write ISP tests
April 13 | Define logic coverage and test requirements; write logic tests
April 20 | Code and report due
April 20 | Demo to TA
April 23/25 | Presentation


# Requirements
At a high level, you will be applying three types of coverage to an open source project, one black box (ISP) and two white box (graph coverage, logic coverage). 

## Subject identification

"Subject" refers to your test subject, also known as the system under test (SUT). You are to select a test subject that is open source. One possible place to look is HFOSS, which keeps a list of humanitarian open source projects. 

- [Humanitarian Free Open Source Software (HFOSS)](http://foss2serve.org/index.php/HFOSS_Projects)

Other projects I found that look interesting:

- [Elasticsearch](https://github.com/elastic/elasticsearch)
- [Teammates](https://github.com/TEAMMATES/teammates)
- [Strman](https://github.com/shekhargulati/strman-java)

Things to keep in mind:

- To encourage diversity, no more than three teams can choose the same project. Projects are declared on a first-come-first-serve basis. 
- Not all projects are hosted on GitHub. This may make setup more difficult since you'll need to put it on your NCSU GitHub for final submission. 
- Building/running a project takes a really long time. Start with languages with which you are familiar and projects that have fewer dependencies and/or clear instructions for setup.

Things to do:
- [ ] Find a teammate
- [ ] Find a test subject
- [ ] Create a **private** repo on your NCSU GitHub account. Add your instructor and TA as collaborators so we have access to it. This is where you'll set up the wiki for the project. 

Things to do:
- [ ] Use [this spreadsheet](https://docs.google.com/spreadsheets/d/1cmOT5odIIB_8oHxvg_6YY0-a70m-CAw4cgROsu9KPV8/edit?usp=sharing) to declare which test subject your team will use. If three or more teams above you have already claimed it, you must choose another one. If you have not put an entry in this spreadsheet, then you have no claimed the test subject for your team. 
- [ ] Use the [submission form](https://goo.gl/forms/Jekd8BGMvaZFTj7l1) to submit the above information

## Test Requirements

There are three sections to this. For each type of test requirements, you are to create separate test classes. Each test case should be commented, identifying the test requirements being satisfied. 

### 1. Input Space Partitioning
Select at least 5 characteristics for which you will partition the input space. These 5 characteristics are subject to the following constraints:

  - The characteristics are applied at no fewer than two and no more than three program points. That is, for some part of the program, there must be at least two defined characteristics. There must be at least two points in the program covered by your partitioning. 
  - At least two characteristics must have three or more blocks. 

Design a test suite that achieves pairwise coverage (PWC). If there is a program part that has just one characteristic, PWC is equivalent to every choice coverage (ECC). 

### 2. Graph Coverage
Use prime-path coverage to derive the test requirements and cover graphs derived from your subject program.
You are going to perform two analyses **over the same source code**. You are to find two methods, one a caller and one a callee.: 

  - _Graph 1_: The caller graph is a CFG from the source code of the caller
  - _Graph 2_: The callee graph is a CFG from the source code of the callee
  - _Graph 3_: This is an interprocedural data-flow graph between the caller and the callee. 

To ensure the graphs are suitably complex, these graphs have the following constraints:

  - Either _Graph 1_ or _Graph 2_ must contain a loop
  - There must be at least one call site from _Graph 1_ to _Graph 2_
  - When deriving the CFGs, you must use basic blocks
  - Each CFG must have at least 5 nodes
  - In sum among the CFGs, there must be at least three predicate nodes

You are to create test requirements as follows:

  - _Graph 1_: Prime path coverage (PPC)
  - _Graph 2_: Prime path coverage (PPC)
  - _Graph 3_: All-uses Coverage (AUC)


### 3. Logic Coverage
Use restricted active clause coverage (RACC) to cover a complex predicate in the source code. If, given an active clause, it is infeasible to achieve RACC, then resort to GACC. If it's still infeasible, be sure to state that in the wiki. 

You must use a predicate with at least 5 clauses. If none exist, you may choose two predicates with four clauses each. If those do not exist, then you may choose three predicates with three clauses each. If those do not exist, then you may choose four predicates with two clauses each. The point is to derive sufficiently challenging combinations of clauses. 

## Code-and-final-report 

Your final report is in the form of your project wiki. 

You will have five pages (at minimum):

- **Summary**: This page contains:
    - Summary paragraph of your findings
    - Description (in your own words) of the system under test
    - Description of the tools you used
    - Descriptions of where your found the oracles for the code behavior, as well as any unexpected behavior you encountered
    - Links to bug reports you filed, if any
    - Links to the rest of the pages below
    - Link to your presentation
- **Graph Coverage**: This page contains:
    - Description of the part of the system being tested using graphs
    - Links to the part of the system under test and to your test class(es)
    - High-resolution images of the graphs
    - Test requirements for the stated levels of coverage
    - Test inputs to achieve test coverage for the requirements
    - Clear mapping between test inputs and requirements
    - Identification of any infeasibility in the test requirements, and explanations why
- **Input Space Partitioning**: This page contains:
    - Description of the part of the system being tested using ISP
    - Links to the part of the system under test and to your test class(es)    
    - Characteristics and blocks descriptions
    - Test requirements for the stated levels of coverage
    - Test inputs to achieve test coverage for the requirements
    - Clear mapping between test inputs and requirements
    - Identification of any infeasibility in the test requirements, and explanations why
- **Logic Coverage**: This page contains:
    - Description of the part of the system being tested using logic
    - Links to the part of the system under test and to your test class(es)    
    - Link to the specific line(s) in the code being tested
    - Test requirements for the stated levels of coverage
    - Test inputs to achieve test coverage for the requirements
    - Clear mapping between test inputs and requirements
    - Identification of any infeasibility in the test requirements, and explanations why
- **Lessons Learned**: This page contains:
    - Lessons learned throughout the project. This about what you learned about setting up a project, identifying test subjects, defining test requirement for real code, and identifying inputs to satisfy the test requirements. 
    - If you originally designed test requirements but had to change them, describe what happened. 

## Demo

You will sign up for a 5-minute time slot to demonstrate your project to a member of the teaching staff. 

- All team members must be present for the demonstration
- The demonstration must be live, not a screen cast
- The project must be ready to go at the start of the demonstration time slot (e.g., we will not wait for you to load Eclipse)
- You are to show your test classes, explain the behavior being tested, and demonstrate that tests fail when the code is broken. The teaching staff will insert a fault into the system under test and explore whether your test suite catches it. If it does not, you should be prepared to explain why not. As an aside, faults will be single-line and inserted in the methods being tested by the suites for graph, logic, or ISP coverage. 

## Presentation

Presentation length: 8-10 minutes

Required components:
- [ ] Description of the project being tested. What languages and tools are being used? Were there requirements you could reference? Describe any existing tests. 
- [ ] Demonstration of the functionality in the test subject being tested. This could be live or a screencast. 
- [ ]  ISP: Explain the feature under test, characteristics, and partitions. Identify any sources of infeasibility. If your initial design didn't work, explain why and the changes you made. 
- [ ]  Graphs: Explain the feature under test, show the graph, and identify any sources of infeasibility
- [ ]  Results: Did you uncover any unexpected behavior? Did you file any bug reports?
- [ ]  Lessons learned
- [ ] A copy of your presentation must be in your repo. If you use Google slides, just add a link. 
