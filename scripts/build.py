name: "🔍 Listen-Prüfung"

on:
  push:
    branches:
      - main
    paths:
      - 'blocklists/*.txt'
      - 'Whitelists/*.txt'

  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest

    steps:
      - name: 🛰️ Repository auschecken
        uses: actions/checkout@v7
        with:
          ref: main

      - name: 🐍 Python einrichten
        uses: actions/setup-python@v7
        with:
          python-version: '3.12'

      - name: 🔎 Blocklisten und Whitelist prüfen
        run: |
          python - <<'EOF'
          import glob
          import os

          blocklists = sorted(glob.glob("blocklists/techrzn_*.txt"))
          if not blocklists:
              raise SystemExit("❌ Keine Blocklisten unter blocklists/techrzn_*.txt gefunden!")

          for path in blocklists:
              with open(path, "r", encoding="utf-8", errors="replace") as f:
                  entries = [
                      line.strip()
                      for line in f
                      if line.strip().startswith("||") and line.strip().endswith("^")
                  ]
              print(f"{path}: {len(entries)} Einträge")
              if len(entries) == 0:
                  raise SystemExit(f"❌ Liste ist leer: {path}")
              if len(entries) > 1_200_000:
                  raise SystemExit(f"❌ Limit (1.200.000) überschritten in {path}: {len(entries)}")

          wl_path = "blocklists/techrzn_whitelist.txt"
          if os.path.exists(wl_path):
              with open(wl_path, "r", encoding="utf-8", errors="replace") as f:
                  wl_entries = [
                      line.strip()
                      for line in f
                      if line.strip().startswith("||") and line.strip().endswith("^")
                  ]
              print(f"{wl_path}: {len(wl_entries)} Einträge")
              if len(wl_entries) == 0:
                  raise SystemExit(f"❌ Whitelist ist leer: {wl_path}")
          else:
              raise SystemExit(f"❌ Whitelist fehlt: {wl_path}")
          EOF
