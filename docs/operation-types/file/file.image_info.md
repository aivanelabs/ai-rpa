---
{
  "schemaVersion": 1,
  "operationType": "file.image_info",
  "executorClass": "aivane.file.executor.FileImageInfoExecutor",
  "displayName": "Check image file",
  "description": "Inspect a JPEG or PNG file locally. Return encoded dimensions, byte size, format and SHA-256. Optionally require a format and minimum resolution.",
  "category": "file",
  "platforms": ["core"],
  "parameters": [
    {"name":"filePath","type":"string","required":true,"description":"Path to a regular JPEG or PNG file."},
    {"name":"expectedFormat","type":"string","enumValues":["jpeg","png"],"description":"Fail if the actual format differs. Omit to accept either format."},
    {"name":"minWidth","type":"integer","default":1,"description":"Minimum encoded width in pixels, at least one."},
    {"name":"minHeight","type":"integer","default":1,"description":"Minimum encoded height in pixels, at least one."},
    {"name":"variableName","type":"string","required":true,"variableBinding":"NAME","description":"Result map containing width, height, format (jpeg or png), size in bytes and sha256."}
  ],
  "constraints":{"rejectUnknownParams":true},
  "display":{"summary":{"template":"Check {filePath} → {variableName}","tokens":{"filePath":{"param":"filePath","kind":"value"},"variableName":{"param":"variableName","kind":"value"}}}}
}
---
# file.image_info

Use on the saved file after the download finishes. Check the source identity and view separately.
Checks JPEG frame, scan and end markers or PNG chunk boundaries and CRCs. Does not decode pixels, apply EXIF orientation or compare visual similarity.
The binary read limit of file.read applies. Only provide a regular file, not a symbolic link.
