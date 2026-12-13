---
{"schemaVersion":1,"operationType":"web.element.press_key","executorClass":"aivane.browser.executor.WebElementPressKeyExecutor","displayName":"Press key (web)","description":"Focus a web element and press one key, such as Enter or Tab.","category":"web.element","platforms":["browser"],"parameters":[{"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},{"name":"element","type":"WEB_ELEMENT","required":true,"description":"Web element that receives the key."},{"name":"key","type":"STRING","required":true,"default":"Enter","description":"Key name or one printable character."},{"name":"timeout","type":"INTEGER","default":20,"description":"Timeout in seconds."}],"constraints":{"rejectUnknownParams":true}}
---

# web.element.press_key
