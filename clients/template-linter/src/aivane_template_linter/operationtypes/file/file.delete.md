---
{
  "schemaVersion": 1,
  "operationType": "file.delete",
  "executorClass": "aivane.file.executor.FileDeleteExecutor",
  "displayName": "File Delete",
  "description": "Delete the specified file.",
  "category": "file",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "filePath",
      "type": "string",
      "required": true,
      "description": "The path of the file to be deleted."
    },
    {
      "name": "ignoreIfNotExists",
      "type": "boolean",
      "default": false,
      "description": "Whether to ignore errors when the file does not exist."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Delete file {filePath}{ignore}",
      "tokens": {
        "filePath": {
          "param": "filePath",
          "kind": "value"
        },
        "ignore": {
          "when": {
            "param": "ignoreIfNotExists",
            "equals": true
          },
          "text": ", ignore missing"
        }
      }
    }
  }
}
---
# file.delete
