def make_srt(scenes, output):
    lines = []
    current = 0.0
    def stamp(s):
        ms = int(round(s * 1000))
        h, ms = divmod(ms, 3600000)
        m, ms = divmod(ms, 60000)
        sec, ms = divmod(ms, 1000)
        return f"{h:02}:{m:02}:{sec:02},{ms:03}"
    for i, scene in enumerate(scenes, 1):
        end = current + float(scene["duration"])
        lines += [
            str(i),
            f"{stamp(current)} --> {stamp(end)}",
            str(scene.get("subtitle") or scene["narration"]),
            ""
        ]
        current = end
    with open(output, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
