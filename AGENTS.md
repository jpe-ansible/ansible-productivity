# AI Agents Configuration

Ansible playbook repo. It deploys four services: Vikunja, Zammad and Nautobot in containers, and YouTrack through the
web interface of its Hub. `playbooks/site.yml` loads the published inventory, reads the values under `inventory/` and
passes them to the roles of public collections. The YouTrack playbooks load one declaration document at run time and
pass its sections to the roles of the public `jpe_ansible.youtrack` collection.

## Rules

- Python only for tests under `tests/`. Use Ansible modules, plugins and Jinja for everything else.
- Use generic examples only: `https://youtrack.example.com`, the project short name `DEMO`, and invented names.
- Never write a real host, address, token or declared value into this repo. Read each location from an environment
  variable, and name only the variable in the repo. The names under which our services find their secrets stand in
  `inventory/group_vars/all.yml` and nowhere else.
- Every task that handles a credential sets `no_log: true`.
- Mint and delete the temporary Hub token only through `playbooks/tasks/temp_token_mint.yml` and
  `playbooks/tasks/temp_token_delete.yml`. A playbook includes them and never repeats their tasks. The YouTrack play
  in `playbooks/site.yml` is the exception: its role converges Hub settings with the stored Hub admin token.
- Keep each role's variable names. Pass document sections to roles without renaming or translating them.
- Do not add a second fetch of the document. The `dryvist.homelab.inventory_resolve` role loads it.
