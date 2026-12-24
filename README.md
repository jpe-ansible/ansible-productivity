# ansible-productivity-apps

Ansible playbooks that make productivity apps match a declared configuration. The repository deploys four services:
Vikunja, Zammad and Nautobot in containers, and YouTrack through the web interface of its Hub. Each play passes a
declared configuration to the roles of a public collection.

## Services

`playbooks/site.yml` runs these plays, in this order. Run the playbook with the inventory file: `ansible-playbook -i
inventory/hosts.yml playbooks/site.yml`.

| Play | Tags | Hosts | Role |
| --- | --- | --- | --- |
| Configure the baseline of our guests | none | `vikunja_group`, `zammad_group`, `nautobot_group` | `jacobpevans.platform.baseline` |
| Configure Nautobot IPAM/DCIM | `nautobot` | `nautobot_group` | `jacobpevans.apps.nautobot` |
| Configure Vikunja task management | `vikunja`, `projects`, `collaboration` | `vikunja_group` | `jacobpevans.apps.vikunja` |
| Configure Zammad ITSM | `zammad`, `itsm`, `incident` | `zammad_group` | `jacobpevans.apps.zammad` |
| Report the Vikunja project webhooks | `vikunja_webhook_status` | `vikunja_group` | `jacobpevans.apps.vikunja` |
| Reconcile the Vikunja project webhooks | `vikunja_task_webhooks` | `vikunja_group` | `jacobpevans.apps.vikunja` |
| Send one unsigned delivery to the OpenHands events route | `vikunja_openhands_events_probe` | `vikunja_group` | none |
| Configure YouTrack Hub settings | `youtrack` | `localhost` | `jacobpevans.apps.youtrack` |
| Fail the run if any isolated play recorded a failure | `always` | `localhost` | none |

The three webhook plays and the YouTrack play carry the tag `never` as well, so a run reaches one only with its
own tag. A play that
fails records the failure and lets the next plays run. The last play fails the run when any play recorded a failure.
The root `site.yml` still runs the YouTrack declaration playbook, `playbooks/youtrack.yml`, on its own.

## Requirements

- Ansible 2.17 or later.
- On the controller, the Python libraries `hvac` and `boto3`.
- Access to the object store that holds the declaration document, and to the credential store that holds the
  object-store credentials and the Hub credential of the admin user.

## Install the collections

```sh
ansible-galaxy collection install -r requirements.yml -p .ansible/collections
```

`requirements.yml` pins the `jpe_ansible.youtrack` collection, the `dryvist.homelab` collection that provides the
`inventory_resolve` role, and the `amazon.aws` and `community.hashi_vault` collections. It also pins the collections of
the four service roles and of the guest baseline, and the collections their modules and filters come from.

## Inventory and values

`inventory/hosts.yml` holds the controller and the Python interpreter of the guests. `inventory/load_tofu.yml` loads
the published inventory with the `dryvist.homelab.inventory_resolve` role and adds the containers tagged `vikunja`,
`zammad` and `nautobot` and the virtual machine tagged `openhands`. Managed hosts never live in the static inventory.

| File | Holds |
| --- | --- |
| `inventory/group_vars/all.yml` | The published inventory, `ansible_become`, the ingress domain, the trust bundle for OpenBao clients, |
| | the primary host of the apps PostgreSQL cluster, the port of the HTTP event input and the project that holds the OpenHands task queue. |
| `inventory/group_vars/vikunja_group.yml` | The values the `vikunja` role reads: database, signing secret, service users, webhooks, token switches. |
| `inventory/group_vars/zammad_group.yml` | The values the `zammad` role reads: web and SMTP ports, database, user interface address, tokens. |
| `inventory/group_vars/nautobot_group.yml` | The values the `nautobot` role reads: web port, database, user interface address, backup repository. |

Every secret comes from the credential store at run time. A value that ends in `mandatory(...)` stops the play when
the store did not supply it, rather than rendering an empty credential.

## Environment variables

The plays, the values and the roles look up these names. The repo holds no value for any of them. It holds only the
names.

