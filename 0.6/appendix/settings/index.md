# Available settings

This appendix lists all settings that can be used in different sections.

> **Note**
>
> Settings can be [localized](https://pekkaklarck.github.io/manual/0.6/syntax/data/index.md#localized). See the [Translations](https://pekkaklarck.github.io/manual/0.6/appendix/translations/index.md#translations) appendix for supported translations.

## Setting section

The Setting section is used to import libraries, resource files and variable files and to define metadata for test suites and test cases. It can be included in test case files and resource files. Note that in a resource file, a Setting section can only include settings for importing libraries, resources, and variables.

| Name                                                   | Description                                                                                                                                                                                                                                              |
| ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Library                                                | Used for [importing libraries](https://pekkaklarck.github.io/manual/0.6/syntax/libraries/index.md#importing-libraries).                                                                                                                                  |
| Resource                                               | Used for [taking resource files into use](https://pekkaklarck.github.io/manual/0.6/syntax/resource_files/index.md#taking-resource-files-into-use).                                                                                                       |
| Variables                                              | Used for [taking variable files into use](https://pekkaklarck.github.io/manual/0.6/syntax/variable_files/index.md#taking-variable-files-into-use).                                                                                                       |
| Name                                                   | Used for setting a custom [suite name](https://pekkaklarck.github.io/manual/0.6/syntax/suites/index.md#suite-name).                                                                                                                                      |
| Documentation                                          | Used for specifying a [suite](https://pekkaklarck.github.io/manual/0.6/syntax/suites/index.md#suite-documentation) or [resource file](https://pekkaklarck.github.io/manual/0.6/syntax/resource_files/index.md#documenting-resource-files) documentation. |
| Metadata                                               | Used for setting [free suite metadata](https://pekkaklarck.github.io/manual/0.6/syntax/suites/index.md#free-suite-metadata).                                                                                                                             |
| Suite Setup                                            | Used for specifying the [suite setup](https://pekkaklarck.github.io/manual/0.6/syntax/suites/index.md#suite-setup-and-teardown).                                                                                                                         |
| Suite Teardown                                         | Used for specifying the [suite teardown](https://pekkaklarck.github.io/manual/0.6/syntax/suites/index.md#suite-setup-and-teardown).                                                                                                                      |
| Test Tags                                              | Used for specifying [test case tags](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#test-case-tags) for all tests in a suite.                                                                                                            |
| Force Tags, Default Tags                               | [Deprecated settings](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#deprecation-of-force-tags-and-default-tags) for specifying test case tags.                                                                                          |
| Keyword Tags                                           | Used for specifying [user keyword tags](https://pekkaklarck.github.io/manual/0.6/syntax/user_keywords/index.md#user-keyword-tags) for all keywords in a certain file.                                                                                    |
| Test Setup                                             | Used for specifying a default [test setup](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#test-setup-and-teardown).                                                                                                                      |
| Test Teardown                                          | Used for specifying a default [test teardown](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#test-setup-and-teardown).                                                                                                                   |
| Test Template                                          | Used for specifying a default [template keyword](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#test-templates) for test cases.                                                                                                          |
| Test Timeout                                           | Used for specifying a default [test case timeout](https://pekkaklarck.github.io/manual/0.6/syntax/advanced/index.md#test-case-timeout).                                                                                                                  |
| Task Setup, Task Teardown, Task Template, Task Timeout | Aliases for Test Setup, Test Teardown, Test Template and Test Timeout, respectively, that can be used when [creating tasks](https://pekkaklarck.github.io/manual/0.6/syntax/tasks/index.md#creating-tasks).                                              |

## Test Case section

The settings in the Test Case section are always specific to the test case for which they are defined. Some of these settings override the default values defined in the Settings section.

Exactly same settings are available when [creating tasks](https://pekkaklarck.github.io/manual/0.6/syntax/tasks/index.md#creating-tasks) in the Task section.

| Name            | Description                                                                                                                                       |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Documentation] | Used for specifying a [test case documentation](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#test-case-name-and-documentation). |
| [Metadata]      | Used for setting [free test metadata](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#free-test-metadata).                         |
| [Tags]          | Used for [tagging test cases](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#tagging-test-cases).                                 |
| [Setup]         | Used for specifying a [test setup](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#test-setup-and-teardown).                       |
| [Teardown]      | Used for specifying a [test teardown](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#test-setup-and-teardown).                    |
| [Template]      | Used for specifying a [template keyword](https://pekkaklarck.github.io/manual/0.6/syntax/tests/index.md#test-templates).                          |
| [Timeout]       | Used for specifying a [test case timeout](https://pekkaklarck.github.io/manual/0.6/syntax/advanced/index.md#test-case-timeout).                   |

## Keyword section

Settings in the Keyword section are specific to the user keyword for which they are defined.

| Name            | Description                                                                                                                                                                                                                                                                                                |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Documentation] | Used for specifying a [user keyword documentation](https://pekkaklarck.github.io/manual/0.6/syntax/user_keywords/index.md#user-keyword-documentation).                                                                                                                                                     |
| [Tags]          | Used for specifying [user keyword tags](https://pekkaklarck.github.io/manual/0.6/syntax/user_keywords/index.md#user-keyword-tags).                                                                                                                                                                         |
| [Arguments]     | Used for specifying [user keyword arguments](https://pekkaklarck.github.io/manual/0.6/syntax/user_keywords/index.md#user-keyword-arguments).                                                                                                                                                               |
| [Setup]         | Used for specifying a [user keyword setup](https://pekkaklarck.github.io/manual/0.6/execution/tests/index.md#user-keyword-setup). New in Robot Framework 7.0.                                                                                                                                              |
| [Teardown]      | Used for specifying [user keyword teardown](https://pekkaklarck.github.io/manual/0.6/execution/tests/index.md#user-keyword-teardown).                                                                                                                                                                      |
| [Timeout]       | Used for specifying a [user keyword timeout](https://pekkaklarck.github.io/manual/0.6/syntax/advanced/index.md#user-keyword-timeout).                                                                                                                                                                      |
| [Return]        | Used for specifying [user keyword return values](https://pekkaklarck.github.io/manual/0.6/syntax/user_keywords/index.md#user-keyword-return-values). Deprecated in Robot Framework 7.0. Use the [RETURN](https://pekkaklarck.github.io/manual/0.6/syntax/user_keywords/index.md#return) statement instead. |
