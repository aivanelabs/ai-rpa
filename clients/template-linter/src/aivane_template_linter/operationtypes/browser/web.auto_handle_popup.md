---
{
  "schemaVersion": 1,
  "operationType": "web.auto_handle_popup",
  "executorClass": "aivane.browser.executor.WebAutoHandlePopupExecutor",
  "displayName": "Handle a popup during web steps",
  "description": "Before each scoped step on this tab, check for one visible HTML popup. Run the handler steps (a click or template.execute) only on the expected page. No background or repeated clicks.",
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
      "description": "Unique visible popup locator.",
      "required": true
    },
    {
      "name": "onPopup",
      "type": "ARRAY",
      "description": "Handler steps such as web.element.click or template.execute.",
      "required": true
    },
    {
      "name": "operations",
      "type": "ARRAY",
      "description": "Web steps protected by the handler.",
      "required": true
    }
  ],
  "constraints": {
    "nestedOperations": ["onPopup", "operations"],
    "rejectUnknownParams": true
  }
}
---

# web.auto_handle_popup