| Variable | Read by | Purpose |
| --- | --- | --- |
| `TOFU_INVENTORY_S3_URI` | `inventory_resolve` | URI of the object that holds the published inventory. |
| `TOFU_INVENTORY_PATH` | `inventory_resolve` | Local path of a copy of the published inventory. A run on a local copy reads nothing from the store. |
| `TOFU_INVENTORY_TIER_PATHS` | `inventory_resolve` | Paths of further inventory files of the same deployment. |
| `PROXMOX_SSH_KEY_PATH` | `inventory_resolve`, `add_containers`, `add_vms` | Private key file for the connection to a container or a virtual machine. |
| `SSH_KNOWN_HOSTS_FILE` | `inventory_resolve` | File of reviewed host keys that a run pins. |
| `HOME` | `inventory_resolve` | Home directory of the user that runs Ansible. |
| `PROXMOX_SUBDOMAIN` | `all.yml`, `zammad_group.yml`, `nautobot_group.yml`, the four roles, the guest baseline | Ingress domain of every fronted vhost. |
| `POSTGRES_APPS_PRIMARY_HOST` | `all.yml` | Guest that takes the writes of the apps PostgreSQL cluster. Defaults to `postgres-apps`. |
| `BAO_ADDR` | `inventory_resolve`, the four roles, `nautobot_group.yml` | Address of the credential store. |
| `BAO_TOKEN` | `inventory_resolve`, the four roles | Token for the credential store. |
| `BAO_CACERT` | `all.yml` | Trust bundle for OpenBao API clients. |
| `VAULT_TOKEN` | `nautobot_group.yml` | Token for the credential store when `BAO_TOKEN` is empty. |
| `OPENHANDS_AUTOMATION_ORG_ID` | `vikunja_group.yml` | Organization id of the OpenHands events route. |
| `VIKUNJA_AGENT_PROJECT_SETS` | `vikunja` role | JSON object the role merges into the project sets of the agent roles. |
| `DIFY_VIKUNJA_CLERK_ALLOWED_PROJECTS` | `vikunja` role | JSON list of projects the clerk role may reach. |
| `VIKUNJA_DB_PASSWORD`, `VIKUNJA_JWT_SECRET` | `vikunja` role | Database password and signing secret; the values read the credential store instead. |
| `VIKUNJA_ADMIN_PASSWORD` | `vikunja` role | Admin password; the value reads the credential store instead. |
| `VIKUNJA_SVC_MCP_RO_PASSWORD`, `VIKUNJA_SVC_MCP_RW_PASSWORD` | `vikunja` role | MCP service user passwords; the values read the credential store. |
| `VIKUNJA_OPENHANDS_PASSWORD` | `vikunja` role | Password of the OpenHands bot; the value reads the credential store. |
| `VIKUNJA_TASK_WEBHOOK_SECRET`, `VIKUNJA_TASK_EVENTS_PASSWORD` | `vikunja` role | Webhook signing secret; password of the task events identity. |
| `ZAMMAD_DB_PASSWORD`, `ZAMMAD_ADMIN_PASSWORD` | `zammad` role | Database and admin passwords; the values read the credential store. |
| `ZAMMAD_API_TOKEN`, `ZAMMAD_AI_API_TOKEN`, `ZAMMAD_AI_MODEL` | `zammad` role | Tokens of the Hermes agent and the AI account, and the model name. |
| `ZAMMAD_LLM_ROUTER_KEY` | `zammad` role | Key for the LLM router. |
| `ZAMMAD_SPLUNK_API_TOKEN`, `ZAMMAD_NTFY_API_TOKEN`, `ZAMMAD_CRIBL_API_TOKEN` | `zammad` role | Tokens of three service accounts. |

| `NAUTOBOT_EXPORT_S3_ENDPOINT` | `nautobot` role | Endpoint the export is written to. |
| `NAUTOBOT_EXPORT_S3_ACCESS_KEY`, `NAUTOBOT_EXPORT_S3_SECRET_KEY` | `nautobot` role | Key of the account that writes the export. |
| `NAUTOBOT_ONBOARD_LOCATION`, `NAUTOBOT_ONBOARD_PLATFORM`, `NAUTOBOT_ONBOARD_TARGETS` | `nautobot` role | Inputs of a device onboarding run. |
| `NAUTOBOT_ONBOARD_USERNAME`, `NAUTOBOT_ONBOARD_PASSWORD` | `nautobot` role | Login and password of the account that runs a device onboarding run. |
| `NAUTOBOT_SEED_HARDWARE`, `NAUTOBOT_SEED_NETWORKS` | `nautobot` role | Switches of the seed runs for hardware and for networks. |
| `ANSIBLE_PROXMOX_DRIVES`, `ANSIBLE_PROXMOX_HOSTS` | `nautobot` role | Inputs the role reads in its defaults. |
| `TERRAFORM_PROXMOX_SOPS`, `TOFU_UNIFI_FIXED_IPS` | `nautobot` role | Paths the role reads in its defaults. |
| `PROXMOX_NTP_SERVERS` | guest baseline | Comma-separated list of time servers. The roles of the cluster otherwise derive them from the nodes. |
| `YOUTRACK_AGENT_CLERK_TEAM_PROJECTS` | YouTrack Hub play | Comma-separated project keys of the agent clerk teams. |

The variables of the two YouTrack declaration playbooks are listed in their own sections.

## Checks

```sh
ansible-playbook playbooks/site.yml --syntax-check
PROXMOX_SUBDOMAIN=example.test TOFU_INVENTORY_PATH="$PWD/tests/fixtures/inventory.json" \
  ansible-playbook -i inventory/hosts.yml tests/verify_inventory.yml
pytest tests
ansible-lint
yamllint .
markdownlint-cli2
```

The sample inventory under `tests/fixtures/` holds invented names and addresses. The Python tests render the values of
the three groups.

## Declaration document

The playbook reads one JSON or YAML document. Its top-level key is `youtrack`. Each section under `youtrack` uses the
variable names of one role. The file [`examples/youtrack.example.json`](examples/youtrack.example.json) shows the
shape. Its values are invented.

