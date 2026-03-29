Store local recipient files here.

- `private_recipients.example.json` is the safe template that can be committed.
- `private_recipients.json` is the real local recipient list and is ignored by git.

The application loads `private_recipients.json` first, and falls back to the example file if the private file does not exist.
