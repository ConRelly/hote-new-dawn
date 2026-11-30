"""A narrow guard for Warcraft's LF-terminated // comments, not a JASS compiler.

Pjass treats bare CR as a comment terminator; the 2.0.4 game log demonstrates
that native compilation can swallow code past CR until LF. Never normalize the
preserved input to hide this difference: inspect the final delivered bytes.
"""
import re

FUNCTION = re.compile(rb'(?<![^\r\n])function (\w+) takes')


def inspect(raw):
    visible = bytearray(raw)
    bad = []
    i = 0
    state = None
    while i < len(raw):
        char = raw[i]
        if state is not None:
            if char not in (10, 13):
                visible[i] = 32
            if char == 92 and i+1 < len(raw):
                if raw[i+1] not in (10, 13):
                    visible[i+1] = 32
                i += 2
                continue
            if char == state:
                state = None
            i += 1
            continue
        if char in (34, 39):
            state = char
            visible[i] = 32
            i += 1
            continue
        if raw[i:i+2] == b'//':
            end = raw.find(b'\n', i)
            if end < 0:
                end = len(raw)
            span = raw[i:end]
            # CR immediately preceding LF is ordinary CRLF. Any earlier CR is
            # unsafe because code may follow it while the native comment stays open.
            body = span[:-1] if span.endswith(b'\r') and end < len(raw) else span
            if b'\r' in body:
                bad.append({'offset': i, 'sample': span[:180].decode('utf-8', errors='replace')})
            for pos in range(i, end):
                if raw[pos] not in (10, 13):
                    visible[pos] = 32
            i = end
            continue
        i += 1
    declared = {m.group(1).decode('ascii') for m in FUNCTION.finditer(raw)}
    native_visible = {m.group(1).decode('ascii') for m in FUNCTION.finditer(visible)}
    return {'unsafe_comments': bad, 'declared_function_count': len(declared),
            'visible_function_count': len(native_visible),
            'hidden_function_names': sorted(declared-native_visible),
            'unterminated_literal': state is not None}


def check(raw):
    report = inspect(raw)
    if report['unsafe_comments'] or report['hidden_function_names'] or report['unterminated_literal']:
        raise ValueError('Unsafe native comment/literal boundary: ' + str(report)[:800])
    return report
