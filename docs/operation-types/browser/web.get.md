---
{
  "schemaVersion": 1,
  "operationType": "web.get",
  "executorClass": "aivane.browser.executor.WebGetExecutor",
  "displayName": "Get open web page",
  "description": "Get an already open Chrome or Edge page and save its page object.",
  "category": "web",
  "platforms": ["browser"],
  "parameters": [
    {"name":"web_type","type":"ENUM","required":true,"default":"chrome","enumValues":["chrome","edge"],"description":"Browser type."},
    {"name":"mode","type":"ENUM","required":true,"default":"activated","enumValues":["activated","title","url"],"description":"How to select the open page."},
    {"name":"title","type":"STRING","description":"Page title to match.","ui":{"visibleWhen":{"param":"mode","equals":"title"}}},
    {"name":"urlPattern","type":"STRING","description":"Page URL to match.","ui":{"visibleWhen":{"param":"mode","equals":"url"}}},
    {"name":"use_wildcard","type":"BOOLEAN","default":false,"description":"Treat the match value as a wildcard pattern.","ui":{"visibleWhen":{"param":"mode","in":["title","url"]}}},
    {"name":"web_page","variableBinding":"NAME","type":"WEB_BROWSER","required":true,"default":"web_page","description":"Variable that receives the web page object.","ui":{"output":true}},
    {"name":"silent_running","type":"BOOLEAN","default":false,"description":"Run without activating the browser window.","ui":{"section":"advanced"}},
    {"name":"wait_load_completed","type":"BOOLEAN","default":true,"description":"Wait for page loading to finish.","ui":{"section":"advanced"}},
    {"name":"load_timeout","type":"INTEGER","default":20,"description":"Page load timeout in seconds.","ui":{"section":"advanced"}},
    {"name":"stop_load_if_load_timeout","type":"ENUM","default":"handleExcept","enumValues":["handleExcept","stopLoad"],"description":"Action when page loading times out.","ui":{"section":"advanced"}},
    {"name":"open_page","type":"BOOLEAN","default":false,"description":"Open a new page if no match is found.","ui":{"section":"advanced"}},
    {"name":"url","type":"STRING","description":"URL to open when no page matches.","ui":{"section":"advanced","visibleWhen":{"param":"open_page","equals":true},"clearWhenHidden":true}}
  ],
  "constraints":{"conditionalRequired":[{"conditionParam":"mode","conditionValue":"title","requiredParams":["title"]},{"conditionParam":"mode","conditionValue":"url","requiredParams":["urlPattern"]},{"conditionParam":"open_page","conditionValue":"true","requiredParams":["url"]}],"rejectUnknownParams":true}
}
---

# web.get

URL and title selection searches existing tabs in the selected Chrome or Edge
profile, including background tabs and other windows. Only the selected tab is
attached to the workflow session. The active Recorder tab and unrelated tabs
are not adopted as a side effect of this search. Later page operations keep
using the selected tab even if the user switches tabs.

With `use_wildcard`, `*` matches any sequence of characters; other characters in
the URL or title are literal. Without it, the complete value must match exactly.
If no tab matches, the operation fails unless `open_page` explicitly requests a
new page using `url`. Activated mode continues to attach the active tab.
