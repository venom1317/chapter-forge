"""Build contiguous FFmpeg chapters from a timestamp list."""
import re


def analyze(text):
    duration, *lines = text.strip().splitlines()
    duration = int(duration)
    chapters = []
    for line in lines:
        time, title = line.split(maxsplit=1)
        if not re.fullmatch(r"(?:\d+:[0-5]\d|\d+):[0-5]\d", time):
            raise ValueError(f"Invalid time {time}")
        start = 0
        for part in time.split(":"):
            start = start * 60 + int(part)
        if start >= duration or (chapters and start <= chapters[-1][0]):
            raise ValueError("Starts must increase and precede the end")
        chapters.append((start, re.sub(r"([\\;#=])", r"\\\1", title)))
    if not chapters or chapters[0][0]:
        raise ValueError("Start at zero")
    output = [";FFMETADATA1"]
    for (start, title), (end, _) in zip(chapters, chapters[1:] + [(duration, "")]):
        output.extend(["[CHAPTER]", "TIMEBASE=1/1", f"START={start}",
                       f"END={end}", f"title={title}"])
    return dict(ffmetadata="\n".join(output) + "\n")

    
if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 input")
    args = parser.parse_args()
    try:
        report = analyze(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, ArithmeticError, KeyError, TypeError) as error:
        parser.error(str(error))
