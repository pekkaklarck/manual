---
description: "Robot Framework's standard libraries, with their keyword documentation and spec files, and where to find external libraries."
---

# Libraries

Robot Framework cannot do anything without libraries. Some generally useful libraries
are distributed with it as [standard libraries](#standard-libraries), but the real
strength of the framework is the huge amount of [external libraries](#external-libraries)
provided by the community. If they are not enough, you can also easily create your
own [custom libraries](#custom-libraries).

## Standard libraries

Standard libraries are distributed with Robot Framework as part of a normal installation.
Each library's documentation opens here, below the Manual's header and with the
version menu. The [standalone pages](#standalone-pages) show it on its own.

| Library                                                                           | Description                                                                                |
|-----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| [BuiltIn](BuiltIn.md)                                                             | Contains generic often needed keywords. Imported automatically and thus always available.  |
| [Collections](Collections.md)                                                     | Contains keywords for handling lists and dictionaries.                                     |
| [DateTime](DateTime.md)                                                           | Supports creating and verifying date and time values as well as calculations between them. |
| [Dialogs](Dialogs.md)                                                             | Supports pausing the test execution and getting input from users.                          |
| [OperatingSystem](OperatingSystem.md)                                             | Enables performing various operating system related tasks.                                 |
| [Process](Process.md)                                                             | Supports executing processes in the system.                                                |
| [Remote](https://github.com/robotframework/RemoteInterface)                       | Part of the remote library interface. Does not have any keywords of its own.               |
| [Screenshot](Screenshot.md)                                                       | Provides keywords to capture and store screenshots of the desktop.                         |
| [String](String.md)                                                               | Library for manipulating strings and verifying their contents.                             |
| [Telnet](Telnet.md)                                                               | Supports connecting to Telnet servers and executing commands on the opened connections.    |
| [XML](XML.md)                                                                     | Library for verifying and modifying XML documents.                                         |

!!! note

    Standard libraries in general work out-of-the-box, but some of them have external
    dependencies that need to be installed before they can be used. See library documentations
    themselves for more details about possible dependencies.

### Standalone pages

The library documentation is also available as standalone Libdoc pages, which
are handy for offline use and as links from other sites.

[BuiltIn](BuiltIn.html){data-rf-standalone="keyword-reference"} ·
[Collections](Collections.html){data-rf-standalone="keyword-reference"} ·
[DateTime](DateTime.html){data-rf-standalone="keyword-reference"} ·
[Dialogs](Dialogs.html){data-rf-standalone="keyword-reference"} ·
[OperatingSystem](OperatingSystem.html){data-rf-standalone="keyword-reference"} ·
[Process](Process.html){data-rf-standalone="keyword-reference"} ·
[Screenshot](Screenshot.html){data-rf-standalone="keyword-reference"} ·
[String](String.html){data-rf-standalone="keyword-reference"} ·
[Telnet](Telnet.html){data-rf-standalone="keyword-reference"} ·
[XML](XML.html){data-rf-standalone="keyword-reference"}

### Spec files

Standard library spec files are hosted here as well. They contain library information
in JSON format and can be used by external tools such as editors.

[BuiltIn](BuiltIn.json){data-rf-standalone="json-spec"} ·
[Collections](Collections.json){data-rf-standalone="json-spec"} ·
[DateTime](DateTime.json){data-rf-standalone="json-spec"} ·
[Dialogs](Dialogs.json){data-rf-standalone="json-spec"} ·
[OperatingSystem](OperatingSystem.json){data-rf-standalone="json-spec"} ·
[Process](Process.json){data-rf-standalone="json-spec"} ·
[Screenshot](Screenshot.json){data-rf-standalone="json-spec"} ·
[String](String.json){data-rf-standalone="json-spec"} ·
[Telnet](Telnet.json){data-rf-standalone="json-spec"} ·
[XML](XML.json){data-rf-standalone="json-spec"}

## External libraries

Robot Framework community has provided a huge amount of libraries for different
usages such as web automation, REST APIs, databases, various GUI technologies
and even mainframes. The best place to start looking for different libraries
is [https://robotframework.org](https://robotframework.org/#resources).

## Custom libraries

You can also easily create your own libraries for your specific needs.
See [Creating test libraries](../extend/libraries.md#creating-test-libraries)
for more information.
