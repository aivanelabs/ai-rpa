---
{
  "schemaVersion": 1,
  "operationType": "android.app.current",
  "executorClass": "aivane.android.executor.AppCurrentExecutor",
  "displayName": "Get Current Android App",
  "description": "Get the package name of the current foreground Android app.",
  "category": "android_automation",
  "platforms": [
    "android"
  ],
  "parameters": [
    {
      "name": "packageName",
      "variableBinding": "NAME",
      "type": "string",
      "default": "currentPackage",
      "description": "Variable name used to store the current foreground app package name.",
      "ui": {
        "output": true
      }
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Get current Android app -> {packageName}",
      "tokens": {
        "packageName": {
          "param": "packageName",
          "kind": "value"
        }
      }
    }
  }
}
---

# android.app.current
