---
{
  "schemaVersion": 1,
  "operationType": "mac.element.wait",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Wait for macOS element",
  "description": "Wait until a macOS accessibility element reaches the requested state.",
  "category": "macos.element",
  "platforms": [
    "macos"
  ],
  "parameters": [
    {
      "name": "locator",
      "type": "object",
      "description": "Declarative macOS selector (version 1, platform macos) captured by the recorder: bundleId, an optional window condition and an accessibility path. It must not rely on a process id or window number."
    },
    {
      "name": "element",
      "type": "object",
      "description": "Transient element object returned by mac.element.get or mac.element.wait. Prefer locator for recorded and restartable workflows."
    },
    {
      "name": "state",
      "type": "string",
      "defaultValue": "exists",
      "enumValues": [
        "exists",
        "visible",
        "enabled",
        "focused",
        "gone"
      ],
      "description": "Element state to wait for."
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
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that receives the operation result."
    }
  ],
  "constraints": {
    "oneOfRequired": [
      "locator",
      "element"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Wait for macOS element{target}{value}{output}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "element"
          ],
          "kind": "locator",
          "prefix": " "
        },
        "value": {
          "firstOf": [
            "state"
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

# mac.element.wait

Wait until the element exists, is visible, enabled or focused, or is gone.

## Element lookup

The helper resolves the selector through the macOS accessibility tree of the application named by `bundleId`. `role`, `subrole` and `identifier` are hard conditions; `domId`, `title`, `description` and `siblingIndex` are weighted soft conditions. The step is refused, and no input is sent, when the selector matches nothing within `timeoutMs` (`element_not_found`), when the best candidates tie (`element_ambiguous`), or when the bounded traversal is cut short (`traversal_truncated`). A selector for another platform is rejected before the helper is called.

Accessibility and, for recording, Input Monitoring must be granted to the AIVane automation helper; otherwise the step fails with `permission_denied` and names the missing permission.
