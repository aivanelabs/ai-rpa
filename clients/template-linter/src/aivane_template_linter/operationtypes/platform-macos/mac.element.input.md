---
{
  "schemaVersion": 1,
  "operationType": "mac.element.input",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Input text into macOS element",
  "description": "Focus a macOS accessibility element and enter text.",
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
      "name": "text",
      "type": "string",
      "description": "Text to enter. It is never written to step results or logs.",
      "required": true,
      "allowEmpty": true
    },
    {
      "name": "clearFirst",
      "type": [
        "boolean",
        "string"
      ],
      "defaultValue": true,
      "description": "Replace the current value. When false, the text is appended."
    },
    {
      "name": "interactionMode",
      "type": "string",
      "defaultValue": "auto",
      "enumValues": [
        "auto",
        "ax",
        "physical"
      ],
      "description": "Interaction backend. auto uses an accessibility action first and falls back to tagged physical input at the element center; ax uses accessibility actions only; physical uses tagged physical input only."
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
      "locator",
      "element"
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Input text into macOS element{target}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "element"
          ],
          "kind": "locator",
          "prefix": " "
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

# mac.element.input

Enter text into the element. `ax` sets the accessibility value and reads it back; `physical` focuses the element and types tagged key events. For secure text fields the helper never returns the value. The text is not copied into the step result, so it is safe to pass a credential variable.

## Element lookup

The helper resolves the selector through the macOS accessibility tree of the application named by `bundleId`. `role`, `subrole` and `identifier` are hard conditions; `domId`, `title`, `description` and `siblingIndex` are weighted soft conditions. The step is refused, and no input is sent, when the selector matches nothing within `timeoutMs` (`element_not_found`), when the best candidates tie (`element_ambiguous`), or when the bounded traversal is cut short (`traversal_truncated`). A selector for another platform is rejected before the helper is called.

Accessibility and, for recording, Input Monitoring must be granted to the AIVane automation helper; otherwise the step fails with `permission_denied` and names the missing permission.

## Outcome

A failure the helper reports is a definite failure and says whether input reached the target (`dispatch` is `none` or `dispatched`). If the helper stops answering after the request was sent, the step fails with `provider_unresponsive`, `outcome` is `unknown` and `dispatch` is `unknown`: check the application before repeating the step. The helper connection is then restarted.
