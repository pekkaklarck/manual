# Command line options

This appendix lists the command line options for [executing test cases](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#executing-test-cases), [executing tasks](https://pekkaklarck.github.io/manual/0.6/execution/tasks/index.md#executing-tasks), and [post-processing outputs](https://pekkaklarck.github.io/manual/0.6/execution/post_processing/index.md#post-processing-outputs). It also lists the environment variables that affect execution and post-processing.

## Command line options for test execution

- **`--rpa`**

  Turn on [generic automation](https://pekkaklarck.github.io/manual/0.6/execution/tasks/index.md#task-execution) mode.

- **`--language <lang>`**

  Activate [localization](https://pekkaklarck.github.io/manual/0.6/syntax/data/index.md#localization). `lang` can be a name or a code of a [built-in language](https://pekkaklarck.github.io/manual/0.6/appendix/translations/index.md#translations), or a path or a module name of a custom language file.

- **`-F, --extension <value>`**

  [Parse only these files](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#selecting-files-to-parse) when executing a directory.

- **`-I, --parseinclude <pattern>`**

  [Parse only matching files](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#selecting-files-to-parse) when executing a directory.

- **`-N, --name <name>`**

  [Sets the name](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-suite-name) of the top-level test suite.

- **`-D, --doc <document>`**

  [Sets the documentation](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-suite-documentation) of the top-level test suite.

- **`-M, --metadata <name:value>`**

  [Sets free metadata](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-free-suite-metadata) for the top level test suite.

- **`-G, --settag <tag>`**

  [Sets the tag(s)](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-test-tags) to all executed test cases.

- **`-t, --test <name>`**

  [Selects the test cases by name](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#by-test-names).

- **`--task <name>`**

  Alias for `--test` that can be used when [executing tasks](https://pekkaklarck.github.io/manual/0.6/execution/tasks/index.md#executing-tasks).

- **`-s, --suite <name>`**

  [Selects the test suites](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#by-suite-names) by name.

- **`-R, --rerunfailed <file>`**

  [Selects failed tests](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#re-executing-failed-test-cases) from an earlier [output file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#output-file) to be re-executed.

- **`-S, --rerunfailedsuites <file>`**

  [Selects failed test suites](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#re-executing-failed-test-suites) from an earlier [output file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#output-file) to be re-executed.

- **`-i, --include <tag>`**

  [Selects the test cases](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#by-tag-names) by tag.

- **`-e, --exclude <tag>`**

  [Selects the test cases](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#by-tag-names) by tag.

- **`--skip <tag>`**

  Tests having given tag will be [skipped](https://pekkaklarck.github.io/manual/0.6/execution/tests/index.md#skipped). Tag can be a pattern.

- **`--skiponfailure <tag>`**

  Tests having given tag will be [skipped](https://pekkaklarck.github.io/manual/0.6/execution/tests/index.md#skipped) if they fail.

- **`-v, --variable <name:value>`**

  Sets [individual variables](https://pekkaklarck.github.io/manual/0.6/syntax/variables/index.md#command-line-variables).

- **`-V, --variablefile <path:args>`**

  Sets variables using [variable files](https://pekkaklarck.github.io/manual/0.6/syntax/variable_files/index.md#variable-files).

- **`-d, --outputdir <dir>`**

  Defines where to [create result files](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#output-directory).

- **`-o, --output <file>`**

  Sets the path to the generated [output file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#output-file).

- **`--legacyoutput`**

  Creates output file in [Robot Framework 6.x compatible format](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#legacy-xml-format).

- **`-l, --log <file>`**

  Sets the path to the generated [log file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#log-file).

- **`-r, --report <file>`**

  Sets the path to the generated [report file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#report-file).

- **`-x, --xunit <file>`**

  Sets the path to the generated [xUnit compatible result file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#xunit-compatible-result-file).

- **`-b, --debugfile <file>`**

  A [debug file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#debug-file) that is written during execution.

- **`-T, --timestampoutputs`**

  [Adds a timestamp](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#timestamping-execution-artifacts) to [result files](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#file-types) listed above.

- **`--splitlog`**

  [Split log file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#splitting-logs) into smaller pieces that open in browser transparently.

- **`--logtitle <title>`**

  [Sets a title](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-titles) for the generated test log.

- **`--reporttitle <title>`**

  [Sets a title](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-titles) for the generated test report.

- **`--reportbackground <colors>`**

  [Sets background colors](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-background-colors) of the generated report.

- **`--maxerrorlines <lines>`**

  Sets the number of [error lines](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#limiting-error-message-length-in-reports) shown in report when tests fail.

- **`--maxassignlength <characters>`**

  Sets the number of characters shown in log when [variables are assigned](https://pekkaklarck.github.io/manual/0.6/syntax/variables/index.md#automatically-logging-assigned-variable-value).

- **`-L, --loglevel <level>`**

  [Sets the threshold level](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-log-level) for logging. Optionally the default [visible log level](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#visible-log-level) can be given separated with a colon (:).

- **`--suitestatlevel <level>`**

  Defines how many [levels to show](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#configuring-displayed-suite-statistics) in the *Statistics by Suite* table in outputs.

- **`--tagstatinclude <tag>`**

  [Includes only these tags](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#including-and-excluding-tag-statistics) in the *Statistics by Tag* table.

- **`--tagstatexclude <tag>`**

  [Excludes these tags](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#including-and-excluding-tag-statistics) from the *Statistics by Tag* table.

- **`--tagstatcombine <tags:title>`**

  Creates [combined statistics based on tags](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#generating-combined-tag-statistics).

- **`--tagdoc <pattern:doc>`**

  Adds [documentation to the specified tags](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#adding-documentation-to-tags).

- **`--tagstatlink <pattern:link:title>`**

  Adds [external links](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#creating-links-from-tag-names) to the *Statistics by Tag* table.

- **`--expandkeywords <name:pattern|tag:pattern>`**

  Automatically [expand keywords](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#automatically-expanding-keywords) in the generated log file.

- **`--removekeywords <all|passed|name:pattern|tag:pattern|for|while|wuks>`**

  [Removes keyword data](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#removing-and-flattening-keywords) from the generated log file.

- **`--flattenkeywords <for|while|iteration|name:pattern|tag:pattern>`**

  [Flattens keywords](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#removing-and-flattening-keywords) in the generated log file.

- **`--listener <name:args>`**

  [Sets a listener](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-listeners) for monitoring test execution.

- **`--nostatusrc`**

  Sets the [return code](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#return-codes) to zero regardless of failures in test cases. Error codes are returned normally.

- **`--runemptysuite`**

  Executes tests also if the selected [test suites are empty](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#when-no-tests-match-selection).

- **`--dryrun`**

  In the [dry run](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#dry-run) mode tests are run without executing keywords originating from test libraries. Useful for validating test data syntax.

- **`-X, --exitonfailure`**

  [Stops test execution](https://pekkaklarck.github.io/manual/0.6/execution/tests/index.md#stopping-when-first-test-case-fails) if any test fails.

- **`--exitonerror`**

  [Stops test execution](https://pekkaklarck.github.io/manual/0.6/execution/tests/index.md#stopping-on-parsing-or-execution-error) if any error occurs when parsing test data, importing libraries, and so on.

- **`--skipteardownonexit`**

  [Skips teardowns](https://pekkaklarck.github.io/manual/0.6/execution/tests/index.md#handling-teardowns) if test execution is prematurely stopped.

- **`--prerunmodifier <name:args>`**

  Activate [programmatic modification of test data](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#programmatic-modification-of-test-data).

- **`--prerebotmodifier <name:args>`**

  Activate [programmatic modification of results](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#programmatic-modification-of-results).

- **`--randomize <all|suites|tests|none>`**

  [Randomizes](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#randomizing-execution-order) test execution order.

- **`--console <verbose|dotted|quiet|none|custom>`**

  [Console output type](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#built-in-console-loggers). Also accepts [custom console loggers](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#custom-console-loggers).

- **`--dotted`**

  Shortcut for `--console dotted`.

- **`--quiet`**

  Shortcut for `--console quiet`.

- **`-W, --consolewidth <width>`**

  [Sets the width](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#console-width) of the console output.

- **`-C, --consolecolors <auto|on|ansi|off>`**

  [Specifies are colors](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#console-colors) used on the console.

- **`--consolelinks <auto|off>`**

  Controls [making paths to results files hyperlinks](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#console-links).

- **`-K, --consolemarkers <auto|on|off>`**

  Show [markers on the console](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#console-markers) when top level keywords in a test case end.

- **`-P, --pythonpath <path>`**

  Additional locations to add to the [module search path](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#module-search-path).

- **`-A, --argumentfile <path>`**

  A text file to [read more arguments](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#argument-files) from.

- **`-h, --help`**

  Prints [usage instructions](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#getting-help-and-version-information).

- **`--version`**

  Prints the [version information](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#getting-help-and-version-information).

## Command line options for post-processing outputs

- **`--rpa`**

  Turn on [generic automation](https://pekkaklarck.github.io/manual/0.6/execution/tasks/index.md#task-execution) mode.

- **`-R, --merge`**

  Changes result combining behavior to [merging](https://pekkaklarck.github.io/manual/0.6/execution/post_processing/index.md#merging-results).

- **`-N, --name <name>`**

  [Sets the name](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-suite-name) of the top level test suite.

- **`-D, --doc <document>`**

  [Sets the documentation](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-suite-documentation) of the top-level test suite.

- **`-M, --metadata <name:value>`**

  [Sets free metadata](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-free-suite-metadata) for the top-level test suite.

- **`-G, --settag <tag>`**

  [Sets the tag(s)](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#setting-test-tags) to all processed test cases.

- **`-t, --test <name>`**

  [Selects the test cases by name](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#by-test-names).

- **`--task <name>`**

  Alias for `--test`.

- **`-s, --suite <name>`**

  [Selects the test suites](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#by-suite-names) by name.

- **`-i, --include <tag>`**

  [Selects the test cases](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#by-tag-names) by tag.

- **`-e, --exclude <tag>`**

  [Selects the test cases](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#by-tag-names) by tag.

- **`-d, --outputdir <dir>`**

  Defines where to [create result files](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#output-directory).

- **`-o, --output <file>`**

  Sets the path to the generated [output file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#output-file).

- **`--legacyoutput`**

  Creates output file in [Robot Framework 6.x compatible format](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#legacy-xml-format).

- **`-l, --log <file>`**

  Sets the path to the generated [log file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#log-file).

- **`-r, --report <file>`**

  Sets the path to the generated [report file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#report-file).

- **`-x, --xunit <file>`**

  Sets the path to the generated [xUnit compatible result file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#xunit-compatible-result-file).

- **`-T, --timestampoutputs`**

  [Adds a timestamp](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#timestamping-execution-artifacts) to [result files](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#file-types) listed above.

- **`--splitlog`**

  [Split log file](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#splitting-logs) into smaller pieces that open in browser transparently.

- **`--logtitle <title>`**

  [Sets a title](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-titles) for the generated test log.

- **`--reporttitle <title>`**

  [Sets a title](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-titles) for the generated test report.

- **`--reportbackground <colors>`**

  [Sets background colors](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-background-colors) of the generated report.

- **`-L, --loglevel <level>`**

  [Sets the threshold level](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-log-level) to select log messages. Optionally the default [visible log level](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#visible-log-level) can be given separated with a colon (:).

- **`--suitestatlevel <level>`**

  Defines how many [levels to show](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#configuring-displayed-suite-statistics) in the *Statistics by Suite* table in outputs.

- **`--tagstatinclude <tag>`**

  [Includes only these tags](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#including-and-excluding-tag-statistics) in the *Statistics by Tag* table.

- **`--tagstatexclude <tag>`**

  [Excludes these tags](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#including-and-excluding-tag-statistics) from the *Statistics by Tag* table.

- **`--tagstatcombine <tags:title>`**

  Creates [combined statistics based on tags](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#generating-combined-tag-statistics).

- **`--tagdoc <pattern:doc>`**

  Adds [documentation to the specified tags](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#adding-documentation-to-tags).

- **`--tagstatlink <pattern:link:title>`**

  Adds [external links](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#creating-links-from-tag-names) to the *Statistics by Tag* table.

- **`--expandkeywords <name:pattern|tag:pattern>`**

  Automatically [expand keywords](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#automatically-expanding-keywords) in the generated log file.

- **`--removekeywords <all|passed|name:pattern|tag:pattern|for|wuks>`**

  [Removes keyword data](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#removing-and-flattening-keywords) from the generated outputs.

- **`--flattenkeywords <for|foritem|name:pattern|tag:pattern>`**

  [Flattens keywords](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#removing-and-flattening-keywords) in the generated outputs.

- **`--starttime <timestamp>`**

  Sets the [starting time](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-start-and-end-time-of-execution) of test execution when creating reports.

- **`--endtime <timestamp>`**

  Sets the [ending time](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#setting-start-and-end-time-of-execution) of test execution when creating reports.

- **`--nostatusrc`**

  Sets the [return code](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#return-codes) to zero regardless of failures in test cases. Error codes are returned normally.

- **`--processemptysuite`**

  Processes output files even if files contain [empty test suites](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#when-no-tests-match-selection).

- **`--prerebotmodifier <name:args>`**

  Activate [programmatic modification of results](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#programmatic-modification-of-results).

- **`--console <verbose|quiet|none|custom>`**

  [Controlling Rebot console output](https://pekkaklarck.github.io/manual/0.6/execution/post_processing/index.md#controlling-rebot-console-output). Also accepts [custom console loggers](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#custom-console-loggers).

- **`--quiet`**

  Shortcut for `--console quiet`.

- **`-C, --consolecolors <auto|on|ansi|off>`**

  [Specifies are colors](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#console-colors) used on the console.

- **`--consolelinks <auto|off>`**

  Controls [making paths to results files hyperlinks](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#console-links).

- **`-P, --pythonpath <path>`**

  Additional locations to add to the [module search path](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#module-search-path).

- **`-A, --argumentfile <path>`**

  A text file to [read more arguments](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#argument-files) from.

- **`-h, --help`**

  Prints [usage instructions](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#getting-help-and-version-information).

- **`--version`**

  Prints the [version information](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#getting-help-and-version-information).

## Environment variables for execution and post-processing

- **`ROBOT_OPTIONS` and `REBOT_OPTIONS`**

  Space separated list of default options to be placed [in front of any explicit options](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#robot_options-and-rebot_options-environment-variables) on the command line.

- **`ROBOT_SYSLOG_FILE`**

  Path to a [syslog](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#system-log) file where Robot Framework writes internal information about parsing test case files and running tests.

- **`ROBOT_SYSLOG_LEVEL`**

  Log level to use when writing to the [syslog](https://pekkaklarck.github.io/manual/0.6/execution/results/index.md#system-log) file.

- **`ROBOT_INTERNAL_TRACES`**

  When set to any non-empty value, Robot Framework's internal methods are included in [error tracebacks](https://pekkaklarck.github.io/manual/0.6/execution/basics/index.md#debugging-problems).
