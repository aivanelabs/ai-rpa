---
{
  "schemaVersion": 1,
  "operationType": "web.browser.navigate",
  "executorClass": "aivane.browser.executor.WebBrowserNavigateExecutor",
  "displayName": "Navigate web page",
  "description": "Open a URL, go back or forward, or reload a web page.",
  "category": "web",
  "platforms": [
    "browser"
  ],
  "parameters": [
    {
      "name": "browser",
      "type": "WEB_BROWSER",
      "required": true,
      "description": "Web page object."
    },
    {
      "name": "mode",
      "type": "ENUM",
      "required": true,
      "default": "url",
      "enumValues": [
        "url",
        "back",
        "forward",
        "reload"
      ],
      "description": "Navigation action."
    },
    {
      "name": "url",
      "type": "STRING",
      "description": "Destination URL.",
      "ui": {
        "visibleWhen": {
          "param": "mode",
          "equals": "url"
        }
      }
    },
    {
      "name": "wait_until",
      "type": "ENUM",
      "default": "load",
      "enumValues": [
        "load",
        "domcontentloaded",
        "none"
      ],
      "description": "Page readiness milestone."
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
    "conditionalRequired": [
      {
        "conditionParam": "mode",
        "conditionValue": "url",
        "requiredParams": [
          "url"
        ]
      },
      {
        "conditionParam": "ignore_beforeunload",
        "conditionValue": "true",
        "requiredParams": [
          "expectedUrl"
        ]
      }
    ],
    "rejectUnknownParams": true
  }
}
---

# web.browser.navigate
