default:
    @just --list

sync-model:
    cp '/Users/benceszabo/Library/CloudStorage/GoogleDrive-bszabo96@gmail.com/Mi unidad/DSiH/crc-screening-system-dynamics/model.drawio' 'docs/model.drawio'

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
