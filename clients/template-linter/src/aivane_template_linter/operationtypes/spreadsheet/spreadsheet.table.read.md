---
{
  "schemaVersion": 1,
  "operationType": "spreadsheet.table.read",
  "executorClass": "aivane.spreadsheet.executor.SpreadsheetTableReadExecutor",
  "displayName": "Read spreadsheet table",
  "description": "Read an XLSX or Google Sheets worksheet table into a list of row objects keyed by the header row.",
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
      "description": "Path to an existing .xlsx workbook. Required when source is file.",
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
      "description": "Worksheet name to read. Required when source is file. When omitted for google_sheets, the spreadsheet's first worksheet is used."
    },
    {
      "name": "range",
      "type": "string",
      "description": "Optional Google-only bounded A1 rectangle such as A1:D20. Use sheetName for the worksheet. headerRow and dataStartRow are relative to this rectangle. Omit to read the whole worksheet."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "default": "__spreadsheet_rows__",
      "description": "Variable that receives the list of row objects."
    },
    {
      "name": "headerRow",
      "type": "integer",
      "allowedTypes": [
        "integer",
        "string"
      ],
      "default": 1,
      "description": "One-based row number containing column names."
    },
    {
      "name": "dataStartRow",
      "type": "integer",
      "allowedTypes": [
        "integer",
        "string"
      ],
      "default": 2,
      "description": "One-based first data row."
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
      "template": "Read {sheetName} from {filePath} -> {outputVariable}",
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
        },
        "outputVariable": {
          "param": "outputVariable",
          "kind": "value"
        }
      }
    }
  }
}
---

# spreadsheet.table.read

Official Google OAuth uses the same connection reference and selected-file permission checks. Provider output is
sanitized before row objects enter variables, trace snapshots or reports. Unsafe scalar reflections are rejected.
No OAuth tokens, client secrets or additional identity parameters are accepted.

Reads a rectangular table from an XLSX worksheet. Empty data rows are omitted.

## Google Sheets

With `source: google_sheets`, `connection` names a saved Google connection and `spreadsheet` is the spreadsheet link
or file id. The same header, blank-row and `dataStartRow` rules apply. Values are read unformatted: whole numbers
become integers, other numbers decimals, dates their formatted text and empty cells `null`.
