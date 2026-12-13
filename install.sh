#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { echo "Instala ffmpeg antes de continuar." >&2; exit 1; }
id=com.markopejic.downloader
data="${XDG_DATA_HOME:-$HOME/.local/share}"
dir="$data/$id"
mkdir -p "$data/applications"
python3 -m venv "$dir/venv"
"$dir/venv/bin/python" -m pip install 'PySide6-Essentials==6.11.3' .
install -m644 src/media_downloader/assets/icon.png "$dir/icon.png"
cat > "$dir/run" <<'RUN'
#!/bin/sh
base=$(dirname "$0")
export PATH="$base/venv/bin:$PATH"
exec "$base/venv/bin/media-downloader" "$@"
RUN
chmod 755 "$dir/run"
while IFS= read -r line || [[ -n "$line" ]]; do
    case "$line" in
        Icon=*) printf 'Icon=%s/icon.png\n' "$dir" ;;
        Exec=*) printf 'Exec="%s/run"\n' "$dir" ;;
        *) printf '%s\n' "$line" ;;
    esac
done < "resources/linux/$id.desktop" > "$data/applications/$id.desktop"
