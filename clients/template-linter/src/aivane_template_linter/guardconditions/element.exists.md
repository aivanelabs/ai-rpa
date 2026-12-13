---
{
  "conditionType": "element.exists",
  "displayName": "Element exists",
  "description": "Check whether an element exists or does not exist.",
  "category": "Element",
  "platforms": ["browser", "android"],
  "parameters": [
    {
      "name": "name",
      "type": "STRING",
      "required": false,
      "description": "Optional check name."
    },
    {
      "name": "platform",
      "type": "ENUM",
      "required": false,
      "defaultValue": "auto",
      "enumValues": ["auto", "browser", "android"],
      "description": "Target platform. Auto selects browser when selector is present, otherwise Android for XPath."
    },
    {
      "name": "selector",
      "type": "STRING",
      "required": false,
      "description": "Browser selector."
    },
    {
      "name": "xpath",
      "type": "STRING",
      "required": false,
      "description": "Android XPath locator."
    },
    {
      "name": "exists",
      "type": "BOOLEAN",
      "required": true,
      "description": "Expected existence state."
    },
    {
      "name": "timeoutMs",
      "type": "INTEGER",
      "required": false,
      "defaultValue": 10000,
      "description": "Probe timeout in milliseconds."
    }
  ],
  "probes": {
    "browser": {
      "operationType": "web.element.get_all",
      "outputParameter": "output",
      "resultKind": "count",
      "parameters": {
        "browser": "${web_page}",
        "element": "${selector}",
        "output": "${__probeOutput}"
      }
    },
    "android": {
      "operationType": "android.element.getAll",
      "outputParameter": "variableName",
      "resultKind": "count",
      "parameters": {
        "xpath": "${xpath}",
        "variableName": "${__probeOutput}",
        "waitFor": "${timeoutMs}"
      }
    }
  },
  "assertion": {
    "comparator": "exists",
    "expectedField": "exists"
  },
  "sensitiveHints": []
}
---

# element.exists

Checks whether an element exists or does not exist by running a read-only web or Android element collection probe.
