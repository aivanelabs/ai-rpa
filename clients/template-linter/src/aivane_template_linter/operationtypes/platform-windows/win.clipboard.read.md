---
{
  "schemaVersion": 1,
  "operationType": "win.clipboard.read",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Read Windows clipboard",
  "description": "Read data from the Windows clipboard.",
  "category": "windows.clipboard",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "format",
      "type": "string",
      "defaultValue": "text",
      "enumValues": [
        "text",
        "html",
        "files"
      ],
      "description": "Clipboard data format."
    },
    {
      "name": "timeoutMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 5000,
      "description": "Maximum time allowed for the operation, in milliseconds."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "required": true,
      "description": "Variable name that receives the operation result."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Read Windows clipboard{value}{output}",
      "tokens": {
        "value": {
          "firstOf": [
            "format"
          ],
          "kind": "value",
          "prefix": ", "
        },
        "output": {
          "param": "outputVariable",
          "kind": "value",
          "prefix": " -> "
        }
      }
    }
  }
}
---

# win.clipboard.read

Read data from the Windows clipboard.
