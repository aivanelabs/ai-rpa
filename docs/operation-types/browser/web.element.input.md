---
{
  "schemaVersion": 1,
  "operationType": "web.element.input",
  "executorClass": "aivane.browser.executor.WebElementInputExecutor",
  "displayName": "Fill input box (web)",
  "description": "Enter text into a page input element.",
  "category": "web.element",
  "platforms": ["browser"],
  "parameters": [
    {"name":"browser","type":"WEB_BROWSER","required":true,"description":"Web page object."},
    {"name":"element","type":"WEB_ELEMENT","required":true,"description":"Web element locator or variable."},
    {"name":"text","type":"STRING","required":true,"description":"Text to enter."},
    {"name":"append","type":"BOOLEAN","default":false,"description":"Append rather than clear existing text."},
    {"name":"input_check","type":"BOOLEAN","default":false,"description":"Verify that the field contains the text entered."},
    {"name":"check_value","type":"STRING","description":"Custom expected value (not implemented).","ui":{"visibleWhen":{"param":"input_check","equals":true}}},
    {"name":"retry_times","type":"INTEGER","default":3,"description":"Input retry count."},
    {"name":"simulate","type":"BOOLEAN","default":true,"description":"Legacy simulation switch.","ui":{"section":"advanced"}},
    {"name":"driver_input","type":"BOOLEAN","default":false,"description":"Use driver input.","ui":{"section":"advanced"}},
    {"name":"save_to_clipboard","type":"BOOLEAN","default":false,"description":"Save text to the clipboard.","ui":{"section":"advanced"}},
    {"name":"input_type","type":"ENUM","default":"simulate","enumValues":["simulate","cdp","clipboard","automatic","driver","verified"],"description":"Verified checks a unique CSS field, focuses it by a trusted click, edits once and checks the settled value. Single-line inputs commit with Tab. Rich editors and textareas blur without Tab. Requires expectedUrl and no append. Reopen after saving to verify persistence.","ui":{"section":"advanced"}},
    {"name":"confirmationSelector","type":"STRING","description":"Optional CSS selector for a unique visible form acknowledgement. Without it verified checks field retention only. Check the saved record independently.","ui":{"section":"advanced","visibleWhen":{"param":"input_type","equals":"verified"}}},
    {"name":"confirmationMode","type":"ENUM","enumValues":["text","appeared"],"description":"Use text (default) for a separate preview equal to the entered text, or appeared for a field-specific marker that becomes visible after editing. An already-present marker cannot prove a new edit.","ui":{"section":"advanced","visibleWhen":{"param":"input_type","equals":"verified"}}},
    {"name":"expectedUrl","type":"STRING","description":"Check the exact HTTP(S) origin and path on this tab. Check query and fragment only when provided. Required for verified input."},
    {"name":"center","type":"BOOLEAN","default":false,"description":"Center a unique, unindexed CSS target and require a stable, unobstructed center before typing. Verified input always does this."},
    {"name":"contains_hotkey","type":"BOOLEAN","default":false,"description":"Text contains hotkeys.","ui":{"section":"advanced"}},
    {"name":"force_ime_ENG","type":"BOOLEAN","default":false,"description":"Force English input method.","ui":{"section":"advanced"}},
    {"name":"send_key_delay","type":"INTEGER","default":50,"description":"Delay between key presses in milliseconds.","ui":{"section":"advanced"}},
    {"name":"focus_timeout","type":"INTEGER","default":1000,"description":"Focus timeout in milliseconds.","ui":{"section":"advanced"}},
    {"name":"delay_after","type":"DOUBLE","default":0,"description":"Optional delay in seconds after successful input. Does not retry or verify persistence.","ui":{"section":"advanced"}},
    {"name":"click_before_input","type":"BOOLEAN","default":true,"description":"Click before input.","ui":{"section":"advanced"}},
    {"name":"anchor_type","type":"ENUM","default":"center","enumValues":["center"],"description":"Element anchor point.","ui":{"section":"advanced"}},
    {"name":"sudoku_part","type":"STRING","default":"middleCenter","description":"Nine-grid anchor position.","ui":{"section":"advanced"}},
    {"name":"offset_x","type":"INTEGER","default":0,"description":"Horizontal offset.","ui":{"section":"advanced"}},
    {"name":"offset_y","type":"INTEGER","default":0,"description":"Vertical offset.","ui":{"section":"advanced"}},
    {"name":"timeout","type":"INTEGER","default":20,"description":"Timeout in seconds.","ui":{"section":"advanced"}}
  ],
  "constraints":{"rejectUnknownParams":true}
}
---

# web.element.input
