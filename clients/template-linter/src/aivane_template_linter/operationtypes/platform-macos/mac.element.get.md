---
{
  "schemaVersion": 1,
  "operationType": "mac.element.get",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Get macOS element",
  "description": "Find one macOS accessibility element through a recorder-compatible locator and return a transient element object.",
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
      "description": "Variable name that receives the operation result.",
      "required": true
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
      "template": "Get macOS element{target}{output}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator"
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

# mac.element.get

Find exactly one element. Secure text fields are returned without their value, title or description.

## Element lookup

The helper resolves the selector through the macOS accessibility tree of the application named by `bundleId`. `role`, `subrole` and `identifier` are hard conditions; `domId`, `title`, `description` and `siblingIndex` are weighted soft conditions. The step is refused, and no input is sent, when the selector matches nothing within `timeoutMs` (`element_not_found`), when the best candidates tie (`element_ambiguous`), or when the bounded traversal is cut short (`traversal_truncated`). A selector for another platform is rejected before the helper is called.

Accessibility and, for recording, Input Monitoring must be granted to the AIVane automation helper; otherwise the step fails with `permission_denied` and names the missing permission.
