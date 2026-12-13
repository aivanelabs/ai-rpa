---
{
  "schemaVersion": 1,
  "operationType": "web.create",
  "executorClass": "aivane.browser.executor.WebCreateExecutor",
  "displayName": "Open web page",
  "description": "Open a new Chrome or Edge page and save the page object.",
  "category": "web",
  "platforms": ["browser"],
  "parameters": [
    {"name":"web_type","type":"ENUM","required":true,"default":"chrome","enumValues":["chrome","edge"],"description":"Browser type."},
    {"name":"value","type":"STRING","required":true,"description":"URL to open."},
    {"name":"web_page","variableBinding":"NAME","type":"WEB_BROWSER","required":true,"default":"web_page","description":"Variable that receives the web page object.","ui":{"output":true,"order":30}},
    {"name":"silent_running","type":"BOOLEAN","default":false,"description":"Run without activating the browser window.","ui":{"section":"advanced"}},
    {"name":"wait_load_completed","type":"BOOLEAN","default":true,"description":"Wait for page loading to finish.","ui":{"section":"advanced"}},
    {"name":"load_timeout","type":"INTEGER","default":20,"description":"Page load timeout in seconds.","ui":{"section":"advanced"}},
    {"name":"stop_load_if_load_timeout","type":"ENUM","default":"handleExcept","enumValues":["handleExcept","stopLoad"],"description":"Action when page loading times out.","ui":{"section":"advanced"}},
    {"name":"chrome_file_name","type":"STRING","description":"Custom Chrome executable path.","ui":{"section":"advanced"}},
    {"name":"edge_file_name","type":"STRING","description":"Custom Edge executable path.","ui":{"section":"advanced"}},
    {"name":"ie_file_name","type":"STRING","description":"Legacy IE executable path.","ui":{"section":"advanced"}},
    {"name":"bro360_file_name","type":"STRING","description":"Legacy 360 browser executable path.","ui":{"section":"advanced"}},
    {"name":"firefox_file_name","type":"STRING","description":"Legacy Firefox executable path.","ui":{"section":"advanced"}},
    {"name":"arguments","type":"STRING","description":"Extra browser launch arguments.","ui":{"section":"advanced"}}
  ],
  "constraints":{"rejectUnknownParams":true}
}
---

# web.create
