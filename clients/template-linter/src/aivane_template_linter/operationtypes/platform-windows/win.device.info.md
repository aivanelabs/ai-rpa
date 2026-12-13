---
{
  "schemaVersion": 1,
  "operationType": "win.device.info",
  "executorClass": "aivane.windows.executor.DeviceInfoExecutor",
  "displayName": "Get Windows device information",
  "description": "Get various information about your Windows computer, including manufacturer, computer name, username, operating system version, architecture, and more.",
  "category": "device_info",
  "platforms": [
    "windows"
  ],
  "parameters": [
    {
      "name": "manufacturer",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name to hold manufacturer information.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "model",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that holds device model information.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "platformVersion",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that holds platform version information.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "computerName",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name to hold the computer name.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "userName",
      "variableBinding": "NAME",
      "type": "string",
      "description": "The variable name that holds the current username.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "osName",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name holding the name of the operating system.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "osArch",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that holds the operating system architecture.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "description": "The variable name that holds the complete device information object (Map)."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Get Windows device info{output}",
      "tokens": {
        "output": {
          "firstOf": [
            "outputVariable"
          ],
          "kind": "value",
          "prefix": " -> "
        }
      }
    }
  }
}
---
# win.device.info

Get Windows device information and write the result into specified variables.
