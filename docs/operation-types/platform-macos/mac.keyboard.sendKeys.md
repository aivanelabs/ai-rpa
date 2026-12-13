---
{
  "schemaVersion": 1,
  "operationType": "mac.keyboard.sendKeys",
  "executorClass": "aivane.platform.macos.executor.MacosAutomationOperationExecutor",
  "displayName": "Send macOS keys",
  "description": "Send a key chord or key sequence to the frontmost application or a located element.",
  "category": "macos.input",
  "platforms": [
    "macos"
  ],
  "parameters": [
    {
      "name": "keys",
      "type": [
        "string",
        "array"
      ],
      "description": "Key chord or sequence, for example cmd+s or [\"cmd+shift+4\", \"return\"]. Key names: cmd, ctrl, option, shift, fn, return, tab, escape, space, delete, forwardDelete, left, right, up, down, f1-f20, letters and digits.",
      "required": true
    },
    {
      "name": "locator",
      "type": "object",
      "description": "Optional stable element locator that receives the keys. Declarative macOS selector (version 1, platform macos) captured by the recorder: bundleId, an optional window condition and an accessibility path. It must not rely on a process id or window number."
    },
    {
      "name": "element",
      "type": "object",
      "description": "Transient element object returned by mac.element.get or mac.element.wait. Prefer locator for recorded and restartable workflows."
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
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Send macOS keys{target}{value}{postDelay}",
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
            "keys"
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

# mac.keyboard.sendKeys

Send tagged key events. With a locator or element the helper focuses that element first. While another application holds secure keyboard input, the step fails with `secure_input_active`.

## Outcome

A failure the helper reports is a definite failure and says whether input reached the target (`dispatch` is `none` or `dispatched`). If the helper stops answering after the request was sent, the step fails with `provider_unresponsive`, `outcome` is `unknown` and `dispatch` is `unknown`: check the application before repeating the step. The helper connection is then restarted.
