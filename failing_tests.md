# Failing Tests

## Prescriptions - Add New Drug

Scenario:
```
Scenario Outline: Add New Drug
	Given I have logged in with username: <user>
	When I choose to add a new drug
	And submit the values for NDC <ndc>, name <name>, and description <description>
	Then the drug <name> is successfully added to the system
```

Failure:
```
org.openqa.selenium.TimeoutException: Timed out after 5 seconds waiting for text ('Test Product') to be present in element found by By.tagName: body
```

PrescriptionsStepDefs, line 168.

## PasswordChange - Change password correctly

```
Scenario Outline: Change password correctly
    Given I can log in to iTrust as <username> with password <password>
    When I navigate to the change password page
    When I fill out the form with current password <password> and new password <newPassword>
    Then My password is updated sucessfully
Examples:
	|username   |password|newPassword|
	|pwtestuser1|123456  |654321     |
```

Failure:

```
java.lang.NullPointerException
```

PasswordChangeStepDefs, possibly line 110 because token is not initialized.

## Document Office Visit - Document an office visit

```
Scenario: Document an Office Visit
    Given The required facilities exist
    When I log in to iTrust2 as a HCP
    When I navigate to the Document Office Visit page
    When I fill in information on the office visit
    Then The office visit is documented successfully
```

Failure:
```
org.openqa.selenium.NoSuchElementException:
Unable to locate element with name: name
```

DocumentOfficeVisitStepDefs line 102

```
org.openqa.selenium.NoSuchElementException:
Unable to locate element with name: hospital
```

DocumentOfficeVisitStepDefs line 103.


## Prescriptions - Add prescription to an office visit

```
Scenario Outline: Add Prescription to an Office Visit
    Given I have logged in with username: <user>
    When I start documenting an office visit for the patient with name: <first> <last> and date of birth: <dob>
    And fill in the office visit with date: <date>, hospital: <hospital>, notes: <notes>, weight: <weight>, height: <height>, blood pressure: <pressure>, household smoking status: <hss>, patient smoking status: <pss>, hdl: <hdl>, ldl: <ldl>, and triglycerides: <triglycerides>
    And add a prescription for <prescription> with a dosage of <dosage> starting on <start> and ending on <end> with <renewals> renewals
    And submit the office visit
   	Then A message indicates the visit was submitted successfully
```

Failure:

```
Timed out after 10 seconds waiting for visibility of element located by By.cssSelector: [value='jbean']
```

PrescriptionsStepDefs line 80.

## Lockouts - User banned after 3 lockouts

```
Scenario Outline: User banned after 3 lockouts
Given The user <username> with password <correct> and the current machine have no failed login attempts
When I try to login <n> times as <username> with password <password>
Then My account is locked for one hour
When I wait one hour
And I try to login as <username2> with password <password2>
Then I login successfully
When I logout
And I try to login <n> times as <username> with password <password>
Then My account is locked for one hour
When I wait one hour
And I try to login as <username2> with password <password2>
Then I login successfully
When I logout
And I try to login <n> times as <username> with password <password>
Then My account is banned
	Examples:
	|username|password|correct|username2|password2|n|
	|lockoutUser|111111|123456|hcp|123456|3|
```

Failure:

```
Timed out after 2 seconds waiting for visibility of element located by By.className: alert-error
```

## Diagnoses - Document an Office Visit with a Diagnosis

```
Scenario Outline: Document an Office Visit with a Diagnosis
Given The required diagnosis facilities exist
And A patient exists with the name: <first> <last> and DOB: <dob>
When I log into iTrust2 as an HCP
When I navigate to the Document Offive Visit Page
When I fill in information on the office visit with date: <date>, weight: <weight>, height: <height>, systolic blood pressure: <sys>, diastolic blood pressure: <dia>, household smoking status: <houseSmoking>, patient smoking status: <patientSmoking>, HDL cholesterol: <HDL>, LDL cholesterol: <LDL>, triglycerides: <triglycerides>, diagnosis: <diagnosis>, diagnosis note: <diagnosisNote>, and visit note: <note>
Then The office visit is documented sucessfully

	Examples:
	| first    | last     | dob      | date     | weight  | height  | sys  | dia  | houseSmoking | patientSmoking | HDL | LDL | triglycerides | diagnosis |diagnosisNote     |note                |
	| Nellie   | Sanderson|04/24/1993|10/17/2017|125      |62.3     |110   |75    |1             |3               |65   |102  |147            |Pneumonia  |Patient should avoid contact with others for first 24 hours and take prescribed antibiotics| Nellie has been experiencing symptoms of a cold or flu|
```

Failure:

```
Unable to locate element with name: hospital
```

DiagnosesStepDefs line 133.

## Diagnoses - View current and previous diagnoses

```
Scenario Outline: View current and previous diagnoses
Given The required diagnosis facilities exist
And A patient exists with the name: <first> <last> and DOB: <dob>
When I log into iTrust2 as a patient
When I navigate to my past diagnoses
Then I see the list of my diagnoses
And The <date>, <hcp>, <description>, and <note> are correct

	Examples:
	| first    | last     | dob      | hcp | date     |description|note|
	| Nellie   | Sanderson|04/24/1993| hcp |10/17/2017|Pneumonia  |Patient should avoid contact with others for first 24 hours and take prescribed antibiotics|
```

Failure:

```
java.lang.AssertionError: failed to find specified diagnosis
```

DiagnosesStepDefs line 210.

## Add User - Add new user

```
Scenario: Add new user
Given The user does not already exist in the database
When I log in as admin
When I navigate to the Add User page
When I fill in the values in the Add User form
Then The user is created successfully
And The new user can login
```

Failure:

```
expected null, but was:<org.openqa.selenium.NoSuchElementException: No link found with text: iTrust2
```

AddUserStepDefs line 132.

## Appointment Request - Approve appointment request

```
Scenario: Approve appointment request
Given An appointment request exists
When I log in as hcp
And I navigate to the View Requests page
And I approve the Appointment Request
Then The request is successfully updated
And The appointment is in the list of upcoming events
```

Failure:

```
Returned node was not a DOM element
```

AppointmentRequestStepDefs line 136 or 137

## Appointment Request - Approve appointment request

```
Scenario: Approve appointment request
Given An appointment request exists
When I log in as hcp
And I navigate to the View Requests page
And I approve the Appointment Request
Then The request is successfully updated
And The appointment is in the list of upcoming events
```

Failure:

```
java.lang.AssertionError
```

AppointmentRequestStepDefs line 142, 157, or 157
