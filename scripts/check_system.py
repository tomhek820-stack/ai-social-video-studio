"""Check local requirements and available resources without network access."""
import importlib.util
import json
import os
import shutil
import sys

def main():
    required={"flask":"flask","Pillow":"PIL","arabic-reshaper":"arabic_reshaper","python-bidi":"bidi"}
    modules={name:importlib.util.find_spec(module) is not None for name,module in required.items()}
    binaries={name:shutil.which(name) for name in ("ffmpeg","ffprobe")}
    disk=shutil.disk_usage(os.path.dirname(os.path.dirname(__file__)))
    ram=None
    try:
        with open("/proc/meminfo",encoding="ascii") as stream:
            for line in stream:
                if line.startswith("MemAvailable:"):
                    ram=int(line.split()[1])//1024
                    break
    except (OSError,ValueError): pass
    result={"python":sys.version.split()[0],"modules":modules,"binaries":binaries,
            "storage_free_mb":disk.free//(1024*1024),"ram_available_mb":ram,
            "low_memory":ram is not None and ram<512}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    ok=all(modules.values()) and all(binaries.values()) and disk.free>=256*1024*1024
    return 0 if ok else 1

if __name__=="__main__":
    raise SystemExit(main())
