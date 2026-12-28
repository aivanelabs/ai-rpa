---
{
  "schemaVersion": 1,
  "operationType": "file.list",
  "executorClass": "aivane.file.executor.FileListExecutor",
  "displayName": "List folder contents",
  "description": "Return sorted absolute paths for direct, visible children. Skip hidden entries, protected paths and links. Never open file contents.",
  "category": "file",
  "platforms": [
    "core"
  ],
  "parameters": [
    {
      "name": "folderPath",
      "type": "string",
      "required": true,
      "description": "Folder to scan. Relative paths use the run output folder."
    },
    {
      "name": "kind",
      "type": "string",
      "default": "file",
      "enumValues": [
        "file",
        "folder"
      ],
      "description": "Choose files or folders."
    },
    {
      "name": "name",
      "type": "string",
      "description": "Optional exact name, ignoring case."
    },
    {
      "name": "extension",
      "type": "string",
      "description": "Optional extension such as png or .png, ignoring case."
    },
    {
      "name": "resultMode",
      "type": "string",
      "default": "all",
      "enumValues": [
        "all",
        "nonEmpty",
        "single"
      ],
      "description": "Return all matches as a list, require a nonempty list, or require exactly one match and return its path as text."
    },
    {
      "name": "variableName",
      "type": "string",
      "required": true,
      "variableBinding": "NAME",
      "description": "Store the matching paths in this variable."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "List {kind} in {folderPath} → {variableName}",
      "tokens": {
        "kind": {
          "param": "kind",
          "kind": "value"
        },
        "folderPath": {
          "param": "folderPath",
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
# file.list
