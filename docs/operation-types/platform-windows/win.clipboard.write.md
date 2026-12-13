---
{
  "schemaVersion": 1,
  "operationType": "win.clipboard.write",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Write Windows clipboard",
  "description": "Write data to the Windows clipboard.",
  "category": "windows.clipboard",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "content",
      "type": [
        "string",
        "double",
        "boolean",
        "array"
      ],
      "required": true,
      "allowEmpty": true,
      "description": "Text or HTML content accepts strings, numbers, and booleans. File content must be a string array."
    },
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
      "name": "postDelayMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 0,
      "description": "Delay after the operation completes, in milliseconds."
    },
    {
      "name": "verify",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": true,
      "description": "Whether to verify the requested state after the action."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Write Windows clipboard{value}{postDelay}",
      "tokens": {
        "value": {
          "firstOf": [
            "format"
          ],
          "kind": "value",
          "prefix": ", "
        },
        "postDelay": {
          "param": "postDelayMs",
          "kind": "number",
          "prefix": ", delay ",
          "suffix": " ms",
          "whenNonDefault": true
        }
      }
    }
  }
}
---

# win.clipboard.write

Write data to the Windows clipboard.
