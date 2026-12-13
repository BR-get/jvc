# Identity

Identity priority:

1. Call override (`--author` or API author fields)
2. Repository identity (`.jvav-comments/config.json`)
3. Global identity

Every Comment stores an author snapshot (`id` and `name`) at creation time. This keeps historical comments stable when configuration changes.

Author fields are attribution, not authentication.
