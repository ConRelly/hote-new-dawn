"""Inspect, compile and package changes against a known New Dawn map."""

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import native_script


PROFILES = {
    "normal": "56ecb040164b92f3470acdb297287cf9231401a5c3812767d2c2ce935e7fa476",
    "lab": "b1818f535555687999e3ce1df991454a464e5ad07b5eed9154a149baf3f076b8",
    "legacy": "a8b643a41aea12f03ec068e60f4c8425102e3f94971b7a8194cab5ee6492e7fc",
}

ARCHIVED_PROFILES = {
    "normal": ("764acb45a52206442d6a9cb503ccc925f053847ee3e57b4c9435aef688185790", "e315fd68752680cf03dca717e4c2060ee38f939d33ac8405aefbdb5223f182b5", "036559d0479acc603ae66bdbb4ab5ec5299a1c81b9350748a8e4c44afd6aeec0", "63260faa32854f8476b246dc0f9a2e1502a808f3e602be14a35ee7d61933126c", "1bb4ea1b1e68714f76da4dacc4423bd072b8e0a68cde26111d9e2bb30c1af66e"),
    "lab": ("9b3e42fb3b2d13d3ee015d3056a998aed72aa18e84cc2d60487b33201b295ad8", "f22a504b55d3152a4e4d52abf2eeda28c7400f4c6e61d868e603e867a7abfb7a", "dc4e4a8aea5addf82bb29f48464f1556f239655ab4fd1cfb88e6fab6c27e113a", "5ee2ac0847b240ae21e30c1b64c207a9b12b359d41ca1f3f4eabab4c65d938b7", "7a0a12950d5c2f0b8795c3bf12da1c97aeb2e120ffad17d25ddfc05960c828f4"),
    "legacy": ("b6aff6bdf6b752ba928ea70c12e9c92c9b52456d3a80a1a280977339bf9fc8bd",),
}

SCRIPT = "war3map.j"
MEMBERS = (
    SCRIPT, "war3map.w3i", "war3map.w3u", "war3map.w3a",
    "war3map.wts", "war3mapSkin.txt",
    "Units/AbilityData.slk", "Units/ItemData.slk", "Units/ItemFunc.txt", "Units/ItemStrings.txt",
)
FUNCTION_START = re.compile(rb"^[ \t]*(?:constant[ \t]+)?function[ \t]+(\w+)[ \t]+takes\b")
FUNCTION_END = re.compile(rb"^[ \t]*endfunction[ \t]*(?://.*)?$")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(profile, path):
    actual = digest(path)
    if actual not in (PROFILES[profile], *ARCHIVED_PROFILES[profile]):
        raise ValueError(
            f"{profile} input SHA-256 mismatch for {path.name}\n"
            f"Expected {PROFILES[profile]}\nGot      {actual}"
        )
    return actual


def extract(tool, archive, folder, members):
    subprocess.run([
        tool, "extract", "--flat", "--output", folder, archive,
        *(member.replace("/", "\\") for member in members),
    ], check=True)
    for member in members:
        if not (folder / Path(member).name).is_file():
            raise ValueError(f"Archive member is missing: {member}")


def trace(script, names):
    lines = script.read_bytes().splitlines()
    requested = {name.encode("utf-8") for name in names}
    starts = {}
    for index, line in enumerate(lines):
        match = FUNCTION_START.match(line)
        if match and match[1] in requested:
            if match[1] in starts:
                raise ValueError(f"Multiple declarations for {match[1].decode('ascii')}")
            starts[match[1]] = index

    for name in names:
        start = starts.get(name.encode("utf-8"))
        if start is None:
            raise ValueError(f"No exact JASS function named {name}")
        for end in range(start + 1, len(lines)):
            if FUNCTION_END.match(lines[end]):
                break
            if FUNCTION_START.match(lines[end]):
                raise ValueError(f"No endfunction after {name}")
        else:
            raise ValueError(f"No endfunction after {name}")
        print(f"{script}:{start + 1}-{end + 1}")
        print(b"\n".join(lines[start:end + 1]).decode("utf-8", errors="backslashreplace"))


def compile_script(tool, common, blizzard, script):
    report = native_script.check(script.read_bytes())
    print(f"Native comment check: {report['visible_function_count']} visible functions", flush=True)
    subprocess.run([tool, common, blizzard, script], check=True)


def parse_replacements(values):
    replacements = {}
    for item in values:
        member, separator, source = item.partition("=")
        if not separator or member not in MEMBERS or not source:
            raise ValueError(f"Use --replace MEMBER=PATH. Supported members: {', '.join(MEMBERS)}")
        if member in replacements:
            raise ValueError(f"Duplicate replacement: {member}")
        path = Path(source).resolve(strict=True)
        if not path.is_file():
            raise ValueError(f"Replacement must be a file: {path}")
        replacements[member] = path
    return replacements


def build(args):
    output = args.output.resolve()
    if output.suffix.lower() != ".w3x" or output.exists():
        raise ValueError("Use a new .w3x output filename")
    replacements = parse_replacements(args.replace)
    with tempfile.TemporaryDirectory(prefix="new-dawn-") as work:
        staging = Path(work)
        candidate = staging / output.name
        shutil.copyfile(args.map, candidate)
        for member, source in replacements.items():
            subprocess.run([
                args.mpqcli, "add", "--game", "warcraft3-map", "--overwrite",
                "--path", member.replace("/", "\\"), candidate, source,
            ], check=True)

        readback = staging / "readback"
        members = tuple(dict.fromkeys([SCRIPT, *replacements]))
        extract(args.mpqcli, candidate, readback, members)
        for member, source in replacements.items():
            if digest(source) != digest(readback / Path(member).name):
                raise ValueError(f"Archive readback differs from replacement: {member}")
        compile_script(args.pjass, args.common, args.blizzard, readback / SCRIPT)
        verify(args.profile, args.map)

        output.parent.mkdir(parents=True, exist_ok=True)
        with candidate.open("rb") as source, output.open("xb") as destination:
            try:
                shutil.copyfileobj(source, destination)
            except OSError:
                destination.close()
                output.unlink()
                raise
    print(f"{digest(output)}  {output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    for name in ("verify", "inspect", "build"):
        command = commands.add_parser(name)
        command.add_argument("profile", choices=PROFILES)
        command.add_argument("map", type=Path)
        if name != "verify":
            command.add_argument("output", type=Path)
            command.add_argument("--mpqcli", type=Path, required=True)

    builder = commands.choices["build"]
    builder.add_argument("--pjass", type=Path, required=True)
    builder.add_argument("--common", type=Path, required=True)
    builder.add_argument("--blizzard", type=Path, required=True)
    builder.add_argument("--replace", action="append", required=True, metavar="MEMBER=PATH")

    tracer = commands.add_parser("trace", help="Print exact JASS function bodies from an extracted script")
    tracer.add_argument("script", type=Path)
    tracer.add_argument("functions", metavar="FUNCTION", nargs="+")

    args = parser.parse_args()
    try:
        if args.command == "trace":
            trace(args.script, args.functions)
            return 0
        print(f"{verify(args.profile, args.map)}  {args.map}", flush=True)
        if args.command == "inspect":
            args.output.mkdir(parents=True)
            extract(args.mpqcli, args.map, args.output, MEMBERS)
        elif args.command == "build":
            build(args)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"mapdev: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
