---
description: "The listener interface notifies about Robot Framework execution events and lets listeners inspect and modify data and results during execution."
---


<a id="listener"></a>

<a id="listeners"></a>
# Listener interface

Robot Framework's listener interface provides a powerful mechanism for getting
notifications and for inspecting and modifying data and results during execution.
Listeners are called, for example, when suites, tests and keywords start and end,
when result files are ready, and finally when the whole execution ends.
Example usages include communicating with external test management systems,
sending a message when a test fails, and modifying tests during execution.

Listeners are implemented as classes or modules with certain special methods.
They can be [taken into use from the command line](#registering-listeners-from-command-line) and be [registered
by libraries](#libraries-as-listeners). The former listeners are active during the whole execution
while the latter are active only when executing suites where libraries registering
them are imported.

There are two supported listener interface versions, [listener version 2](#listener-version-2) and
[listener version 3](#listener-version-3). They have mostly the same methods, but these methods are
called with different arguments. The newer listener version 3 is more powerful
and generally recommended.

!!! note
    The listener interface is used also by [custom console loggers](../execution/configuration/index.md#custom-console-loggers).

## Listener structure

Listeners are implement as modules or classes [similarly as libraries](libraries.md#creating-test-library-class-or-module).
They can implement certain named hook methods depending on what events they
are interested in. For example, if a listener wants to get a notification when
a test starts, it can implement the `start_test` method. As discussed in the
subsequent sections, different listener versions have slightly different set of
available methods and they also are called with different arguments.

```python
# Listener implemented as a module using the listener API version 3.

def start_suite(data, result):
    print(f"Suite '{data.name}' starting.")

def end_test(data, result):
    print(f"Test '{result.name}' ended with status {result.status}.")
```

Listeners do not need to implement any explicit interface, it is enough to
simply implement needed methods and they will be recognized automatically.
There are, however, base classes [robot.api.interfaces.ListenerV2](https://robot-framework.readthedocs.io/en/master/autodoc/robot.api.html#robot.api.interfaces.ListenerV2)
and [robot.api.interfaces.ListenerV3](https://robot-framework.readthedocs.io/en/master/autodoc/robot.api.html#robot.api.interfaces.ListenerV3) that can be used to get
method name completion in editors, type hints, and so on.

```python
# Same as the above example, but uses an optional base class and type hints.

from robot import result, running
from robot.api.interfaces import ListenerV3

class Example(ListenerV3):

    def start_suite(self, data: running.TestSuite, result: result.TestSuite):
        print(f"Suite '{data.name}' starting.")

    def end_test(self, data: running.TestCase, result: result.TestCase):
        print(f"Test '{result.name}' ended with status {result.status}.")
```

!!! note
    Optional listener base classes are new in Robot Framework 6.1.

In addition to using "snake case" like `start_test` with listener method names,
it is possible to use "camel case" like `startTest`. This support was added
when it was possible to run Robot Framework on Jython and implement listeners
using Java. It is preserved for backwards compatibility reasons, but not
recommended with new listeners.

## Listener interface versions

There are two supported listener interface versions with version numbers 2 and 3.
A listener can specify which version to use by having a `ROBOT_LISTENER_API_VERSION`
attribute with value 2 or 3, respectively. Starting from Robot Framework 7.0,
the listener version 3 is used by default if the version is not specified.

[Listener version 2](#listener-version-2) and [listener version 3](#listener-version-3) have mostly the same methods,
but arguments passed to these methods are different. Arguments given to listener 2
methods are strings and dictionaries containing information about execution. This
information can be inspected and sent further, but it is not possible to
modify it directly. Listener 3 methods get the same model objects that Robot Framework
itself uses, and these model objects can be both inspected and modified.

Listener version 3 is more powerful than the older listener version 2
and generally recommended.

### Listener version 2

Listeners using the listener API version 2 get notifications about various events
during execution, but they do not have access to actually executed tests and thus
cannot directly affect the execution or created results.

Listener methods in the API version 2 are listed in the following table
and in the API docs of the optional [ListenerV2](https://robot-framework.readthedocs.io/en/master/autodoc/robot.api.html#robot.api.interfaces.ListenerV2) base class.
All methods related to test execution progress have the same signature
`method(name, attributes)`, where `attributes` is a dictionary containing
details of the event. Listener methods are free to do whatever they want
to do with the information they receive, but they cannot directly change
it. If that is needed, [listener version 3](#listener-version-3) can be used instead.

| Method | Arguments | Documentation |
| --- | --- | --- |
| start_suite | name, attributes | Called when a test suite starts.<br>Contents of the attribute dictionary:<br><ul><li>`id`: Suite id. `s1` for the top level suite, `s1-s1` for its first child suite, `s1-s2` for the second child, and so on.</li><li>`longname`: Suite name including parent suites.</li><li>`doc`: Suite documentation.</li><li>`metadata`: [Free suite metadata](../syntax/suites.md#free-suite-metadata) as a dictionary.</li><li>`source`: An absolute path of the file/directory the suite was created from.</li><li>`suites`: Names of the direct child suites this suite has as a list.</li><li>`tests`: Names of the tests this suite has as a list. Does not include tests of the possible child suites.</li><li>`totaltests`: The total number of tests in this suite. and all its sub-suites as an integer.</li><li>`starttime`: Suite execution start time.</li></ul> |
| end_suite | name, attributes | Called when a test suite ends.<br>Contents of the attribute dictionary:<br><ul><li>`id`: Same as in `start_suite`.</li><li>`longname`: Same as in `start_suite`.</li><li>`doc`: Same as in `start_suite`.</li><li>`metadata`: Same as in `start_suite`.</li><li>`source`: Same as in `start_suite`.</li><li>`starttime`: Same as in `start_suite`.</li><li>`endtime`: Suite execution end time.</li><li>`elapsedtime`: Total execution time in milliseconds as an integer</li><li>`status`: Suite status as string `PASS`, `FAIL` or `SKIP`.</li><li>`statistics`: Suite statistics (number of passed and failed tests in the suite) as a string.</li><li>`message`: Error message if suite setup or teardown has failed, empty otherwise.</li></ul> |
| start_test | name, attributes | Called when a test case starts.<br>Contents of the attribute dictionary:<br><ul><li>`id`: Test id in format like `s1-s2-t2`, where the beginning is the parent suite id and the last part shows test index in that suite.</li><li>`longname`: Test name including parent suites.</li><li>`originalname`: Test name with possible variables unresolved. New in RF 3.2.</li><li>`doc`: Test documentation.</li><li>`tags`: Test tags as a list of strings.</li><li>`metadata`: [Free test metadata](../syntax/tests.md#free-test-metadata) as a dictionary. New in RF 7.5.</li><li>`template`: The name of the template used for the test. An empty string if the test not templated.</li><li>`source`: An absolute path of the test case source file. New in RF 4.0.</li><li>`lineno`: Line number where the test starts in the source file. New in RF 3.2.</li><li>`starttime`: Test execution execution start time.</li></ul> |
| end_test | name, attributes | Called when a test case ends.<br>Contents of the attribute dictionary:<br><ul><li>`id`: Same as in `start_test`.</li><li>`longname`: Same as in `start_test`.</li><li>`originalname`: Same as in `start_test`.</li><li>`doc`: Same as in `start_test`.</li><li>`tags`: Same as in `start_test`.</li><li>`metadata`: Same as in `start_test`.</li><li>`template`: Same as in `start_test`.</li><li>`source`: Same as in `start_test`.</li><li>`lineno`: Same as in `start_test`.</li><li>`starttime`: Same as in `start_test`.</li><li>`endtime`: Test execution execution end time.</li><li>`elapsedtime`: Total execution time in milliseconds as an integer</li><li>`status`: Test status as string `PASS`, `FAIL` or `SKIP`.</li><li>`message`: Status message. Normally an error message or an empty string.</li></ul> |
| start_keyword | name, attributes | Called when a keyword or a control structure such as `IF/ELSE` or `TRY/EXCEPT` starts.<br>With keywords `name` is the full keyword name containing possible library or resource name as a prefix like `MyLibrary.Example Keyword`. With control structures `name` contains string representation of parameters.<br>Keywords and control structures share most of attributes, but control structures can have additional attributes depending on their `type`.<br>Shared attributes:<br><ul><li>`type`: String specifying type of the started item. Possible values are: `KEYWORD`, `SETUP`, `TEARDOWN`, `FOR`, `WHILE`, `ITERATION`, `IF`, `ELSE IF`, `ELSE`, `TRY`, `EXCEPT`, `FINALLY`, `VAR`, `RETURN`, `BREAK`, `CONTINUE` and `ERROR`. All type values were changed in RF 4.0 and in RF 5.0 `FOR ITERATION` was changed to `ITERATION`.</li><li>`kwname`: Name of the keyword without library or resource prefix. String representation of parameters with control structures.</li><li>`libname`: Name of the library or resource file the keyword belongs to. An empty string with user keywords in a test case file and with control structures.</li><li>`doc`: Keyword documentation.</li><li>`args`: Keyword's arguments as a list of strings.</li><li>`assign`: A list of variable names that keyword's return value is assigned to.</li><li>`tags`: [Keyword tags](libraries.md#keyword-tags) as a list of strings.</li><li>`source`: An absolute path of the file where the keyword was used. New in RF 4.0.</li><li>`lineno`: Line where the keyword was used. Typically an integer, but can be `None` if a keyword has been executed by a listener. New in RF 4.0.</li><li>`status`: Initial keyword status. `NOT RUN` if keyword is not executed (e.g. due to an earlier failure), `NOT SET` otherwise. New in RF 4.0.</li><li>`starttime`: Keyword execution start time.</li></ul><br>Additional attributes for `FOR` types:<br><ul><li>`variables`: Assigned variables for each loop iteration as a list or strings.</li><li>`flavor`: Type of loop (e.g. `IN RANGE`).</li><li>`values`: List of values being looped over as a list or strings.</li><li>`start`: Start configuration. Only used with `IN ENUMERATE` loops. New in RF 6.1.</li><li>`mode`: Mode configuration. Only used with `IN ZIP` loops. New in RF 6.1.</li><li>`fill`: Fill value configuration. Only used with `IN ZIP` loops. New in RF 6.1.</li></ul><br>Additional attributes for `ITERATION` types with `FOR` loops:<br><ul><li>`variables`: Variables and string representations of their contents for one `FOR` loop iteration as a dictionary.</li></ul><br>Additional attributes for `WHILE` types:<br><ul><li>`condition`: The looping condition.</li><li>`limit`: The maximum iteration limit.</li><li>`on_limit`: What to do if the limit is exceeded. Valid values are `pass` and `fail`. New in RF 7.0.</li><li>`on_limit_message`: The custom error raised when the limit of the WHILE loop is reached. New in RF 6.1.</li></ul><br>Additional attributes for `IF` and `ELSE IF` types:<br><ul><li>`condition`: The conditional expression being evaluated. With `ELSE IF` new in RF 6.1.</li></ul><br>Additional attributes for `EXCEPT` types:<br><ul><li>`patterns`: The exception patterns being matched as a list or strings.</li><li>`pattern_type`: The type of pattern match (e.g. `GLOB`).</li><li>`variable`: The variable containing the captured exception.</li></ul><br>Additional attributes for `RETURN` types:<br><ul><li>`values`: Return values from a keyword as a list or strings.</li></ul><br>Additional attributes for `VAR` types:<br><ul><li>`name`: Variable name.</li><li>`value`: Variable value. A string with scalar variables and a list otherwise.</li><li>`scope`: Variable scope (e.g. `GLOBAL`) as a string.</li></ul><br>Additional attributes for control structures are in general new in RF 6.0. `VAR` is new in RF 7.0. |
| end_keyword | name, attributes | Called when a keyword or a control structure ends.<br>`name` is the full keyword name containing possible library or resource name as a prefix. For example, `MyLibrary.Example Keyword`.<br>Control structures have additional attributes, which change based on the `type` attribute. For descriptions of all possible attributes, see the `start_keyword` section.<br>Contents of the attribute dictionary:<br><ul><li>`type`: Same as with `start_keyword`.</li><li>`kwname`: Same as with `start_keyword`.</li><li>`libname`: Same as with `start_keyword`.</li><li>`doc`: Same as with `start_keyword`.</li><li>`args`: Same as with `start_keyword`.</li><li>`assign`: Same as with `start_keyword`.</li><li>`tags`: Same as with `start_keyword`.</li><li>`source`: Same as with `start_keyword`.</li><li>`lineno`: Same as with `start_keyword`.</li><li>`starttime`: Same as with `start_keyword`.</li><li>`endtime`: Keyword execution end time.</li><li>`elapsedtime`: Total execution time in milliseconds as an integer</li><li>`status`: Keyword status as string `PASS`, `FAIL`, `SKIP` or `NOT RUN`. `SKIP` and `NOT RUN` are new in RF 4.0.</li></ul> |
| log_message | message | Called when an executed keyword writes a log message.<br>`message` is a dictionary with the following contents:<br><ul><li>`message`: The content of the message.</li><li>`level`: [Log level](../execution/results/index.md#log-levels) used in logging the message.</li><li>`timestamp`: Message creation time in format `YYYY-MM-DD hh:mm:ss.mil`.</li><li>`html`: String `yes` or `no` denoting whether the message should be interpreted as HTML or not.</li></ul><br>Not called if the message level is below the current [threshold level](../execution/results/index.md#log-levels). |
| message | message | Called when the framework itself writes a [syslog](../execution/results/index.md#system-log) message.<br>`message` is a dictionary with the same contents as with `log_message` method. |
| library_import | name, attributes | Called when a library has been imported.<br>`name` is the name of the imported library. If the library has been given a custom name when imported it using `AS`, `name` is the specified alias.<br>Contents of the attribute dictionary:<br><ul><li>`args`: Arguments passed to the library as a list.</li><li>`originalname`: The original library name if the library has been given an alias using `AS`, otherwise same as `name`.</li><li>`source`: An absolute path to the library source. An empty string if getting the source of the library failed for some reason.</li><li>`importer`: An absolute path to the file importing the library. `None` when [BuiltIn](https://robotframework.org/robotframework/latest/libraries/BuiltIn.html) is imported as well as when using the `Import Library`{.name} keyword.</li></ul> |
| resource_import | name, attributes | Called when a resource file has been imported.<br>`name` is the name of the imported resource file without the file extension.<br>Contents of the attribute dictionary:<br><ul><li>`source`: An absolute path to the imported resource file.</li><li>`importer`: An absolute path to the file importing the resource file. `None` when using the `Import Resource`{.name} keyword.</li></ul> |
| variables_import | name, attributes | Called when a variable file has been imported.<br>`name` is the name of the imported variable file with the file extension.<br>Contents of the attribute dictionary:<br><ul><li>`args`: Arguments passed to the variable file as a list.</li><li>`source`: An absolute path to the imported variable file.</li><li>`importer`: An absolute path to the file importing the resource file. `None` when using the `Import Variables`{.name} key</li></ul> |
| output_file | path | Called when the [output file](../execution/results/index.md#output-file) is ready.<br>`path` is an absolute path to the file as a string or a string `None` if creating the output file is disabled. |
| log_file | path | Called when the [log file](../execution/results/index.md#log-file) is ready.<br>`path` is an absolute path to the file as a string.<br>Not called if creating the log file is disabled. |
| report_file | path | Called when the [report file](../execution/results/index.md#report-file) is ready.<br>`path` is an absolute path to the file as a string.<br>Not called if creating the report file is disabled. |
| xunit_file | path | Called when the [xunit file](../execution/results/index.md#xunit-file) is ready.<br>`path` is an absolute path to the file as a string.<br>Only called if creating the xunit file is enabled. |
| debug_file | path | Called when the [debug file](../execution/results/index.md#debug-file) is ready.<br>`path` is an absolute path to the file as a string.<br>Only called if creating the debug file is enabled. |
| close |  | Called when the whole test execution ends.<br>With [library listeners](#library-listeners) called when the library goes out of scope. |

### Listener version 3

Listener version 3 has mostly the same methods as [listener version 2](#listener-version-2),
but arguments of the methods related to test execution are different.
These methods get actual running and result model objects that used by Robot
Framework itself, and listeners can both query information they need and
change the model objects on the fly.

!!! note
    Modifications to the data can also be done using [pre-run modifiers](../execution/configuration/index.md#pre-run-modifiers).
    The main benefit of using listeners is that changes can be done
    dynamically based on what happens during the execution. Another
    difference is that command like options related to [selecting test cases](../execution/configuration/index.md#selecting-test-cases)
    affect tests added by pre-run modifiers but not tests added by listeners.

Listener version 3 was enhanced heavily in Robot Framework 7.0 when it got
methods related to keywords and control structures. It was enhanced further
in Robot Framework 7.1 when it got methods related to library, resource file
and variable file imports.

Listener version 3 has separate methods for library keywords, user keywords and
all control structures. If there is a need to listen to all keyword related
events, it is possible to implement `start_keyword` and `end_keyword`. In addition
to that, `start_body_item` and `end_body_item` can be implemented to get
notifications related to all keywords and control structures. These higher level
listener methods are not called if more specific methods like `start_library_keyword`
or `end_if` are implemented.

Listener methods in the API version 3 are listed in the following table
and in the API docs of the optional [ListenerV3](https://robot-framework.readthedocs.io/en/master/autodoc/robot.api.html#robot.api.interfaces.ListenerV3) base class.

| Method | Arguments | Documentation |
| --- | --- | --- |
| start_suite | data, result | Called when a test suite starts.<br>`data` and `result` are model objects representing the [executed test suite](https://robot-framework.readthedocs.org/en/master/autodoc/robot.running.html#robot.running.model.TestSuite) and [its execution results](https://robot-framework.readthedocs.org/en/master/autodoc/robot.result.html#robot.result.model.TestSuite), respectively. |
| end_suite | data, result | Called when a test suite ends.<br>Same arguments as with `start_suite`. |
| start_test | data, result | Called when a test case starts.<br>`data` and `result` are model objects representing the [executed test case](https://robot-framework.readthedocs.org/en/master/autodoc/robot.running.html#robot.running.model.TestCase) and [its execution results](https://robot-framework.readthedocs.org/en/master/autodoc/robot.result.html#robot.result.model.TestCase), respectively. |
| end_test | data, result | Called when a test case ends.<br>Same arguments as with `start_test`. |
| start_keyword | data, result | Called when a keyword starts.<br>`data` and `result` are model objects representing the [executed keyword call](https://robot-framework.readthedocs.org/en/master/autodoc/robot.running.html#robot.running.model.Keyword) and [its execution results](https://robot-framework.readthedocs.org/en/master/autodoc/robot.result.html#robot.result.model.Keyword), respectively.<br>This method is called, by default, with user keywords, library keywords and when a keyword call is invalid. It is not called if a more specific `start_user_keyword`, `start_library_keyword` or `start_invalid_keyword` method is implemented. |
| end_keyword | data, result | Called when a keyword ends.<br>Same arguments and other semantics as with `start_keyword`. |
| start_user_keyword | data, implementation, result | Called when a user keyword starts.<br>`data` and `result` are the same as with `start_keyword` and `implementation` is the actually executed [user keyword](https://robot-framework.readthedocs.io/en/master/autodoc/robot.running.html#robot.running.resourcemodel.UserKeyword).<br>If this method is implemented, `start_keyword` is not called with user keywords. |
| end_user_keyword | data, implementation, result | Called when a user keyword ends.<br>Same arguments and other semantics as with `start_user_keyword`. |
| start_library_keyword | data implementation, result | Called when a library keyword starts.<br>`data` and `result` are the same as with `start_keyword` and `implementation` represents the executed [library keyword](https://robot-framework.readthedocs.io/en/master/autodoc/robot.running.html#robot.running.librarykeyword.LibraryKeyword).<br>If this method is implemented, `start_keyword` is not called with library keywords. |
| end_library_keyword | data, implementation, result | Called when a library keyword ends.<br>Same arguments and other semantics as with `start_library_keyword`. |
| start_invalid_keyword | data implementation, result | Called when an invalid keyword call starts.<br>`data` and `result` are the same as with `start_keyword` and `implementation` represents the [invalid keyword call](https://robot-framework.readthedocs.io/en/master/autodoc/robot.running.html#robot.running.invalidkeyword.InvalidKeyword). Keyword may not have been found, there could have been multiple matches, or the keyword call itself could have been invalid.<br>If this method is implemented, `start_keyword` is not called with invalid keyword calls. |
| end_invalid_keyword | data, implementation, result | Called when an invalid keyword call ends.<br>Same arguments and other semantics as with `start_invalid_keyword`. |
| start_for, start_for_iteration, start_while, start_while_iteration, start_if, start_if_branch, start_try, start_try_branch, start_group, start_var, start_continue, start_break, start_return | data, result | Called when control structures start.<br>See the documentation and type hints of the optional [ListenerV3](https://robot-framework.readthedocs.io/en/master/autodoc/robot.api.html#robot.api.interfaces.ListenerV3) base class for more information. |
| end_for, end_for_iteration, end_while, end_while_iteration, end_if, end_if_branch, end_try, end_try_branch, end_group, end_var, end_continue, end_break, end_return | data, result | Called when control structures end.<br>See the documentation and type hints of the optional [ListenerV3](https://robot-framework.readthedocs.io/en/master/autodoc/robot.api.html#robot.api.interfaces.ListenerV3) base class for more information. |
| start_error | data, result | Called when invalid syntax starts. |
| end_error | data, result | Called when invalid syntax ends. |
| start_body_item | data, result | Called when a keyword or a control structure starts, unless a more specific method such as `start_keyword` or `start_if` is implemented. |
| end_body_item | data, result | Called when a keyword or a control structure ends, unless a more specific method such as `end_keyword` or `end_if` is implemented. |
| log_message | message | Called when an executed keyword writes a log message. `message` is a model object representing the [logged message](https://robot-framework.readthedocs.org/en/master/autodoc/robot.result.html#robot.result.model.Message).<br>This method is not called if the message has level below the current [threshold level](../execution/results/index.md#log-levels). |
| message | message | Called when the framework itself writes a [syslog](../execution/results/index.md#system-log) message.<br>`message` is same object as with `log_message`. |
| library_import | library, importer | Called after a library has been imported.<br>[library](https://robot-framework.readthedocs.io/en/stable/autodoc/robot.running.html#robot.running.testlibraries.TestLibrary) represents the imported library. It can be inspected and also modified. [importer](https://robot-framework.readthedocs.io/en/stable/autodoc/robot.running.html#robot.running.resourcemodel.Import) contains information about the location where the library was imported. |
| resource_import | resource, importer | Called after a resource file has been imported.<br>[resource](https://robot-framework.readthedocs.io/en/stable/autodoc/robot.running.html#robot.running.resourcemodel.ResourceFile) represents the imported resource file. It can be inspected and also modified. [importer](https://robot-framework.readthedocs.io/en/stable/autodoc/robot.running.html#robot.running.resourcemodel.Import) contains information about the location where the resource was imported. |
| variables_import | attrs, importer | Called after a variable file has been imported.<br>`attrs` contains information about the imported variable file as a dictionary. It can be inspected, but modifications to it have no effect. [importer](https://robot-framework.readthedocs.io/en/stable/autodoc/robot.running.html#robot.running.resourcemodel.Import) contains information about the location where the variable file was imported.<br>This method will be changed in the future so that the `attrs` dictionary is replaced with an object representing the imported variable file. |
| result_file | kind, path | Called, by default, when a [result file](../execution/results/index.md#file-types) like an output file or a log file is ready.<br>`kind` is a string `OUTPUT`, `REPORT`, `LOG`, `XUNIT` or `DEBUG`. `path` is an absolute path to the file as a `pathlib.Path` object.<br>Not called if a more specific result file related method like `output_file` or `log_file` is implemented or when creating a result file is disabled.<br>New in Robot Framework 7.5. |
| output_file | path | Called when the [output file](../execution/results/index.md#output-file) is ready.<br>`path` is an absolute path to the file as a `pathlib.Path` object or the `None` object if creating the output file is disabled.<br>Starting from Robot Framework 7.5, the generic `result_file` method is called if this method is not implemented and creating the output file is not disabled. |
| log_file | path | Called when [log file](../execution/results/index.md#log-file) is ready.<br>`path` is an absolute path to the file as a `pathlib.Path` object.<br>Not called if creating the log file is disabled.<br>Starting from Robot Framework 7.5, the generic `result_file` method is called if this method is not implemented. |
| report_file | path | Called when [report file](../execution/results/index.md#report-file) is ready.<br>`path` is an absolute path to the file as a `pathlib.Path` object.<br>Not called if creating the report file is disabled.<br>Starting from Robot Framework 7.5, the generic `result_file` method is called if this method is not implemented. |
| xunit_file | path | Called when [xunit file](../execution/results/index.md#xunit-file) is ready.<br>`path` is an absolute path to the file as a `pathlib.Path` object.<br>Only called if creating the xunit file is enabled.<br>Starting from Robot Framework 7.5, the generic `result_file` method is called if this method is not implemented. |
| debug_file | path | Called when [debug file](../execution/results/index.md#debug-file) is ready.<br>`path` is an absolute path to the file as a `pathlib.Path` object.<br>Only called if creating the debug file is enabled.<br>Starting from Robot Framework 7.5, the generic `result_file` method is called if this method is not implemented. |
| close |  | Called when the whole test execution ends.<br>With [library listeners](#library-listeners) called when the library goes out of scope. |

!!! note
    Methods related to keywords and control structures are new in
    Robot Framework 7.0.

!!! note
    Methods related to library, resource file and variable file imports
    are new in Robot Framework 7.1.

!!! note
    Prior to Robot Framework 7.0, paths passed to result file related listener
    version 3 methods were strings.

## Taking listeners into use

### Registering listeners from command line

Listeners that need to be active during the whole execution must be taken into
use from the command line. That is done using the `--listener`{.option} option
so that the name of the listener is given to it as an argument. The listener
name is got from the name of the class or module implementing the
listener, similarly as [library name](libraries.md#library-name) is got from the class or module
implementing the library. The specified listeners must be in the same [module
search path](../execution/configuration/index.md#module-search-path) where test libraries are searched from when they are imported.
In addition to registering a listener by using a name, it is possible to give
an absolute or a relative path to the listener file [similarly as with test
libraries](../syntax/libraries.md#using-physical-path-to-library). It is possible to take multiple listeners
into use by using this option several times:

```text
robot --listener MyListener tests.robot
robot --listener path/to/MyListener.py tests.robot
robot --listener module.Listener --listener AnotherListener tests.robot
```

It is also possible to give arguments to listener classes from the command
line. Arguments are specified after the listener name (or path) using a colon
(`:`) as a separator. If a listener is given as an absolute Windows path,
the colon after the drive letter is not considered a separator.
Additionally, it is possible to use a semicolon (`;`) as an
alternative argument separator. This is useful if listener arguments
themselves contain colons, but requires surrounding the whole value with
quotes on UNIX-like operating systems:

```text
robot --listener listener.py:arg1:arg2 tests.robot
robot --listener "listener.py;arg:with:colons" tests.robot
robot --listener c:\path\listener.py;d:\first\arg;e:\second\arg tests.robot
```

In addition to passing arguments one-by-one as positional arguments, it is
possible to pass them using the [named argument syntax](../syntax/tests.md#named-argument-syntax) similarly as when using
keywords:

```text
robot --listener listener.py:name=value tests.robot
robot --listener "listener.py;name=value:with:colons;second=argument" tests.robot
```

Listener arguments are automatically converted using [same rules as with
keywords](libraries.md#supported-conversions) based on [type hints](libraries.md#specifying-argument-types-using-function-annotations) and [default values](libraries.md#implicit-argument-types-based-on-default-values). For example,
this listener

```python
class Listener:

    def __init__(self, port: int, log=True):
        self.port = post
        self.log = log
```

could be used like

```text
robot --listener Listener:8270:false
```

and the first argument would be converted to an integer based on the type hint
and the second to a Boolean based on the default value.

!!! note
    Both the named argument syntax and argument conversion are new in
    Robot Framework 4.0.

<a id="library-listeners"></a>

<a id="library listeners"></a>
<a id="Librariesaslisteners"></a>
### Libraries as listeners

Sometimes it is useful also for [test libraries](../syntax/libraries.md#using-test-libraries) to get notifications about
test execution. This allows them, for example, to perform certain clean-up
activities automatically when a test suite or the whole test execution ends.

#### Registering listener

A test library can register a listener by using the `ROBOT_LIBRARY_LISTENER`
attribute. The value of this attribute should be an instance of the listener
to use. It may be a totally independent listener or the library itself can
act as a listener. To avoid listener methods to be exposed as keywords in
the latter case, it is possible to prefix them with an underscore.
For example, instead of using `end_suite` it is possible to use `_end_suite`.

Following examples illustrates using an external listener as well as a library
acting as a listener itself:

```python
from listener import Listener

class LibraryWithExternalListener:
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_LISTENER = Listener()

    def example_keyword(self):
         ...
```

```python
class LibraryItselfAsListener:
    ROBOT_LIBRARY_SCOPE = 'SUITE'
    ROBOT_LISTENER_API_VERSION = 2

    def __init__(self):
        self.ROBOT_LIBRARY_LISTENER = self

    # Use the '_' prefix to avoid listener method becoming a keyword.
    def _end_suite(self, name, attrs):
        print(f"Suite '{name}' ending with status {attrs['id']}.")

    def example_keyword(self):
         ...
```

As the second example above already demonstrated, library listeners can
specify [listener interface versions](#listener-interface-versions) using the `ROBOT_LISTENER_API_VERSION`
attribute exactly like any other listener.

Starting from Robot Framework 7.0, a listener can register itself to be a listener
also by using a string `SELF` (case-insensitive) as a listener. This is especially
convenient when using the [@library decorator](libraries.md#library-decorator):

```python
from robot.api.deco import keyword, library

@library(scope='SUITE', listener='SELF')
class LibraryItselfAsListener:

    # Listener version is not specified, so uses the listener version 3 by default.
    # When using the @library decorator, keywords must use the @keyword decorator,
    # so there is no need to use the '_' prefix here.
    def end_suite(self, data, result):
        print(f"Suite '{data.name}' ending with status {result.status}.")

    @keyword
    def example_keyword(self):
         ...
```

It is also possible to specify multiple listeners for a single library by
giving `ROBOT_LIBRARY_LISTENER` a value as a list:

```python
from listeners import Listener1, Listener2, Listener3

class LibraryWithMultipleListeners:
    ROBOT_LIBRARY_LISTENER = [Listener1(), Listener2(), Listener3()]

    def example_keyword(self):
         ...
```

#### Called listener methods

Library listeners get notifications about all events in suites where
libraries using them are imported. In practice this means that suite,
test, keyword, control structure and log message related methods are
called. In addition to them, the `close` method is called when the library
goes out of the scope.

If library creates a new listener instance every time when the library
itself is instantiated, the actual listener instance to use will change
according to the [library scope](libraries.md#library-scope).

## Listener calling order

By default, listeners are called in the order they are taken into use so that
listeners registered from the command line are called before library listeners.
It is, however, possible to control the calling order by setting the special
`ROBOT_LISTENER_PRIORITY` attribute to an integer or a floating point value.
The bigger the number, the higher precedence the listener has and the earlier
it is called. The number can be positive or negative and it is zero by default.

The custom order does not affect the `close` method of library listeners, though.
That method is always called when the library goes out of its scope.

!!! note
    Controlling listener calling order is new in Robot Framework 7.1.

## Listener examples

This section contains examples using the listener interface. First examples
illustrate getting notifications during execution and latter examples modify
executed tests and created results.

### Getting information

The first example is implemented as a Python module. It uses the [listener
version 2](#listener-version-2), but could equally well be implemented by using the [listener
version 3](#listener-version-3).

```python
"""Listener that stops execution if a test fails."""

ROBOT_LISTENER_API_VERSION = 2

def end_test(name, attrs):
    if attrs['status'] == 'FAIL':
        print(f"Test '{name}'" failed: {attrs['message']}")
        input("Press enter to continue.")
```

If the above example would be saved to, for example, `PauseExecution.py`{.file}
file, it could be used from the command line like this:

```text
robot --listener path/to/PauseExecution.py tests.robot
```

The next example, which still uses the listener version 2, is slightly more
complicated. It writes all the information it gets into a text file in
a temporary directory without much formatting. The filename may be given
from the command line, but it also has a default value. Note that in real usage,
the [debug file](../execution/results/index.md#debug-file) functionality available through the command line option
`--debugfile`{.option} is probably more useful than this example.

```python
import os.path
import tempfile

class Example:
    ROBOT_LISTENER_API_VERSION = 2

    def __init__(self, file_name='listen.txt'):
        path = os.path.join(tempfile.gettempdir(), file_name)
        self.file = open(path, 'w')

    def start_suite(self, name, attrs):
        self.file.write("%s '%s'\n" % (name, attrs['doc']))

    def start_test(self, name, attrs):
        tags = ' '.join(attrs['tags'])
        self.file.write("- %s '%s' [ %s ] :: " % (name, attrs['doc'], tags))

    def end_test(self, name, attrs):
        if attrs['status'] == 'PASS':
            self.file.write('PASS\n')
        else:
            self.file.write('FAIL: %s\n' % attrs['message'])

    def end_suite(self, name, attrs):
         self.file.write('%s\n%s\n' % (attrs['status'], attrs['message']))

    def close(self):
         self.file.close()
```

### Modifying data and results

The following examples illustrate how to modify the executed tests and suites
as well as the execution results. All these examples require using
the [listener version 3](#listener-version-3).

#### Modifying executed suites and tests

Changing what is executed is as easy as modifying the model objects representing
executed data passed to listener methods. This is illustrated by the example below that
adds a new test to each executed suite and a new keyword call to each test.

```python
def start_suite(data, result):
    data.tests.create(name='New test')

def start_test(data, result):
    data.body.create_keyword(name='Log', args=['Keyword added by listener!'])
```

This API is very similar to the [pre-run modifier](../execution/configuration/index.md#pre-run-modifier) API that can be used
to modify suites and tests before the whole test execution starts. The main
benefit of using the listener API is that modifications can be done
dynamically based on execution results or otherwise. This allows, for example,
interesting possibilities for model based testing.

Although the listener interface is not built on top of Robot Framework's
internal [visitor interface](https://robot-framework.readthedocs.org/en/master/autodoc/robot.model.html#module-robot.model.visitor) similarly as the pre-run modifier API,
listeners can still use the visitors interface themselves. For example,
the `SelectEveryXthTest` visitor used in [pre-run modifier](../execution/configuration/index.md#pre-run-modifier) examples could
be used like this:

```python
from SelectEveryXthTest import SelectEveryXthTest

def start_suite(suite, result):
    selector = SelectEveryXthTest(x=2)
    suite.visit(selector)
```

#### Accessing library or resource file

It is possible to get more information about the actually executed keyword and
the library or resource file it belongs to:

```python
from robot.running import Keyword as KeywordData, LibraryKeyword
from robot.result import Keyword as KeywordResult

def start_library_keyword(data: KeywordData,
                          implementation: LibraryKeyword,
                          result: KeywordResult):
    library = implementation.owner
    print(f"Keyword '{implementation.name}' is implemented in library "
          f"'{library.name}' at '{implementation.source}' on line "
          f"{implementation.lineno}. The library has {library.scope.name} "
          f"scope and the current instance is {library.instance}.")
```

As the above example illustrates, it is possible to get an access to the actual
library instance. This means that listeners can inspect the library state and also
modify it. With user keywords it is even possible to modify the keyword itself or,
via the `owner` resource file, any other keyword in the resource file.

#### Modifying results

Test execution results can be altered by modifying the result objects passed to
listener methods. This is demonstrated by the following listener that is implemented
as a class and also uses type hints:

```python
from robot import result, running

class ResultModifier:

    def __init__(self, max_seconds: float = 10.0):
        self.max_seconds = max_seconds

    def start_suite(self, data: running.TestSuite, result: result.TestSuite):
        result.doc = 'Documentation set by listener.'
        # Information about tests only available via data at this point.
        smoke_tests = [test for test in data.tests if 'smoke' in test.tags]
        result.metadata['Smoke tests'] = len(smoke_tests)

    def end_test(self, data: running.TestCase, result: result.TestCase):
        elapsed_seconds = result.elapsed_time.total_seconds()
        if result.status == 'PASS' and elapsed_seconds > self.max_seconds:
            result.status = 'FAIL'
            result.message = 'Test execution took too long.'

    def log_message(self, msg: result.Message):
        if msg.level == 'WARN' and not msg.html:
            msg.message = f'<b style="font-size: 1.5em">{msg.message}</b>'
            msg.html = True
        if self._message_is_not_relevant(msg.message):
            msg.message = None

    def _message_is_not_relevant(self, message: str) -> bool:
        ...
```

A limitation is that modifying the name of the current test suite or test
case is not possible because it has already been written to the [output.xml](../execution/results/index.md#outputxml)
file when listeners are called. Due to the same reason modifying already
finished tests in the `end_suite` method has no effect either.

When modifying logged messages, it is possible to remove a message altogether
by setting `message` to `None` as the above example demonstrates. This can be
used for removing sensitive or non-relevant messages so that there is nothing
visible in the log file.

This API is very similar to the [pre-Rebot modifier](../execution/results/index.md#pre-rebot-modifier) API that can be used
to modify results before report and log are generated. The main difference is
that listeners modify also the created `output.xml`{.file} file.

!!! note
    Removing messages altogether by setting them to `None` is new in
    Robot Framework 7.2.

#### Changing keyword and control structure status

Listeners can also affect the execution flow by changing statuses of the executed
keywords and control structures. For example, if a listener changes the status of
a passed keyword to FAIL, the keyword is considered failed exactly as if it had
failed normally. Similarly, it is possible to change the status of a passed or
failed keyword to SKIP to get the keyword and the whole test skipped. It is
also possible to silence failures by changing the status to PASS, but this
should be done only in special cases and with great care to avoid hiding real
failures.

The following example demonstrates changing the status by failing keywords
that take too long time to execute. The previous example had similar logic
with tests, but this listener also stops the execution immediately if there
is a keyword that is too slow. As the example shows, listeners can also change
the error message, not only the status.

```python
from robot import result, running

class KeywordPerformanceMonitor:

    def __init__(self, max_seconds: float = 0.1):
        self.max_seconds = max_seconds

    def end_keyword(self, data: running.Keyword, result: result.Keyword):
        elapsed_seconds = result.elapsed_time.total_seconds()
        if result.status == 'PASS' and elapsed_seconds > self.max_seconds:
            result.status = 'FAIL'
            result.message = 'Keyword execution took too long.'
```

!!! note
    Changes to status only affect the execution flow starting from
    Robot Framework 7.1.

### More examples

Keyword and control structure related listener version 3 methods are so versatile
that covering them fully here in the User Guide is not possible. For more examples,
you can see the [acceptance tests](https://github.com/robotframework/robotframework/tree/master/atest/testdata/output/listener_interface/body_items_v3) using theses methods in various ways.

