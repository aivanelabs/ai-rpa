---
{
  "schemaVersion": 1,
  "operationType": "spreadsheet.table.ensure",
  "executorClass": "aivane.spreadsheet.executor.SpreadsheetTableEnsureExecutor",
  "displayName": "Ensure spreadsheet table",
  "description": "Ensure that an XLSX workbook or Google Sheets spreadsheet contains a worksheet with the requested table headers.",
  "category": "spreadsheet",
  "platforms": [
    "windows",
    "linux",
    "macos"
  ],
  "parameters": [
    {
      "name": "source",
      "type": "enum",
      "default": "file",
      "enumValues": [
        "file",
        "google_sheets"
      ],
      "description": "Where the table lives: a local file (filePath) or a Google Sheets spreadsheet (connection and spreadsheet)."
    },
    {
      "name": "filePath",
      "type": "string",
      "description": "Path to an .xlsx workbook. Required when source is file.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "in": [
            "",
            "file"
          ]
        }
      }
    },
    {
      "name": "connection",
      "type": "string",
      "description": "Id of a saved Google connection (Connections page). Required when source is google_sheets.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "equals": "google_sheets"
        },
        "widget": "connection",
        "connector": "google_sheets"
      }
    },
    {
      "name": "spreadsheet",
      "type": "string",
      "description": "Google Sheets link or file id. Required when source is google_sheets. AIVane can open only spreadsheets chosen with Choose Google Sheet.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "equals": "google_sheets"
        },
        "widget": "googleSheet",
        "connectionParam": "connection"
      }
    },
    {
      "name": "sheetName",
      "type": "string",
      "description": "Worksheet name to create or update. Required when source is file. When omitted for google_sheets, the spreadsheet's first worksheet is used."
    },
    {
      "name": "headers",
      "type": "array",
      "required": true,
      "description": "Ordered, unique, non-empty column names."
    },
    {
      "name": "createWorkbook",
      "type": "boolean",
      "default": false,
      "description": "Create the workbook when it does not already exist.",
      "ui": {
        "visibleWhen": {
          "param": "source",
          "in": [
            "",
            "file"
          ]
        }
      }
    }
  ],
  "constraints": {
    "conditionalRequired": [
      {
        "conditionParam": "source",
        "conditionValue": "file",
        "requiredParams": [
          "filePath",
          "sheetName"
        ]
      },
      {
        "conditionParam": "source",
        "conditionValue": "google_sheets",
        "requiredParams": [
          "connection",
          "spreadsheet"
        ]
      }
    ],
    "rejectUnknownParams": true
  },
  "display": {
    "summary": {
      "template": "Ensure {sheetName} table in {filePath}",
      "tokens": {
        "sheetName": {
          "param": "sheetName",
          "kind": "value"
        },
        "filePath": {
          "kind": "value",
          "firstOf": [
            "filePath",
            "spreadsheet"
          ]
        }
      }
    }
  }
}
---

# spreadsheet.table.ensure

Official Google OAuth retains the existing parameters and result. The trusted host journals the logical write and
each provider subrequest before sending. Partial or uncertain writes block automatic replay across workflow retries
and restart; reconcile the spreadsheet before explicitly starting a new run. File sources retain their behavior.

Creates the workbook only when `createWorkbook` is true. Existing sheets and columns are preserved; missing requested headers are appended.

## Google Sheets

With `source: google_sheets`, `connection` names a saved Google connection and `spreadsheet` is the spreadsheet link
or file id. The spreadsheet must already exist (`createWorkbook` does not apply); a missing worksheet is created and
missing headers are appended to its first row.
