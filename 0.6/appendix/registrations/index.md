# Registrations

This appendix lists file extensions, media types, and so on, that are associated with Robot Framework.

## Suite file extensions

[Suite files](https://pekkaklarck.github.io/manual/0.6/syntax/suites/index.md#suite-files) with the following extensions are parsed automatically:

- **`.robot`**

  Suite file using the [plain text data format](https://pekkaklarck.github.io/manual/0.6/syntax/data/index.md#plain-text-data-format).

- **`.robot.rst`**

  Suite file using the [reStructuredText data format](https://pekkaklarck.github.io/manual/0.6/syntax/data/index.md#restructuredtext-data-format).

- **`.robot.md`**

  Suite file using the [Markdown data format](https://pekkaklarck.github.io/manual/0.6/syntax/data/index.md#markdown-data-format).

- **`.rbt`**

  Suite file using the [JSON data format](https://pekkaklarck.github.io/manual/0.6/syntax/data/index.md#json-data-format).

Using other extensions is possible, but it requires [separate configuration](https://pekkaklarck.github.io/manual/0.6/execution/configuration/index.md#selecting-files-to-parse).

## Resource file extensions

[Resource files](https://pekkaklarck.github.io/manual/0.6/syntax/resource_files/index.md#resource-files) can use the following extensions:

- **`.resource`**

  Recommended when using the plain text format.

- **`.robot`, `.txt` and `.tsv`**

  Supported with the plain text format for backwards compatibility reasons. `.resource` is recommended and may be mandated in the future.

- **`.rst` and `.rest`**

  Resource file using the [reStructuredText format](https://pekkaklarck.github.io/manual/0.6/syntax/resource_files/index.md#resource-files-using-restructuredtext-format).

- **`.md` and `.markdown`**

  Resource file using the [Markdown format](https://pekkaklarck.github.io/manual/0.6/syntax/resource_files/index.md#resource-files-using-markdown-format).

- **`.rsrc` and `.json`**

  Resource file using the [JSON format](https://pekkaklarck.github.io/manual/0.6/syntax/resource_files/index.md#resource-files-using-json-format).

## Media type

The media type to use with Robot Framework data is `text/robotframework`.

## Remote server port

The default [remote server](https://pekkaklarck.github.io/manual/0.6/extend/remote/index.md#remote-library-interface) port is 8270. The port has been [registered by IANA](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=8270).
