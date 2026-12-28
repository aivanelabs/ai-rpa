---
{
  "schemaVersion": 1,
  "operationType": "web.get_all",
  "executorClass": "aivane.browser.executor.WebGetAllExecutor",
  "displayName": "List open web pages",
  "description": "Find matching page handles in the selected browser profile. An empty list means no match. Listing does not activate tabs.",
  "category": "web",
  "platforms": [
    "browser"
  ],
  "parameters": [
    {
      "name": "web_type",
      "type": "ENUM",
      "required": true,
      "default": "chrome",
      "enumValues": [
        "chrome",
        "edge"
      ],
      "description": "Browser type."
    },
    {
      "name": "mode",
      "type": "ENUM",
      "required": true,
      "default": "all",
      "enumValues": [
        "all",
        "title",
        "url"
      ],
      "description": "How to select the open page."
    },
    {
      "name": "title",
      "type": "STRING",
      "description": "Page title to match.",
      "ui": {
        "visibleWhen": {
          "param": "mode",
          "equals": "title"
        }
      }
    },
    {
      "name": "urlPattern",
      "type": "STRING",
      "description": "Page URL to match.",
      "ui": {
        "visibleWhen": {
          "param": "mode",
          "equals": "url"
        }
      }
    },
    {
      "name": "use_wildcard",
      "type": "BOOLEAN",
      "default": false,
      "description": "Treat the match value as a wildcard pattern.",
      "ui": {
        "visibleWhen": {
          "param": "mode",
          "in": [
            "title",
            "url"
          ]
        }
      }
    },
    {
      "name": "output",
      "type": "STRING",
      "description": "Result variable.",
      "variableBinding": "NAME",
      "required": true,
      "default": "pages",
      "ui": {
        "output": true
      }
    }
  ],
  "constraints": {
    "rejectUnknownParams": true,
    "conditionalRequired": [
      {
        "conditionParam": "mode",
        "conditionValue": "url",
        "requiredParams": [
          "urlPattern"
        ]
      },
      {
        "conditionParam": "mode",
        "conditionValue": "title",
        "requiredParams": [
          "title"
        ]
      }
    ]
  }
}
---

# web.get_all
