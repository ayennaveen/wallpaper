#!/usr/bin/env python3
"""
Convert GLB model to base64 embedded JavaScript
"""
import base64
from pathlib import Path

# Read the GLB file
glb_path = Path(__file__).parent / "model.glb"
output_path = Path(__file__).parent / "model.js"

with open(glb_path, "rb") as f:
    glb_data = f.read()

# Convert to base64
b64_data = base64.b64encode(glb_data).decode('utf-8')

# Create JavaScript file with embedded model
js_content = f"""// Auto-generated GLB model as base64
// Created from model.glb

export const modelBase64 = "{b64_data}";

export function createModelDataUrl() {{
    return "data:application/octet-stream;base64," + modelBase64;
}}

export async function loadModelAsArrayBuffer() {{
    const response = await fetch(createModelDataUrl());
    return await response.arrayBuffer();
}}
"""

# Write the JavaScript file
with open(output_path, "w") as f:
    f.write(js_content)

print(f"✓ Converted GLB to JavaScript")
print(f"✓ Output: {output_path}")
print(f"✓ Model size: {len(glb_data)} bytes")
print(f"✓ Base64 size: {len(b64_data)} bytes")
print(f"\nYou can now import and use in your code:")
print(f"  import {{ createModelDataUrl }} from './model.js';")
print(f"  loader.load(createModelDataUrl(), ...)")
