#!/bin/bash
set -e

echo "BUILD START"
if command -v uv >/dev/null 2>&1; then
  uv venv /tmp/build_venv
  uv pip install --python /tmp/build_venv/bin/python -r requirements.txt
  /tmp/build_venv/bin/python manage.py collectstatic --noinput --clear
else
  python3 -m pip install --break-system-packages -r requirements.txt
  python3 manage.py collectstatic --noinput --clear
fi
echo "BUILD END"
