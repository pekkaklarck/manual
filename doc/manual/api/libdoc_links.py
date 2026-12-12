"""Griffe extension: resolve Libdoc-style links in the standard libraries.

The standard library docstrings in `src/robot/libraries/` are written for
Libdoc, which renders a whole library as one document. mkdocstrings renders
every docstring, and even every docstring section, on its own, so two kinds of
links don't resolve:

- Reference links whose definition is only in the library docstring:

      Strings are always [NFC normalized][NFC].        # keyword docstring
      [NFC]: https://en.wikipedia.org/wiki/...         # library docstring

  The full form `[text][label]` makes the build warn, the shortcut form
  `[label]` is shown as plain text with brackets.

- Libdoc's internal links: `[Should Be Equal]` to a keyword, `[Example]` to a
  section of the library introduction, `[Secret]` to a type used in a keyword
  signature, and `[introduction]`, `[importing]` and `[keywords]`. They are
  shown as plain text with brackets.

The docstrings stay as they are upstream. Instead, this extension rewrites
the links in the docstrings of each library module:

- A reference link to a definition in the module or class docstrings becomes
  an inline link. These are collected per module, because BuiltIn spreads its
  keywords over mixin classes. A definition in the docstring itself wins.
  Inline links, unlike appended definitions, also work in a docstring section
  other than the definition's, for example in `Args:`.
- A link to a keyword, a section or a type becomes an autorefs
  cross-reference to the keyword's, heading's or type's anchor. Names are matched like Libdoc matches them:
  case, spaces and underscores are ignored.

Code spans and fenced code blocks are left alone.

See https://github.com/pekkaklarck/manual/issues/41, item 5.
"""

import re
from collections.abc import Callable, Iterator

import griffe
from markdown.extensions.toc import slugify

PACKAGE = "robot.libraries"

DEFINITION = re.compile(
    r"""^[ ]{0,3}\[(?P<label>[^\]]+)\]:[ \t]*
    <?(?P<url>[^\s>]+)>?
    (?:[ \t]+(?P<title>"[^"]*"|'[^']*'|\([^)]*\)))?[ \t]*$""",
    re.MULTILINE | re.VERBOSE,
)
# `[text][label]`, `[label][]` or `[label]`, but not an image, an inline link
# `[text](url)`, a definition `[label]: url` or the second part of a full one.
REFERENCE = re.compile(
    r"""(?<![!\]\\])
    \[(?P<text>[^\[\]]+)\]
    (?:\[(?P<label>[^\[\]]*)\])?
    (?![(:\[])""",
    re.VERBOSE,
)
HEADING = re.compile(r"^#{1,6}[ \t]+(?P<title>.+?)(?:[ \t]+#+)?[ \t]*$")
KEYWORD_NAME = re.compile(r"""^keyword\(\s*(?:name\s*=\s*)?(['"])(?P<name>.+?)\1""")
CODE_SPAN = re.compile(r"(`+).+?(?<!`)\1(?!`)", re.DOTALL)
FENCE = re.compile(r"^[ ]*(`{3,}|~{3,})")
# Libdoc's link targets for the parts of the library documentation.
SPECIAL_SECTIONS = ("introduction", "library introduction", "importing",
                    "library importing", "keywords")

Resolver = Callable[[str, str | None], str | None]


def normalize_label(label: str) -> str:
    """Markdown matches labels case-insensitively, with whitespace collapsed."""
    return " ".join(label.split()).casefold()


def normalize_name(name: str) -> str:
    """Libdoc matches names ignoring case, spaces and underscores."""
    return re.sub(r"[\s_]", "", name).casefold()


def collect_definitions(docstring: str) -> dict[str, str]:
    """Return `[label]: url "title"` definitions as inline link destinations."""
    definitions = {}
    for match in DEFINITION.finditer(docstring):
        title = f" {match['title']}" if match["title"] else ""
        definitions[normalize_label(match["label"])] = f"(<{match['url']}>{title})"
    return definitions


def collect_headings(docstring: str) -> list[str]:
    """Return the heading texts, without their code and emphasis markup."""
    return [re.sub(r"[`*]", "", match["title"]) for line in prose_lines(docstring)
            if (match := HEADING.match(line))]


def prose_lines(docstring: str) -> Iterator[str]:
    """Yield the lines outside fenced code blocks."""
    fence = None
    for line in docstring.splitlines():
        match = FENCE.match(line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence):
                fence = None
        elif match:
            fence = match[1]
        else:
            yield line


