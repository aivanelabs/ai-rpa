---
{
  "schemaVersion": 1,
  "operationType": "web.element.wait",
  "executorClass": "aivane.browser.executor.WebElementWaitExecutor",
  "displayName": "Wait for element (web)",
  "description": "Wait until a web element reaches the requested state and optionally has the expected text or value. For a CSS locator use matchCount for exact counts, stableMs for stable content, focus=outside for blur or property=attribute with attribute, comparison and expected. These options use a bound-tab probe and also work without element.check.",
  "category": "web.element",
  "platforms": ["browser"],
  "parameters": [
    {"name": "browser", "type": "WEB_BROWSER", "required": true, "description": "Web page object."},
    {"name": "element", "type": "WEB_ELEMENT", "required": true, "description": "Web element."},
    {"name": "state", "type": "ENUM", "default": "visible", "enumValues": ["attached", "detached", "visible", "hidden", "enabled", "disabled"], "description": "Expected state. For a text or value check, the element must exist."},
    {"name": "timeout", "type": "INTEGER", "default": 20, "description": "Timeout in seconds. With the optional polling settings, use 1 to 1800 seconds."},
    {"name": "property", "type": "ENUM", "enumValues": ["text", "value", "attribute"], "description": "Element text, attribute or form value to check in addition to state. Supply comparison and expected with this setting."},
    {"name": "comparison", "type": "ENUM", "enumValues": ["contains", "equals", "matches"], "description": "Case-sensitive substring, exact equality, or a JavaScript regular-expression search. Use ^ and $ for a whole-value match."},
    {"name": "expected", "type": "STRING", "allowEmpty": true, "description": "Text to compare or the regular-expression pattern without slash delimiters."},
    {"name": "pollIntervalMs", "type": "INTEGER", "description": "Time between checks, from 25 to 60000 milliseconds. Defaults to 100 when using optional polling settings."},
    {"name": "failureMessage", "type": "STRING", "description": "Plain message shown when the condition times out."},
    {"name":"matchCount","type":"INTEGER","description":"Exact number satisfying the conditions, including zero. Omit with detached, which requires no matching nodes."},
    {"name":"requireAllMatches","type":"BOOLEAN","default":false,"description":"Require one or more unindexed CSS matches and require every match to satisfy the conditions. With attached and text, compare trimmed textContent including collapsed labels. Cannot use detached or a count of zero."},
    {"name":"stableMs","type":"INTEGER","description":"Keep the same matching nodes, URL, text, value and checked attribute for this many milliseconds across polls. Must be less than the timeout."},
    {"name":"attribute","type":"STRING","description":"Attribute to check with property=attribute."},
    {"name":"focus","type":"ENUM","description":"Require focus inside or outside the matching element.","enumValues":["inside","outside"]},
    {"name":"expectedUrl","type":"STRING","description":"Require the exact HTTP(S) origin and path on the bound tab. Wait through same-origin route changes without inspecting stale controls. Stop on another origin. Check query and fragment only when included."}
  ],
  "constraints": {
    "rejectUnknownParams": true,
    "conditionalRequired": [
      {"conditionParam": "property", "conditionValue": "text", "requiredParams": ["comparison", "expected"]},
      {"conditionParam": "property", "conditionValue": "value", "requiredParams": ["comparison", "expected"]},
      {"conditionParam": "property", "conditionValue": "attribute", "requiredParams": ["attribute","comparison","expected"]}
    ]
  }
}
---

# web.element.wait

Set `property`, `comparison` and `expected` together. The state and the comparison must both pass in the same check. Text and value comparisons are case-sensitive. Whitespace is preserved except for outer whitespace on attached text with `requireAllMatches`. An empty `expected` lets you wait for a field to be cleared using `equals`.

For example, wait for a package list to include a version with `property: "text"`, `comparison: "contains"`, `expected: "1.2.3"`, `timeout: 1800` and `pollIntervalMs: 2000`.
