---
{
  "schemaVersion": 1,
  "operationType": "file.read",
  "executorClass": "aivane.file.executor.FileReadExecutor",
  "displayName": "File Read",
  "description": "Read file content and store it in a variable.",
  "category": "file",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "filePath",
      "type": "string",
      "required": true,
      "description": "File path to read."
    },
    {
      "name": "variableName",
      "variableBinding": "NAME",
      "type": "string",
      "default": "__file_content__",
      "description": "Variable name used to store file content."
    },
    {
      "name": "encoding",
      "type": "string",
      "default": "UTF-8",
      "description": "Text charset (default UTF-8), or base64 to read the original bytes as a Base64 string without a separate conversion file."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Read file {filePath} -> {variableName}",
      "tokens": {
        "filePath": {
          "param": "filePath",
          "kind": "value"
        },
        "variableName": {
          "param": "variableName",
          "kind": "value"
        }
      }
    }
  }
}
---

# file.read
