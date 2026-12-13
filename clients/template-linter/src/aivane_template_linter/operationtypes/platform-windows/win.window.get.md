---
{
  "schemaVersion": 1,
  "operationType": "win.window.get",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Get Windows window",
  "description": "Find one desktop window using a stable locator and return a transient window object.",
  "category": "windows.window",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "locator",
      "type": "object",
      "description": "Stable window locator based on properties such as application identity, title, class, role, and hierarchy."
    },
    {
      "name": "app",
      "type": "object",
      "description": "Optional transient application object that scopes the search."
    },
    {
      "name": "timeoutMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 10000,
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
    "allOfRequired": [
      "locator"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Get Windows window{target}{output}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "app"
          ],
          "kind": "locator",
          "prefix": " "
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

# win.window.get

Find one desktop window using a stable locator and return a transient window object.
