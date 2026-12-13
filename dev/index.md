# Robot Framework Manual

Robot Framework is an open source automation framework for software testing, robotic process automation (RPA), and other automation tasks. Its readable syntax supports keyword-driven and data-driven approaches, as well as behavior-driven development (BDD). You can extend Robot Framework with libraries and use tools to support your automation.

This Manual is the **technical reference** for installing, using, and extending Robot Framework. It covers the framework itself and the standard libraries distributed with it. External libraries and tools have their own documentation.

Robot Framework automation is organized into test cases or tasks. This example shows a simple task:

```robotframework
*** Tasks ***
Create the monthly report
    Collect report data
    Generate report    format=PDF
    Send report    recipient=finance@example.com
```

The task name and keywords describe the workflow. Named arguments such as `format=PDF` add details while keeping the workflow readable. Keywords can come from standard or external libraries, or you can create user keywords for your project.

## What the Manual covers

- **Install Robot Framework:** Set up Python, [install Robot Framework](https://pekkaklarck.github.io/manual/dev/install/index.md), and verify the installation. We recommend using a virtual environment to keep project dependencies isolated.
- **Write and run automation:** [Syntax](https://pekkaklarck.github.io/manual/dev/syntax/index.md) explains how to structure automation files and use variables, keywords, and control structures. [Execution](https://pekkaklarck.github.io/manual/dev/execution/index.md) covers running and configuring automation and working with result files such as logs and reports.
- **Use standard libraries:** [Libraries](https://pekkaklarck.github.io/manual/dev/libraries/index.md) provides reference documentation for the standard libraries distributed with Robot Framework.
- **Create extensions:** [Extend](https://pekkaklarck.github.io/manual/dev/extend/index.md) explains how to create libraries and use extension interfaces such as listeners and parsers. Use the Python [API reference](https://pekkaklarck.github.io/manual/dev/api/index.html) when working with Robot Framework programmatically.
- **Find settings and terminology:** The [Appendix](https://pekkaklarck.github.io/manual/dev/appendix/index.md) provides reference information on settings, command-line options, and other technical details. The [Glossary](https://pekkaklarck.github.io/manual/dev/glossary/index.md) explains commonly used terms.

## Guides and examples

The community-maintained [Robot Framework Guides](https://docs.robotframework.org/docs) offer tutorials and step-by-step examples that show you how to organize a project, automate web applications, and test APIs.

You can also find guidance on [using AI with Robot Framework](https://robotframework.org/ai/), including how to configure AI agents to work with the libraries and keywords available in your project.

## External libraries and tools

The Robot Framework ecosystem includes libraries and tools developed and maintained separately from the framework. *Libraries* provide keywords for working with browsers, APIs, databases, and other technologies. *Tools* help you write, run, and maintain your automation.

You can find an overview of available external libraries and tools on the [Robot Framework website](https://robotframework.org/#resources). For a broader collection that also includes integrations, examples, and learning resources, see the community-maintained [Awesome Robot Framework](https://github.com/MarketSquare/awesome-robotframework) list.

## Community and contributions

The Robot Framework community brings together people who use, develop, and maintain the framework. You can ask questions, share your experience, or contribute to the project.

- [Community forum](https://forum.robotframework.org/): Ask questions, find previous answers, and take part in longer discussions.
- [Slack](https://slack.robotframework.org/): Chat with other community members in real time.
- [GitHub](https://github.com/robotframework): Follow development, report bugs, suggest improvements, and contribute documentation or code.

## Robot Framework Foundation

Robot Framework is open source software released under the Apache License 2.0.

The [Robot Framework Foundation](https://robotframework.org/foundation/) is a nonprofit association that stewards the project and funds its development, maintenance, and infrastructure. It also supports the wider ecosystem and community activities.

## Reporting security issues

If you discover a potential security issue, **do not** disclose it through a public issue or community channel.

For independently maintained libraries and tools, contact the maintainers of the affected project privately.

For Robot Framework or another Foundation-managed project, report the issue confidentially to [security@robotframework.org](mailto:security@robotframework.org).
