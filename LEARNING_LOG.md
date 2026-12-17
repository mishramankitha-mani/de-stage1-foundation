## Day 01 - December 16, 2026
- Set up Ubuntu Linux environment on Windows (WSL 2) and customized Bash prompt.
- Initialized Git repository with structured folders for scripts, SQL queries, and raw data.
- Built my first automated Linux shell script to inspect, clean, and deduplicate raw CSV records.
## Day 02 - December 17, 2026
- Organized `data/raw/`, `data/processed/`, and `databases/` folders (fixed Linux brace expansion syntax without spaces).
- Copied multi-format datasets (`.csv`, `.json`, `.gz`, `.tar`) from Windows Downloads into WSL (`/mnt/c/Users/bonami/Downloads`).
- Practiced archive handling: extracted `.tar` with `-C` and decompressed `.gz` while keeping the original archive (`gunzip -k`).
- Created my first SQLite database (`databases/chinese_tea.db`), imported `chinese-tea-dataset.csv`, and verified row counts and table schema.