def rewrite(docstring: str, resolve: Resolver) -> str:
    """Rewrite the links that `resolve` knows, outside code."""
    blocks = []
    text = []
    fence = None
    for line in docstring.splitlines(keepends=True):
        match = FENCE.match(line)
        if fence:
            blocks.append(line)
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence):
                fence = None
        elif match:
            blocks.append(rewrite_text("".join(text), resolve))
            text = []
            blocks.append(line)
            fence = match[1]
        else:
            text.append(line)
    blocks.append(rewrite_text("".join(text), resolve))
    return "".join(blocks)


def rewrite_text(text: str, resolve: Resolver) -> str:
    def replace(match: re.Match) -> str:
        target = resolve(match["text"], match["label"])
        return f"[{match['text']}]{target}" if target else match[0]

    # Rewrite only the text between code spans.
    parts = []
    position = 0
    for code in CODE_SPAN.finditer(text):
        parts.append(REFERENCE.sub(replace, text[position : code.start()]))
        parts.append(code[0])
        position = code.end()
    parts.append(REFERENCE.sub(replace, text[position:]))
    return "".join(parts)


def objects(obj: griffe.Object) -> Iterator[griffe.Object]:
    """Yield `obj` and the objects defined in it, but not imported ones."""
    yield obj
    for member in obj.members.values():
        if not member.is_alias:
            yield from objects(member)


def keyword_name(function: griffe.Function | griffe.Alias) -> str:
    """Return the name set with `@keyword(name=...)` or the function name."""
    for decorator in function.decorators:
        if match := KEYWORD_NAME.match(str(decorator.value)):
            return match["name"]
    return function.name


def keyword_functions(module: griffe.Module, library: griffe.Object) -> Iterator:
    """Yield the public functions of the library and the module's other classes.

    Other classes, such as Telnet's TelnetConnection, come first, so that the
    library's own keywords win.
    """
    others = [m for m in module.classes.values()
              if not m.is_alias and m is not library and not m.name.startswith("_")]
    for owner in [*others, library]:
        # A class's members include the inherited ones, which are aliases,
        # a module's members also the imported ones.
        members = owner.all_members.values() if owner.is_class else [
            m for m in owner.members.values() if not m.is_alias]
        for function in members:
            if function.is_function and not function.name.startswith("_"):
                yield function


def type_paths(annotation: str | griffe.Expr | None) -> Iterator[str]:
    """Yield the paths of the types in an annotation, without the built-in ones."""
    if isinstance(annotation, griffe.Expr):
        for part in annotation.iterate(flat=True):
            if isinstance(part, griffe.ExprName) and "." in part.canonical_path:
                yield part.canonical_path


class Library:
    """Link targets of one library module."""

    def __init__(self, module: griffe.Module):
        self.definitions = {}
        for obj in objects(module):
            if (obj.is_module or obj.is_class) and obj.docstring:
                self.definitions |= collect_definitions(obj.docstring.value)
        library = module.members.get(module.name)
        if not (library and library.is_class):
            library = module
        # Later ones win: keywords over sections over types, like in Libdoc.
        self.targets = {}
        for function in keyword_functions(module, library):
            for parameter in function.parameters:
                for path in type_paths(parameter.annotation):
                    name = normalize_name(path.rsplit(".", 1)[1])
                    self.targets[name] = f"[{path}]"
        for name in SPECIAL_SECTIONS:
            self.targets[normalize_name(name)] = f"[{library.path}]"
        if library.docstring:
            for heading in collect_headings(library.docstring.value):
                anchor = f"{library.path}--{slugify(heading, '-')}"
                self.targets[normalize_name(heading)] = f"[{anchor}]"
        for function in keyword_functions(module, library):
            name = normalize_name(keyword_name(function))
            self.targets[name] = f"[{function.parent.path}.{function.name}]"

    def resolver(self, docstring: str) -> Resolver:
        definitions = self.definitions | collect_definitions(docstring)

        def resolve(text: str, label: str | None) -> str | None:
            label = label or text
            if target := definitions.get(normalize_label(label)):
                return target
            return self.targets.get(normalize_name(label))

        return resolve


class LibdocLinks(griffe.Extension):
    def on_package(self, *, pkg: griffe.Module, **kwargs) -> None:
        root, subpackage = PACKAGE.split(".")
        if pkg.path != root:
            return
        for module in pkg.get_member(subpackage).modules.values():
            library = Library(module)
            for obj in objects(module):
                if obj.docstring:
                    value = obj.docstring.value
                    obj.docstring.value = rewrite(value, library.resolver(value))
