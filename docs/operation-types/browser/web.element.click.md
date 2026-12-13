---
{
  "schemaVersion": 1,
  "operationType": "web.element.click",
  "executorClass": "aivane.browser.executor.WebElementClickExecutor",
  "displayName": "Click element (web)",
  "description": "Click a page element.",
  "category": "web.element",
  "platforms": ["browser"],
  "parameters": [
    {"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},
    {"name":"element","type":"WEB_ELEMENT","required":true,"description":"Web element locator or variable."},
    {"name":"simulate","type":"BOOLEAN","default":true,"description":"Simulate a user click.","ui":{"section":"advanced"}},
    {"name":"move_mouse","type":"BOOLEAN","default":false,"description":"Move the mouse before clicking.","ui":{"section":"advanced"}},
    {"name":"clicks","type":"ENUM","default":"click","enumValues":["click","double"],"description":"Click count.","ui":{"section":"advanced"}},
    {"name":"button","type":"ENUM","default":"left","enumValues":["left","right","middle"],"description":"Mouse button.","ui":{"section":"advanced"}},
    {"name":"keys","type":"STRING","default":"null","description":"Modifier keys.","ui":{"section":"advanced"}},
    {"name":"delay_after","type":"DOUBLE","default":1,"description":"Delay after clicking, in seconds.","ui":{"section":"advanced"}},
    {"name":"anchor_type","type":"ENUM","default":"center","enumValues":["center"],"description":"Element anchor point.","ui":{"section":"advanced"}},
    {"name":"sudoku_part","type":"STRING","default":"MiddleCenter","description":"Nine-grid anchor position.","ui":{"section":"advanced"}},
    {"name":"offset_x","type":"INTEGER","default":0,"description":"Horizontal offset.","ui":{"section":"advanced"}},
    {"name":"offset_y","type":"INTEGER","default":0,"description":"Vertical offset.","ui":{"section":"advanced"}},
    {"name":"timeout","type":"INTEGER","default":20,"description":"Timeout in seconds.","ui":{"section":"advanced"}}
  ],
  "constraints":{"rejectUnknownParams":true}
}
---

# web.element.click
