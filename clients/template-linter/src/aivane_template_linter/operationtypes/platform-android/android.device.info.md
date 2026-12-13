---
{
  "schemaVersion": 1,
  "operationType": "android.device.info",
  "executorClass": "aivane.android.executor.DeviceInfoExecutor",
  "displayName": "Get device information",
  "description": "Get various information about Android devices, including manufacturer, model, system version, API level, device name, ANDROID_ID, etc.",
  "category": "device_info",
  "platforms": [
    "android"
  ],
  "parameters": [
    {
      "name": "manufacturer",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Save the device manufacturer's variable name.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "model",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that holds the device model.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "platformVersion",
      "variableBinding": "NAME",
      "type": "string",
      "description": "The variable name that holds the Android system version number.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "apiLevel",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Saves Android API level variable names.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "deviceName",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that holds the user-visible device name, read from Settings.Global unified_device_name, persist.sys.device_name, Settings.Global wifi_p2p_device_name, then Settings.Global.DEVICE_NAME.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "androidId",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name holding ANDROID_ID.",
      "ui": {
        "output": true
      }
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Variable name that holds the complete device information object."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Get Android device info{output}",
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

# android.device.info
