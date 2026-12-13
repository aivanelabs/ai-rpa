---
{
  "schemaVersion": 1,
  "operationType": "win.app.launch",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Launch Windows application",
  "description": "Launch a desktop application and optionally return a transient application reference.",
  "category": "windows.application",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "path",
      "type": "string",
      "required": true,
      "description": "Executable or registered application path."
    },
    {
      "name": "arguments",
      "type": [
        "array",
        "string"
      ],
      "description": "Command-line arguments as an array or a single command-line string."
    },
    {
      "name": "workingDirectory",
      "type": "string",
      "description": "Working directory used to launch the application."
    },
    {
      "name": "environment",
      "type": "object",
      "description": "Additional environment variables for the launched process."
    },
    {
      "name": "locator",
      "type": "object",
      "description": "Optional stable application locator used when reuseExisting is enabled."
    },
    {
      "name": "reuseExisting",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": false,
      "description": "Attach to a matching existing application instead of launching a duplicate."
    },
    {
      "name": "waitForInputIdle",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": true,
      "description": "Wait for the application to finish initial UI processing."
    },
    {
      "name": "timeoutMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 30000,
      "description": "Maximum time allowed for the operation, in milliseconds."
    },
    {
      "name": "postDelayMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 500,
      "description": "Delay after the operation completes, in milliseconds."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that receives the operation result."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Launch Windows application{target}{value}{output}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "path"
          ],
          "kind": "locator",
          "prefix": " "
        },
        "value": {
          "firstOf": [
            "arguments"
          ],
          "kind": "value",
          "prefix": ", "
        },
        "output": {
          "param": "outputVariable",
          "kind": "value",
          "prefix": " -> "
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

# win.app.launch

Launch a desktop application and optionally return a transient application reference.
