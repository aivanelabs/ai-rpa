---
{
  "schemaVersion": 1,
  "operationType": "web.browser.dialog",
  "executorClass": "aivane.browser.executor.WebBrowserDialogExecutor",
  "displayName": "Handle a page dialog",
  "description": "Listen on one page before an optional click. Read and dismiss one alert, confirm or prompt, or accept an exact message. Returns type, text and accepted. Start before the dialog opens.",
  "category": "web",
  "platforms": [
    "browser"
  ],
  "parameters": [
    {
      "name": "browser",
      "type": "WEB_BROWSER",
      "description": "The bound tab.",
      "required": true
    },
    {
      "name": "expectedUrl",
      "type": "STRING",
      "description": "Exact current HTTP(S) address, including query and fragment.",
      "required": true
    },
    {
      "name": "element",
      "type": "WEB_ELEMENT",
      "description": "Optional control to click once after arming the listener."
    },
    {
      "name": "dialogType",
      "type": "ENUM",
      "description": "Expected native dialog.",
      "required": true,
      "enumValues": [
        "alert",
        "confirm",
        "prompt"
      ]
    },
    {
      "name": "action",
      "type": "ENUM",
      "description": "Response to send.",
      "default": "dismiss",
      "enumValues": [
        "dismiss",
        "accept"
      ]
    },
    {
      "name": "expectedText",
      "type": "STRING",
      "description": "Exact message. Required to accept."
    },
    {
      "name": "text",
      "type": "STRING",
      "description": "Response for an accepted prompt."
    },
    {
      "name": "timeout",
      "type": "INTEGER",
      "description": "Maximum seconds to wait.",
      "default": 10
    },
    {
      "name": "output",
      "type": "STRING",
      "description": "Result variable.",
      "variableBinding": "NAME",
      "required": true,
      "default": "dialog",
      "ui": {
        "output": true
      }
    }
  ],
  "constraints": {
    "rejectUnknownParams": true,
    "conditionalRequired": [
      {
        "conditionParam": "action",
        "conditionValue": "accept",
        "requiredParams": [
          "expectedText"
        ]
      }
    ]
  }
}
---

# web.browser.dialog
