import copy
import json
from importlib import resources

import quickjs

from radar.marmoset.exceptions import SchemaError

with (
    resources.files(__package__)
    .joinpath("schema.json")
    .open("r", encoding="utf-8") as f
):
    SCHEMA = json.load(f)

# Form JavaScript is editable in the admin app, so cap what a script can use.
JS_TIME_LIMIT = 1  # seconds of CPU time
JS_MEMORY_LIMIT = 32 * 1024 * 1024  # bytes


def _json_default(value):
    # Parsed form data can hold dates and datetimes; send them as ISO strings.
    if hasattr(value, "isoformat"):
        return value.isoformat()

    return str(value)


class BaseRegistry:
    def __init__(self):
        self.schema = copy.deepcopy(SCHEMA)

        self.parsers = {}
        self.formatters = {}

        self.seen_defaults = set()
        self.defaults = {}

        self.required = {}
        self.visible = {}

        self.seen_validators = set()
        self.validators = {}

        self.formula = {}

        self.helpers = []

    def _get_property(self, name, index=0):
        return self.schema["properties"]["fields"]["items"]["oneOf"][index][
            "properties"
        ][name]

    def add_type(self, type, parser, formatter):
        self.parsers[type] = parser
        self.formatters[type] = formatter

    def get_parser(self, type):
        try:
            return self.parsers[type]
        except KeyError:
            raise SchemaError()

    def get_formatter(self, type):
        try:
            return self.formatters[type]
        except KeyError:
            raise SchemaError()

    def add_default(self, name, f, type=None):
        if name not in self.seen_defaults:
            schema = f.get_schema()
            p = self._get_property("default")
            schemas = p["oneOf"]
            schemas.append(schema)
            self.seen_defaults.add(name)

        self.defaults.setdefault(type, {})[name] = f

    def get_default(self, type, name):
        try:
            return self.defaults[type][name]
        except KeyError:
            try:
                return self.defaults[None][name]
            except KeyError:
                raise SchemaError()

    def add_required(self, name, f):
        if name not in self.required:
            schema = f.get_schema()
            p = self._get_property("required")
            schemas = p["oneOf"]
            schemas.append(schema)

        self.required[name] = f

    def get_required(self, name):
        try:
            return self.required[name]
        except KeyError:
            raise SchemaError()

    def add_visible(self, name, f):
        if name not in self.visible:
            schema = f.get_schema()

            for index in (0, 1):
                p = self._get_property("visible", index=index)
                schemas = p["oneOf"]
                schemas.append(schema)

        self.visible[name] = f

    def get_visible(self, name):
        try:
            return self.visible[name]
        except KeyError:
            raise SchemaError()

    def add_validator(self, name, f, type=None):
        if name not in self.seen_validators:
            p = self._get_property("validators")
            schema = f.get_schema()
            schemas = p["items"]["oneOf"]
            schemas.append(schema)
            self.seen_validators.add(name)

        self.validators.setdefault(type, {})[name] = f

    def get_validator(self, type, name):
        try:
            return self.validators[type][name]
        except KeyError:
            try:
                return self.validators[None][name]
            except KeyError:
                raise SchemaError()

    def add_formula(self, name, f):
        if name not in self.formula:
            schema = f.get_schema()
            p = self._get_property("formula", index=1)
            schemas = p["oneOf"]
            schemas.append(schema)

        self.formula[name] = f

    def get_formula(self, name):
        try:
            return self.formula[name]
        except KeyError:
            raise SchemaError()

    def add_js(self, code):
        self.helpers.append(code)

    def get_js_context(self):
        context = quickjs.Context()
        context.set_time_limit(JS_TIME_LIMIT)
        context.set_memory_limit(JS_MEMORY_LIMIT)

        for helper in self.helpers:
            if isinstance(helper, bytes):
                helper = helper.decode("utf-8")

            context.eval(helper)

        return context

    def get_js_function(self, body):
        """Compile a JavaScript function body into a Python callable(form, path).

        quickjs only passes primitives across, so arguments go in as JSON and
        object results come back as JSON.
        """
        context = self.get_js_context()
        # The newline stops a trailing // comment in the body hiding the brace.
        f = context.eval("(function (form, path) {\n" + body + "\n})")

        def call(form, path):
            result = f(
                context.parse_json(json.dumps(form, default=_json_default)),
                context.parse_json(json.dumps(path)),
            )

            if isinstance(result, quickjs.Object):
                return json.loads(result.json())

            return result

        return call
