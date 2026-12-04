#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
echo "فحص متطلبات الاستوديو..."
python scripts/check_system.py
echo "تشغيل استوديو الفيديو على http://127.0.0.1:8080"
exec python app/server.py
