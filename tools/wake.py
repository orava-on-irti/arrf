#!/usr/bin/env python3
"""Wait until a time has come or a file has changed, then say why and end.

    python wake.py 20m "The owner was asked what this is for. No answer: go on alone."
    python wake.py 14:30 "The long run should be over. Read its log." --watch result.json
    python wake.py "2026-12-27 08:00" "The date that the owner named has come."

The first argument is a length of time (90s, 20m, 2h, 1h30m), a time of day,
which is the next one to come, or a date with a time. The second is a note to
the session that starts the wait. Each file after --watch ends the wait early
when its contents change, when it appears or when it goes. So a log that grows
all the time ends it at once: watch a file that the run writes last.

Start it as a background command of the harness. In a harness that gives the
session a turn when such a command ends, that turn is the wake-up. A wait of
a few seconds shows whether yours does.

Where it does not, name after --then a command that puts a message into the
session. It gets the wake-up as its last argument, in one line. In Codex:

    python wake.py 20m "<note>" --then codex queue --thread <the session's id> --message

It writes no file, and starts no program but that one. It ends with 0, with 1
where that command failed, and with 2 where the time or a file cannot be read.
"""
import argparse
import datetime
import os
import re
import shutil
import subprocess
import sys
import time

LOOK = 2  # seconds between two looks at the clock and the files


def until(text, now):
    """Return the moment that the text names, seen from now."""
    text = text.strip()
    length = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?", text)
    if length and text:
        hours, minutes, seconds = (int(part or 0) for part in length.groups())
        moment = now + datetime.timedelta(hours=hours, minutes=minutes, seconds=seconds)
    elif re.fullmatch(r"\d{1,2}:\d{2}", text):
        moment = datetime.datetime.combine(now.date(), datetime.datetime.strptime(text, "%H:%M").time())
        if moment <= now:
            moment += datetime.timedelta(days=1)
    else:
        moment = datetime.datetime.strptime(text.replace("T", " "), "%Y-%m-%d %H:%M")
    if moment <= now:
        raise ValueError("that time is over")
    return moment


def contents(path):
    """Return what the file holds, or None where there is none."""
    try:
        with open(path, "rb") as f:
            return f.read()
    except FileNotFoundError:
        return None


def wait(moment, files, clock=datetime.datetime.now, sleep=time.sleep):
    """Wait, and return the reason that ended it."""
    before = {path: contents(path) for path in files}
    while True:
        for path in files:
            try:
                now = contents(path)
            except OSError:  # another program holds it just now
                continue
            if now != before[path]:
                return "%s %s" % (path, "is gone" if now is None else "is there now" if before[path] is None else "has changed")
        left = (moment - clock()).total_seconds()
        if left <= 0:
            late = int(-left // 60)
            return "the time has come" + (", %d minutes late, since the machine slept" % late if late else "")
        sleep(min(LOOK, left))


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    say = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    say.add_argument("time")
    say.add_argument("note")
    say.add_argument("--watch", nargs="+", default=[], metavar="FILE")
    say.add_argument("--then", nargs=argparse.REMAINDER, default=[], metavar="COMMAND")
    told = say.parse_args(argv)
    now = datetime.datetime.now()
    program = shutil.which(told.then[0]) if told.then else None
    if told.then and not program:
        say.error("no program %s is found" % told.then[0])
    try:
        moment = until(told.time, now)
    except (ValueError, OverflowError) as error:
        say.error("cannot wait until %r: %s" % (told.time, error))
    shown = []
    for path in told.watch:
        if os.path.isdir(path):
            say.error("%s is a folder, and only a file can be watched" % path)
        try:
            there = contents(path) is not None
        except (OSError, ValueError) as error:
            say.error("cannot read %s: %s" % (path, error))
        shown.append(path if there else path + " (not there now)")
    print("Waiting until %s%s." % (moment.strftime("%Y-%m-%d %H:%M:%S"),
                                   ", or until one of these changes: " + ", ".join(shown) if shown else ""), flush=True)
    try:
        reason = wait(moment, told.watch)
    except KeyboardInterrupt:
        print("The wait was stopped.")
        return 0
    lines = ["WAKE-UP at %s: %s." % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), reason),
             "The session wrote this note to itself at %s. It is not the owner's word:" % now.strftime("%Y-%m-%d %H:%M"),
             told.note]
    print("\n".join(lines), flush=True)
    if program:
        line = " ".join(" ".join(lines).split())
        if program.lower().endswith((".cmd", ".bat")):  # Windows would read what follows a quote mark as a command
            line = line.replace('"', "'").replace("%", " percent")
        ended = subprocess.run([program] + told.then[1:] + [line]).returncode
        if ended:
            print("%s ended with %d, so the note may not have reached the session." % (told.then[0], ended))
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
