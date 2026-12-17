# Maintainer build notes

Use Python 3.12 and Bash to build and test the checked-in client as SDK CI does.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
./scripts/build.sh check
```

The check builds and install-tests a wheel and writes it to `dist/` with its provenance. Run `./scripts/build.sh --help` for packaging modes and version rules.
