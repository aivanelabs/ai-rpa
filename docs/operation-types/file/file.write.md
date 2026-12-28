---
{
  "schemaVersion": 1,
  "operationType": "file.write",
  "executorClass": "aivane.file.executor.FileWriteExecutor",
  "displayName": "File Write",
  "description": "Write contents to file (overwrite mode).",
  "category": "file",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "filePath",
      "type": "string",
      "required": true,
      "description": "Target file path."
    },
    {
      "name": "content",
      "type": "string",
      "required": true,
      "description": "Text to write, or a standard Base64 string without a data URL prefix for binary files."
    },
    {
      "name": "encoding",
      "type": "string",
      "default": "UTF-8",
      "description": "Text charset (default UTF-8) or base64 to restore binary bytes. Binary writes use the same size limit as file.read."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Write {content} to {filePath}",
      "tokens": {
        "content": {
          "param": "content",
          "kind": "value"
        },
        "filePath": {
          "param": "filePath",
          "kind": "value"
        }
      }
    }
  }
}
---
# file.write
