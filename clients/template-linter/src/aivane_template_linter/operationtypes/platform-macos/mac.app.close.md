---
{
  "schemaVersion": 1,
  "operationType": "mac.app.close",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Close macOS application",
  "description": "Quit a running macOS application.",
  "category": "macos.application",
  "platforms": [
    "macos"
  ],
  "parameters": [
    {
      "name": "app",
      "type": "object",
      "description": "Transient application object returned by mac.app.launch."
    },
    {
      "name": "bundleId",
      "type": "string",
      "description": "Bundle identifier of the application to quit."
    },
    {
      "name": "closeMode",
      "type": "string",
      "defaultValue": "graceful",
      "enumValues": [
        "graceful",
        "force"
      ],
      "description": "Close strategy. graceful asks the application to quit; force terminates it."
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
      "name": "postDelayMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 200,
      "description": "Delay after the operation completes, in milliseconds."
    }
  ],
  "constraints": {
    "oneOfRequired": [
      "app",
      "bundleId"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Close macOS application{target}{value}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "bundleId",
            "app"
          ],
          "kind": "locator",
          "prefix": " "
        },
        "value": {
          "firstOf": [
            "closeMode"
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

# mac.app.close

Quit a running macOS application. A graceful quit that is held up by an unsaved-changes sheet fails with `close_refused`; use `closeMode` `force` only when losing unsaved work is acceptable.

## Outcome

A failure the helper reports is a definite failure and says whether input reached the target (`dispatch` is `none` or `dispatched`). If the helper stops answering after the request was sent, the step fails with `provider_unresponsive`, `outcome` is `unknown` and `dispatch` is `unknown`: check the application before repeating the step. The helper connection is then restarted.
