---
{
  "schemaVersion": 1,
  "operationType": "spreadsheet.google.create",
  "executorClass": "aivane.spreadsheet.executor.GoogleSpreadsheetCreateExecutor",
  "displayName": "Create Google spreadsheet",
  "description": "Create a new Google spreadsheet and return its ID and link.",
  "category": "spreadsheet",
  "platforms": [
    "windows",
    "linux",
    "macos"
  ],
  "parameters": [
    {
      "name": "connection",
      "type": "string",
      "required": true,
      "description": "Saved Google Sheets connection to create the file with.",
      "widget": "connection",
      "connector": "google_sheets"
    },
    {
      "name": "title",
      "type": "string",
      "required": true,
      "description": "Title of the new Google spreadsheet."
    },
    {
      "name": "output",
      "variableBinding": "NAME",
      "type": "string",
      "description": "Optional variable receiving the spreadsheet ID and link."
    }
  ],
  "constraints": {
    "rejectUnknownParams": true
  }
}
---

# spreadsheet.google.create

Official OAuth connections use the same parameters and outputs. Official writes require a host-bound durable run
effect journal. A lost response is an unknown effect: check Drive before explicitly starting a new run. A completed
logical attempt replays its sanitized result. Credentials are never operation parameters.

Creates a new file on each successful execution using the selected connection. Returns `spreadsheetId` and `spreadsheetUrl` for downstream steps. The default per-file Google permission is sufficient. If creation has an unknown outcome, check Drive before retrying.
