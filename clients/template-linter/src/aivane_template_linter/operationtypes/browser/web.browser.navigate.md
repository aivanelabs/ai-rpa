---
{"schemaVersion":1,"operationType":"web.browser.navigate","executorClass":"aivane.browser.executor.WebBrowserNavigateExecutor","displayName":"Navigate web page","description":"Open a URL, go back or forward, or reload a web page.","category":"web","platforms":["browser"],"parameters":[{"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},{"name":"mode","type":"ENUM","required":true,"default":"url","enumValues":["url","back","forward","reload"],"description":"Navigation action."},{"name":"url","type":"STRING","description":"Destination URL.","ui":{"visibleWhen":{"param":"mode","equals":"url"}}},{"name":"wait_until","type":"ENUM","default":"load","enumValues":["load","domcontentloaded","none"],"description":"Page readiness milestone."}],"constraints":{"conditionalRequired":[{"conditionParam":"mode","conditionValue":"url","requiredParams":["url"]}],"rejectUnknownParams":true}}
---

# web.browser.navigate
