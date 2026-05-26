#!/bin/bash
set -e

echo "🚀 Team 6 - AI Enterprise Assistant"
echo "======================================"

# Activate venv
source .venv/bin/activate
echo "✓ Virtual environment activated"

# Verify OCI config
python3 -c "
import oci
config = oci.config.from_file()
client = oci.object_storage.ObjectStorageClient(config)
ns = client.get_namespace().data
print(f'✓ OCI Connected: namespace={ns}, region={config[\"region\"]}')
"

# Run the assistant
echo ""
echo "Running Team 6 AI Assistant..."
echo "======================================"
python3 team6_ai_assistant.py

echo ""
echo "✓ Team 6 complete!"
