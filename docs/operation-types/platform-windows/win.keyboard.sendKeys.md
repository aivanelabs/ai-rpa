---
{
  "schemaVersion": 1,
  "operationType": "win.keyboard.sendKeys",
  "executorClass": "aivane.windows.executor.WindowsAutomationOperationExecutor",
  "displayName": "Send Windows keys",
  "description": "Send a key sequence globally or to a located Windows target.",
  "category": "windows.input",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "keys",
      "type": [
        "string",
        "double",
        "boolean",
        "array"
      ],
      "required": true,
      "description": "Key sequence or key tokens to send. Numbers and booleans are typed as plain text."
    },
    {
      "name": "locator",
      "type": "object",
      "description": "Optional stable element locator that receives the key sequence."
    },
    {
      "name": "element",
      "type": "object",
      "description": "Transient element object returned by win.element.get. Prefer locator for recorded and restartable workflows."
    },
    {
      "name": "window",
      "type": "object",
      "description": "Transient window object returned by a Windows operation. Use a locator for recovery across runs."
    },
    {
      "name": "keyDelayMs",
      "type": [
        "integer",
        "string"
      ],
      "defaultValue": 20,
      "description": "Delay between generated keystrokes, in milliseconds."
    },
    {
      "name": "interactionMode",
      "type": "string",
      "defaultValue": "auto",
      "enumValues": [
        "auto",
        "uia",
        "physical"
      ],
      "description": "Interaction backend. auto prefers semantic UI Automation and falls back to physical input when appropriate."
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
      "template": "Send Windows keys{target}{value}{postDelay}",
      "tokens": {
        "target": {
          "firstOf": [
            "locator",
            "element",
            "window"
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

# win.keyboard.sendKeys

Send a key sequence globally or to a located Windows target.
