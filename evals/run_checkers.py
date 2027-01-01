#!/usr/bin/env python3
"""Run every checker on its defective and clean fixture and compare exit codes with case.json. No model is driven.
A case whose dependency is missing (Playwright, Blender) is skipped and says so. Exit 1 on any mismatch.

Usage: python evals/run_checkers.py   (BLENDER=path overrides the Blender lookup)
"""
import argparse
import functools
import http.server
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import threading

EVALS = pathlib.Path(__file__).resolve().parent
REPO = EVALS.parent
BLENDER = 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def blender():
    return os.environ.get('BLENDER') or (BLENDER if pathlib.Path(BLENDER).is_file() else shutil.which('blender'))


def missing(requirement):
    if requirement == 'blender':
        return None if blender() else 'Blender not found'
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            p.chromium.launch().close()
    except Exception as e:
        return f'Playwright unavailable ({str(e).splitlines()[0][:100]})'
    return None


def run(case, fixture):
    """(exit code, output) of the case's checker on one fixture folder."""
    with tempfile.TemporaryDirectory() as tmp:
        for script in case.get('copy', []):
            shutil.copy(REPO / script, tmp)
        server = None
        if case.get('serve'):
            server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(fixture)))
            threading.Thread(target=server.serve_forever, daemon=True).start()
        values = {'repo': REPO.as_posix(), 'fixture': fixture.as_posix(), 'tmp': pathlib.Path(tmp).as_posix(),
                  'url': f'http://127.0.0.1:{server.server_port}/' if server else '', 'blender': blender() or ''}
        try:
            for command in filter(None, (case.get('setup'), case['command'])):
                command = [part.format(**values) for part in command]
                if command[0] == 'python':
                    command[0] = sys.executable
                done = subprocess.run(command, capture_output=True, encoding='utf-8', errors='replace', timeout=300,
                                      env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
                output = done.stdout + done.stderr
                if done.returncode and command[-1].endswith('.blend'):
                    return None, output  # the setup step failed, not the checker
            return done.returncode, output
        finally:
            if server:
                server.shutdown()
                server.server_close()


def main():
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.dont_write_bytecode = True
    failed = skipped = ran = 0
    for path in sorted(EVALS.glob('*/case.json')):
        case, skill = json.loads(path.read_text(encoding='utf-8')), path.parent.name
        reason = next(filter(None, map(missing, case.get('requires', []))), None)
        if reason:
            skipped += 1
            print(f'SKIP {skill}: {reason}')
            continue
        for kind, expected in case['expected_exit'].items():
            code, output = run(case, path.parent / kind)
            # the defective fixture must fail for the seeded reason, not for any reason
            good = code == expected and (kind != 'defective' or case['expect_in_output'] in output)
            ran += 1
            failed += not good
            print(f'{"PASS" if good else "FAIL"} {skill} {kind}: exit {code}, expected {expected}')
            if not good:
                print(output[-3000:])
    print(f'{ran} runs, {failed} failed, {skipped} cases skipped')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
