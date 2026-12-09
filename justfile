default:
    @just --list

drive_model := '/Users/benceszabo/Library/CloudStorage/GoogleDrive-bszabo96@gmail.com/Mi unidad/DSiH/crc-screening-system-dynamics/model.drawio'
local_model := 'docs/model.drawio'
# Checksum of the Drive file at the last download or upload.
sync_state := '.model-sync'

# Copy the diagram from Google Drive, overwriting any local edits.
download-model:
    #!/usr/bin/env bash
    set -euo pipefail
    cp '{{ drive_model }}' '{{ local_model }}'
    shasum -a 256 < '{{ local_model }}' > '{{ sync_state }}'
    echo "Downloaded the diagram from Google Drive."

# Copy the diagram back to Google Drive in place (keeps its sharing); refuses if Drive changed since the last download, unless run as `just upload-model force`.
upload-model force="":
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ -n '{{ force }}' && '{{ force }}' != force ]]; then
        echo "Unknown argument '{{ force }}': use just upload-model force." >&2
        exit 1
    fi
    if [[ -z '{{ force }}' ]]; then
        if [[ ! -f '{{ sync_state }}' ]]; then
            echo "No record of the last download: run just download-model first, or just upload-model force." >&2
            exit 1
        fi
        if [[ "$(shasum -a 256 < '{{ drive_model }}')" != "$(cat '{{ sync_state }}')" ]]; then
            echo "The diagram in Google Drive changed since the last download: run just download-model and redo the local edits, or overwrite it with just upload-model force." >&2
            exit 1
        fi
    fi
    cp '{{ local_model }}' '{{ drive_model }}'
    shasum -a 256 < '{{ local_model }}' > '{{ sync_state }}'
    echo "Uploaded the diagram to Google Drive."

check:
    uv run ruff check --fix
    uv run ty check

translate:
    cp models/model.mdl src/crc_screening/gen/model.mdl
    uv run python -c "import pysd; pysd.read_vensim('src/crc_screening/gen/model.mdl')"
    rm src/crc_screening/gen/model.mdl

diagram-to-mdl:
    claude "/drawio-to-mdl"

figure:
    uv run mdl-figure

test:
    uv run pytest

mismatches:
    uv run mdl-figure --check
