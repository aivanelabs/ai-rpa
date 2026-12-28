---
{
  "schemaVersion": 1,
  "operationType": "web.browser.get_details",
  "executorClass": "aivane.browser.executor.WebBrowserGetDetailsExecutor",
  "displayName": "Read page address and title",
  "description": "Read the current URL, title and location of the bound tab without opening or switching pages. Optional expectedUrl rejects the wrong page. Returns a map with url, origin, path, title and readyState.",
  "category": "web",
  "platforms": [
    "browser"
  ],
  "parameters": [
    {
      "name": "browser",
      "type": "WEB_BROWSER",
      "required": true,
      "description": "The bound tab to inspect."
    },
    {
      "name": "expectedUrl",
      "type": "STRING",
      "description": "Check the exact HTTP(S) origin and path on the bound tab. Query and fragment are checked only when included. Stop on mismatch."
    },
    {
      "name": "output",
      "type": "STRING",
      "variableBinding": "NAME",
      "default": "pageDetails",
      "required": true,
      "description": "Variable for the page details.",
      "ui": {
        "output": true
      }
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  }
}
---

# web.browser.get_details

Read the current address without searching for another tab. Use `pageDetails['path']` to decide whether navigation is necessary. An earlier read cannot guard a later mutation against intervening changes.
