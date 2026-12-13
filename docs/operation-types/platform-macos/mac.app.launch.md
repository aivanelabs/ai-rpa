---
{
  "schemaVersion": 1,
  "operationType": "mac.app.launch",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Launch macOS application",
  "description": "Launch a macOS application, or reuse its running instance, and return a transient application reference.",
  "category": "macos.application",
  "platforms": [
    "macos"
  ],
  "parameters": [
    {
      "name": "bundleId",
      "type": "string",
      "description": "Bundle identifier of the application, for example com.apple.TextEdit."
    },
    {
      "name": "path",
      "type": "string",
      "description": "Path to an .app bundle. Use it only when the application has no stable bundle identifier."
    },
    {
      "name": "arguments",
      "type": "array",
      "description": "Command-line arguments passed to a newly started application."
    },
    {
      "name": "reuseExisting",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": true,
      "description": "Use a running instance of the application instead of starting another one."
    },
    {
      "name": "activate",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": true,
      "description": "Bring the application to the foreground after launching it."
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
    "oneOfRequired": [
      "bundleId",
      "path"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Launch macOS application{target}{output}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "bundleId",
            "path"
          ],
          "kind": "value",
          "prefix": " "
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

# mac.app.launch

Launch a macOS application through LaunchServices and return a transient application reference (`bundleId`, `pid`, `name`, `bundlePath`). Give exactly one of `bundleId` and `path`.

## Outcome

A failure the helper reports is a definite failure and says whether input reached the target (`dispatch` is `none` or `dispatched`). If the helper stops answering after the request was sent, the step fails with `provider_unresponsive`, `outcome` is `unknown` and `dispatch` is `unknown`: check the application before repeating the step. The helper connection is then restarted.
