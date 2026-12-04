import json
import re

def make_project(topic, duration=60, style="documentary"):
    duration = max(15, min(int(duration), 180))
    count = max(3, duration // 10)
    title = topic.strip()[:100] or "قصة جديدة"
    hook = f"هل تساءلت يوماً عن {title}؟"
    scenes = []
    for i in range(count):
        seconds = duration / count
        scenes.append({
            "number": i + 1,
            "duration": seconds,
            "narration": (
                hook if i == 0 else
                f"في هذا الجزء نستكشف {title}، "
                f"ونتعرف على جانب مهم من الموضوع."
            ),
            "visual": title,
            "style": style,
            "caption": title
        })
    return {
        "title": title,
        "duration": duration,
        "style": style,
        "language": "ar",
        "hook": hook,
        "scenes": scenes
    }
