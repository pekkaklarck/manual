# Libraries

Robot Framework cannot do anything without libraries. Some generally useful libraries are distributed with it as [standard libraries](#standard-libraries), but the real strength of the framework is the huge amount of [external libraries](#external-libraries) provided by the community. If they are not enough, you can also easily create your own [custom libraries](#custom-libraries).

## Standard libraries

Standard libraries are distributed with Robot Framework as part of a normal installation. Keyword references open in the standalone Libdoc viewer.

| Library                                                                                    | Description                                                                                |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| [BuiltIn](https://pekkaklarck.github.io/manual/0.6/libraries/BuiltIn.html)                 | Contains generic often needed keywords. Imported automatically and thus always available.  |
| [Collections](https://pekkaklarck.github.io/manual/0.6/libraries/Collections.html)         | Contains keywords for handling lists and dictionaries.                                     |
| [DateTime](https://pekkaklarck.github.io/manual/0.6/libraries/DateTime.html)               | Supports creating and verifying date and time values as well as calculations between them. |
| [Dialogs](https://pekkaklarck.github.io/manual/0.6/libraries/Dialogs.html)                 | Supports pausing the test execution and getting input from users.                          |
| [OperatingSystem](https://pekkaklarck.github.io/manual/0.6/libraries/OperatingSystem.html) | Enables performing various operating system related tasks.                                 |
| [Process](https://pekkaklarck.github.io/manual/0.6/libraries/Process.html)                 | Supports executing processes in the system.                                                |
| [Remote](https://github.com/robotframework/RemoteInterface)                                | Part of the remote library interface. Does not have any keywords of its own.               |
| [Screenshot](https://pekkaklarck.github.io/manual/0.6/libraries/Screenshot.html)           | Provides keywords to capture and store screenshots of the desktop.                         |
| [String](https://pekkaklarck.github.io/manual/0.6/libraries/String.html)                   | Library for manipulating strings and verifying their contents.                             |
| [Telnet](https://pekkaklarck.github.io/manual/0.6/libraries/Telnet.html)                   | Supports connecting to Telnet servers and executing commands on the opened connections.    |
| [XML](https://pekkaklarck.github.io/manual/0.6/libraries/XML.html)                         | Library for verifying and modifying XML documents.                                         |

> **Note**
>
> Standard libraries in general work out-of-the-box, but some of them have external dependencies that need to be installed before they can be used. See library documentations themselves for more details about possible dependencies.

### Spec files

Standard library spec files are hosted here as well. They contain library information in JSON format and can be used by external tools such as editors.

[BuiltIn](https://pekkaklarck.github.io/manual/0.6/libraries/BuiltIn.json) · [Collections](https://pekkaklarck.github.io/manual/0.6/libraries/Collections.json) · [DateTime](https://pekkaklarck.github.io/manual/0.6/libraries/DateTime.json) · [Dialogs](https://pekkaklarck.github.io/manual/0.6/libraries/Dialogs.json) · [OperatingSystem](https://pekkaklarck.github.io/manual/0.6/libraries/OperatingSystem.json) · [Process](https://pekkaklarck.github.io/manual/0.6/libraries/Process.json) · [Screenshot](https://pekkaklarck.github.io/manual/0.6/libraries/Screenshot.json) · [String](https://pekkaklarck.github.io/manual/0.6/libraries/String.json) · [Telnet](https://pekkaklarck.github.io/manual/0.6/libraries/Telnet.json) · [XML](https://pekkaklarck.github.io/manual/0.6/libraries/XML.json)

## External libraries

Robot Framework community has provided a huge amount of libraries for different usages such as web automation, REST APIs, databases, various GUI technologies and even mainframes. The best place to start looking for different libraries is [https://robotframework.org](https://robotframework.org/#resources).

## Custom libraries

You can also easily create your own libraries for your specific needs. See [Creating test libraries](https://pekkaklarck.github.io/manual/0.6/extend/libraries/index.md#creating-test-libraries) for more information.
