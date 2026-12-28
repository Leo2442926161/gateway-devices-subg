"""Validate sample definitions and generate a C++17 registry and replay test."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = "subg"
UNITS = {"temperature": ("centi_celsius", -27315, 32767), "humidity": ("centi_percent", 0, 10000)}


def _validate(path: Path) -> tuple[str, list, dict]:
    name = path.parent.name + "." + path.stem
    if path.suffix != ".cpp" or not re.fullmatch(r"[a-z][a-z0-9_]{0,39}\.[a-z][a-z0-9_]{0,39}", name):
        raise ValueError("Invalid sample path")
    lines = path.read_text(encoding="ascii").splitlines()
    match = re.fullmatch(r'// @value (\w+) "([A-Za-z][A-Za-z0-9 -]{0,63})" (\w+)', lines[0] if lines else "")
    if not match or match[1] not in UNITS or match[3] != UNITS[match[1]][0]:
        raise ValueError(f"Expected one typed value for {name}")
    cap, label, _ = match.groups()
    _, low, high = UNITS[cap]
    field = dict(key=cap, label=label, widget="value", access="read", hasState=True, canGet=False,
                 canSet=False, canInvoke=False, reportDivisor=100, unit="Celsius" if cap == "temperature" else "%")
    cases = []
    for line in lines[1:]:
        if not line.lstrip().startswith("// @"):
            continue
        case = re.fullmatch(r'// @case "((?:[0-9a-fA-F]{2}){0,1024})" (null|-?[0-9]{1,6})', line)
        if not case:
            raise ValueError(f"Invalid declaration in {name}")
        cases.append(dict(hex=case[1], expected=None if case[2] == "null" else int(case[2])))
    seen = set()
    outcomes = set()
    for case in cases:
        if set(case) != {"hex", "expected"} or not re.fullmatch(r"(?:[a-fA-F0-9]{2}){0,1024}", case["hex"]):
            raise ValueError(f"Invalid case in {name}")
        frame = bytes.fromhex(case["hex"])
        value = case["expected"]
        if frame in seen or (value is not None and (not frame or type(value) is not int or not low <= value <= high)):
            raise ValueError(f"Duplicate frame or invalid expectation in {name}")
        seen.add(frame)
        outcomes.add(value is None)
    if len(outcomes) != 2 or b"" not in seen or len(seen) < 3:
        raise ValueError(f"Include a reading, empty frame and nonempty rejection in {name}")
    return name, cases, field


def _generate(output: Path, selected: str | None) -> None:
    registry = ['#include "DeviceSamples.h"']
    calls = []
    tests = ['#include "DeviceSamples.h"', 'int main()', '{']
    sources = []
    display = dict(schema=1, fields=[], profiles={})
    for folder in sorted((ROOT / "devices").glob("*/*")):
        name, cases, field = _validate(folder)
        if selected and name != selected:
            continue
        ns = name.replace(".", "::")
        sources.append(folder.relative_to(ROOT).as_posix())
        if field not in display["fields"]:
            display["fields"].append(field)
        display["profiles"][name] = [display["fields"].index(field)]
        registry.append(f'namespace subg_samples::{ns} {{ std::optional<int32_t> Decode(std::string_view); }}')
        calls.append(f'    if (id == "{name}")\n    {{\n        return ::subg_samples::{ns}::Decode(frame);\n    }}')
        for case in cases:
            frame = bytes.fromhex(case["hex"])
            literal = ''.join(f'\\x{b:02x}' for b in frame)
            value = case["expected"]
            expected = 'std::nullopt' if value is None else str(value)
            tests.append(f'    if (subg_samples::Decode("{name}", std::string_view("{literal}", {len(frame)})) != {expected})'
                         '\n    {\n        return 1;\n    }')
    if not sources:
        raise ValueError("No matching samples")
    registry.extend(['std::optional<int32_t> subg_samples::Decode(std::string_view id, std::string_view frame)',
                     '{', *calls, '    return std::nullopt;', '}'])
    tests.extend(['    return subg_samples::Decode("", "").has_value();', '}'])
    output.mkdir(parents=True, exist_ok=True)
    (output / "Display.json").write_text(json.dumps(display, indent=2) + "\n", encoding="ascii")
    for filename, lines in [('Registry.cpp', registry), ('Replay.cpp', tests), ('sources.txt', sources)]:
        (output / filename).write_text('\n'.join(lines) + '\n')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--only")
    args = parser.parse_args()
    _generate(args.output, args.only)
