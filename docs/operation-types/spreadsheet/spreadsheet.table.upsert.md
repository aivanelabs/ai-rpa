---
{
  "schemaVersion": 1,
  "operationType": "spreadsheet.table.upsert",
  "executorClass": "aivane.spreadsheet.executor.SpreadsheetTableUpsertExecutor",
  "displayName": "Upsert spreadsheet table rows",
  "description": "Update or append XLSX or Google Sheets worksheet rows using one or more key columns.",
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
      "description": "Worksheet name to update. Required when source is file. When omitted for google_sheets, the spreadsheet's first worksheet is used."
    },
    {
      "name": "rows",
      "type": "array",
      "required": true,
      "description": "Array of row objects whose property names match worksheet headers."
    },
    {
      "name": "keyColumns",
      "type": "array",
      "required": true,
      "description": "Ordered list of columns that form a unique row key."
    },
    {
      "name": "headers",
      "type": "array",
      "description": "Headers used when the worksheet does not yet exist."
    },
    {
      "name": "deleteMissingRows",
      "type": "boolean",
      "default": false,
      "description": "Delete existing data rows whose key is absent from rows, making the worksheet table an exact snapshot."
    },
    {
      "name": "outputVariable",
      "variableBinding": "NAME",
      "type": "string",
      "default": "__spreadsheet_upsert_result__",
      "description": "Variable that receives inserted, updated, deleted, and total counts."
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
      "template": "Upsert rows into {sheetName} in {filePath} -> {outputVariable}",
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

# spreadsheet.table.upsert

Official Google OAuth retains the existing parameters and outputs. A durable host-bound marker records the logical
operation and subrequest ordinals. A partial upsert or unknown provider outcome blocks automatic replay, including
after restart. Reconcile the spreadsheet before explicitly starting a new run. File sources retain their behavior.

Rejects blank keys, duplicate input keys, duplicate existing keys, and properties that are not present in the worksheet header.

`deleteMissingRows` defaults to `false`. When enabled, every non-header row whose key is absent from `rows` is deleted. An empty `rows` array therefore clears all data rows while preserving the worksheet header.

## Google Sheets

With `source: google_sheets`, `connection` names a saved Google connection and `spreadsheet` is the spreadsheet link
or file id. Keys, duplicates, unknown columns and `deleteMissingRows` behave as for workbooks; only the cells of the
given columns are written, so other columns (including formulas) are left as they are. Values are stored as given,
never as formulas; dates are written as text.
