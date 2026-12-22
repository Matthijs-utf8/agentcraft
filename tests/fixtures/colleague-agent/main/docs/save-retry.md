# Design note: retry when SharePoint throttles

Agreed on 9 December.

- `Create_file` and `Create_link` get an exponential retry policy: 4 times, first wait 5 seconds, at most 1 minute.
- Only on 429 and 5xx. Other errors go to the user at once.
- After the last attempt the topic says that saving failed and offers the text in the chat. It never says "ready".
- A retry must not create a second file with the same name.
