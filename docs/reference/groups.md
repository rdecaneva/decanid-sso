# Groups and permissions

Orbit, Game Stats and the MTG dev site use decanID. MTG production still uses its local account system.

| Group | Permission |
| --- | --- |
| `decanid-admins` | Shared administration for apps that recognize it; no Orbit privileges |
| `orbit-admins` | Orbit administration and game hosting |
| `orbit-users` | General Orbit access, without administration |
| `mtg-dev-admin` | MTG dev administration |
| `mtg-dev-user` | General MTG dev access, without administration |
| `mtg-tabletop-admins` | MTG dev administration |
| `mtg-tabletop-users` | General MTG dev access, without administration |
| `stats-admins` | Game Stats administration |
| `stats-users` | General Game Stats access, without administration |
| `decanid-users` | General decanID enrollment membership; does not independently grant app access |

- These groups do not grant Authentik administration.
- Only `orbit-admins` grants Orbit administration and game hosting.
- General Orbit access is granted by `orbit-users`; verified enrollment adds that group.
- `decanid-admins` grants no Orbit access or administration by itself.
- Subsequent provisioning preserves manual memberships.
- Existing games remain editable by their hosts after hosting permission is removed.

To change membership, see [How to manage app access groups](../how-to/manage-app-groups.md).
