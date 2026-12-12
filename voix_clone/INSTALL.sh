#!/bin/bash
# Installe les 2 moteurs de voix (≈3-5 min). Usage : bash INSTALL.sh   (crée /tmp/qwv et /tmp/cbv)
export SSL_CERT_FILE=${SSL_CERT_FILE:-$HOME/.ccr/ca-bundle.crt} REQUESTS_CA_BUNDLE=${REQUESTS_CA_BUNDLE:-$HOME/.ccr/ca-bundle.crt}
command -v uv >/dev/null || pip install -q uv
[ -x /tmp/qwv/bin/python ] || { uv venv -q -p 3.12 /tmp/qwv && VIRTUAL_ENV=/tmp/qwv uv pip install -q qwen-tts soundfile faster-whisper scipy; }
[ -x /tmp/cbv/bin/python ] || { uv venv -q -p 3.11 /tmp/cbv && VIRTUAL_ENV=/tmp/cbv uv pip install -q chatterbox-tts "setuptools<81" soundfile faster-whisper scipy; }
/tmp/qwv/bin/python -c "import qwen_tts" && /tmp/cbv/bin/python -c "import chatterbox" && echo "INSTALL OK"
