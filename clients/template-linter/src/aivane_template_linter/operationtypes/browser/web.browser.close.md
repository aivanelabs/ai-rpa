---
{
  "schemaVersion": 1,
  "operationType": "web.browser.close",
  "executorClass": "aivane.browser.executor.WebBrowserCloseExecutor",
  "displayName": "Close web page",
  "description": "Close a specified web page or every page owned by its runtime session.",
  "category": "web",
  "platforms": [
    "browser"
  ],
  "parameters": [
    {
      "name": "operation",
      "type": "ENUM",
      "required": true,
      "default": "close_specified",
      "enumValues": [
        "close_specified",
        "close_all"
      ],
      "description": "Close scope."
    },
    {
      "name": "browser",
      "type": "WEB_BROWSER",
      "required": true,
      "description": "Web page object."
    },
    {
      "name": "web_type",
      "type": "ENUM",
      "default": "chrome",
      "enumValues": [
        "chrome",
        "edge"
      ],
      "description": "Browser type.",
      "ui": {
        "visibleWhen": {
          "param": "operation",
          "equals": "close_all"
        }
      }
    },
    {
      "name": "task_kill",
      "type": "BOOLEAN",
      "default": false,
      "description": "Force-close the browser task."
    },
    {
      "name": "expectedUrl",
      "type": "STRING",
      "description": "Exact current HTTP(S) address, including query and fragment.",
      "required": false
    },
    {
      "name": "ignore_beforeunload",
      "type": "BOOLEAN",
      "description": "Discard unsaved changes only on one page with an exact expectedUrl. Leave off to protect edits.",
      "default": false,
      "ui": {
        "section": "advanced"
      }
    }
  ],
  "constraints": {
    "rejectUnknownParams": true,
    "conditionalRequired": [
      {
        "conditionParam": "ignore_beforeunload",
        "conditionValue": "true",
        "requiredParams": [
          "expectedUrl"
        ]
      }
    ]
  }
}
---

# web.browser.close