| Key | Role | Holds |
| --- | --- | --- |
| `youtrack.youtrack_url` | all | Base URL of the YouTrack server. |
| `youtrack.bundles` | `jpe_ansible.youtrack.bundles` | The six `bundles_*` lists. Only `bundles_enum` and `bundles_state` are required. |
| `youtrack.custom_fields` | `jpe_ansible.youtrack.custom_fields` | `custom_fields_declared`. |
| `youtrack.link_types` | `jpe_ansible.youtrack.link_types` | `link_types_declared`. |

The role README files list the fields of each entry.

## Environment variables of the four services

The converge playbook, `site.yml`, stops before it contacts a server when a required variable is missing. The repo holds
no value for any of these. It holds only the names. The export playbook's variables are listed in its own section.

| Variable | Required | Purpose |
| --- | --- | --- |
| `TOFU_INVENTORY_S3_URI` | One of the two document variables | URI of the object that holds the declaration document. |
| `TOFU_INVENTORY_PATH` | One of the two document variables | Local path of a copy of the declaration document. |
| `BAO_ADDR` | Yes | Address of the credential store. |
| `BAO_TOKEN` | Yes | Token that may read the object-store credentials and the Hub credential of the admin user. |
| `YOUTRACK_ADMIN_OPENBAO_MOUNT` | Yes | KV version 2 mount that holds the Hub credential of the admin user. |
| `YOUTRACK_ADMIN_OPENBAO_PATH` | Yes | Secret path that holds the Hub credential. |
| `YOUTRACK_ADMIN_OPENBAO_FIELD` | Yes | Field of that secret that holds the permanent token of the admin user. |
| `YOUTRACK_ADMIN_LOGIN` | Yes | Login of the admin user. The play stops unless exactly one Hub user has this login. |
| `YOUTRACK_HUB_URL` | No | Hub REST base URL. Defaults to `<youtrack_url>/hub/api/rest`, with `youtrack_url` from the document. |
| `YOUTRACK_HUB_SERVICE_ID` | No | Hub id of the YouTrack service. Set it to skip the lookup by application name. |

## Run

Run a check first.

```sh
ansible-playbook -i localhost, site.yml --check
```

A `--check` run of the converge playbook creates one temporary permanent token of the admin user and deletes it before
the run ends. It makes no other write: every role runs in check mode and only reports the changes it would make.

Run again without `--check` to apply the declaration. Each run creates one temporary token and deletes it, also when a
role fails. Apart from that token, a run that finds nothing to change writes nothing.

The play mints and deletes the token with the task files `playbooks/tasks/temp_token_mint.yml` and
`playbooks/tasks/temp_token_delete.yml`, which the export playbook includes too. The Hub REST base URL is
`<youtrack_url>/hub/api/rest`, with `youtrack_url` from the document, unless `YOUTRACK_HUB_URL` is set.

## Usage

### Export the server configuration

`playbooks/youtrack_export.yml` writes the configuration of a YouTrack server to one local JSON file. It runs the read-only
`jpe_ansible.youtrack.export` role with a temporary permanent token of the admin user. The play:

1. Reads the Hub credential of the admin user from the credential store.
2. Finds the admin user by login and the YouTrack service in the Hub services list, unless `YOUTRACK_HUB_SERVICE_ID` is set.
3. Creates one permanent token for the admin user, scoped to the YouTrack service.
4. Runs the export role with that token and writes the file.
5. Deletes the token by its id, also when the export fails.

The playbook makes exactly two writes, the create and the delete of its own temporary token. Every other request is a
read. In check mode the play stops before it creates the token, because an export cannot be simulated.

| Variable | Required | Purpose |
| --- | --- | --- |
| `YOUTRACK_URL` | Yes | Base URL of the server, for example `https://youtrack.example.com`. |
| `YOUTRACK_HUB_URL` | No | Hub REST base URL. Defaults to `<YOUTRACK_URL>/hub/api/rest`, the built-in Hub of the server. |
| `BAO_ADDR` | Yes | Address of the credential store. |
| `BAO_TOKEN` | Yes | Token that may read the Hub credential. |
| `YOUTRACK_ADMIN_OPENBAO_MOUNT` | Yes | KV version 2 mount that holds the Hub credential. |
| `YOUTRACK_ADMIN_OPENBAO_PATH` | Yes | Secret path that holds the Hub credential. |
| `YOUTRACK_ADMIN_OPENBAO_FIELD` | Yes | Field of that secret that holds the permanent token of the admin user. |
| `YOUTRACK_ADMIN_LOGIN` | Yes | Login of the admin user. The play stops unless exactly one Hub user has this login. |
| `YOUTRACK_HUB_SERVICE_ID` | No | Hub id of the YouTrack service. Set it to skip the lookup by application name. |
| `YOUTRACK_EXPORT_DEST` | Yes | Path of the JSON file to write. |

```sh
ansible-playbook playbooks/youtrack_export.yml
```

The playbook is not part of `site.yml`. Run it on demand.

## Contributing

Open a pull request against `main`. Keep each commit to one change. Use generic examples only:
`https://youtrack.example.com` and the project short name `DEMO`.

## License

Apache License 2.0. See [LICENSE](LICENSE).
