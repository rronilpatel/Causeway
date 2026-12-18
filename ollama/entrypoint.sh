#!/bin/sh

echo "==> Ollama Entrypoint"
echo "    Model to pull: ${OLLAMA_MODEL:-gemma4:e2b}"

# Inject corporate CA certificate if available
for cert_path in /certs/ca.crt /etc/containers/certs.d/docker.io/ca.crt; do
    if [ -f "$cert_path" ]; then
        echo "==> Adding CA certificate from $cert_path"
        cp "$cert_path" /etc/ssl/certs/zscaler-root.pem 2>/dev/null && \
        cat "$cert_path" >> /etc/ssl/certs/ca-certificates.crt 2>/dev/null && \
        echo "    CA certificate installed" || \
        echo "    Warning: could not install CA certificate"
        break
    fi
done

# Start Ollama server in the background
ollama serve &
OLLAMA_PID=$!

# Wait for Ollama to be ready
echo "==> Waiting for Ollama server to start..."
until ollama list > /dev/null 2>&1; do
    sleep 2
done
echo "==> Ollama server is ready"

# Pull the model if not already present
MODEL="${OLLAMA_MODEL:-gemma4:e2b}"
if ! ollama list | grep -q "^${MODEL} "; then
    echo "==> Pulling model: ${MODEL}"
    if ollama pull "${MODEL}"; then
        echo "==> Model pulled successfully"
    else
        echo "==> Warning: Model pull failed. You can pull it manually later with:"
        echo "    ollama pull ${MODEL}"
    fi
else
    echo "==> Model ${MODEL} already cached"
fi

echo "==> Ollama is ready with model: ${MODEL}"

# Wait for the Ollama server process
wait $OLLAMA_PID
