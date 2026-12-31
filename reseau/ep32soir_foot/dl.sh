export SSL_CERT_FILE=$HOME/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=$HOME/.ccr/ca-bundle.crt
until /tmp/qwv/bin/python -c "import huggingface_hub,qwen_tts" 2>/dev/null; do sleep 10; done
for i in $(seq 1 30); do /tmp/qwv/bin/python -c "
from huggingface_hub import snapshot_download as s
print(s('Qwen/Qwen3-TTS-12Hz-1.7B-Base'))
from faster_whisper import WhisperModel; WhisperModel('small',device='cpu',compute_type='int8'); print('whisper ok')
" > /tmp/w/dl.log 2>&1 && break; sleep 20; done; echo DONE >> /tmp/w/dl.log
