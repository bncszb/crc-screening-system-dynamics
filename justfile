default:
    @just --list

sync-model:
    cp '/Users/benceszabo/Library/CloudStorage/GoogleDrive-bszabo96@gmail.com/Mi unidad/DSiH/crc-screening-system-dynamics/model.drawio' 'docs/model.drawio'

check:
    uv run ruff check --fix
    uv run ty check
