# ansible-productivity-apps

Ansible playbooks that make productivity apps match a declared configuration. The repository deploys six services:
Vikunja, Zammad, Nautobot, Leantime and Homebox in containers, and YouTrack through the web interface of its Hub. Each play passes
its values to a role of a public collection.

## Services

`playbooks/site.yml` loads the inventory and then runs these plays, in this order. Run it with the inventory file:
`ansible-playbook -i inventory/hosts.yml playbooks/site.yml`.

| Play | Tags | Hosts | Role |
| --- | --- | --- | --- |
| Configure the baseline of our guests | none | the five guest groups | `jacobpevans.platform.baseline` |
| Read the private values of our services | `always` | `localhost` and the groups of all but Homebox | `dryvist.homelab.openbao_secrets` |
| Configure Nautobot IPAM/DCIM | `nautobot` | `nautobot_group` | `jacobpevans.apps.nautobot` |
| Configure Vikunja task management | `vikunja`, `projects`, `collaboration` | `vikunja_group` | `jacobpevans.apps.vikunja` |
| Configure Zammad ITSM | `zammad`, `itsm`, `incident` | `zammad_group` | `jacobpevans.apps.zammad` |
| Configure Leantime project management | `leantime`, `projects`, `collaboration` | `leantime_group` | `jacobpevans.apps.leantime` |
| Configure Homebox home inventory | `homebox` | `homebox_group` | `jacobpevans.homebox.homebox` |
| Report the Vikunja project webhooks | `vikunja_webhook_status` | `vikunja_group` | `jacobpevans.apps.vikunja` |
| Reconcile the Vikunja project webhooks | `vikunja_task_webhooks` | `vikunja_group` | `jacobpevans.apps.vikunja` |
| Send one unsigned delivery to the OpenHands events route | `vikunja_openhands_events_probe` | `vikunja_group` | none |
| Configure YouTrack Hub settings | `youtrack` | `localhost` | `jacobpevans.apps.youtrack` |
| Fail the run if any isolated play recorded a failure | `always` | `localhost` | none |

The values play escalates nothing and covers every group a service play uses. The three webhook plays and the YouTrack
play also carry `never`, so a run reaches one only with its own tag. A failing play records its failure and the next
plays run; the last play fails the run when any recorded one. The root `site.yml` runs the declaration playbook
`playbooks/youtrack.yml` on its own.

## Requirements

- Ansible 2.17 or later.
- On the controller, the Python libraries `hvac` and `boto3`.
- Access to the object store that holds the declaration document, and to the credential store that holds the
  object-store credentials and the Hub credential of the admin user.

## Install the collections

```sh
ansible-galaxy collection install -r requirements.yml -p .ansible/collections
```

It pins the collections of the declaration playbook, the service roles and the guest baseline. Our own collections
follow their `v0` tag, which moves only with a reviewed release.

## Inventory and values

`inventory/hosts.yml` holds the controller and the Python interpreter of the guests. Managed hosts never live in the
static inventory: `inventory/load_tofu.yml` loads the published inventory with the `dryvist.homelab.inventory_resolve`
role and adds the containers tagged `vikunja`, `zammad`, `nautobot`, `leantime` and `homebox` and the virtual machine
tagged `openhands`, each into its own group.

| File | Holds |
| --- | --- |
| `all.yml` | Published inventory, `ansible_become`, ingress domain, sign-in host, OpenBao trust bundle, PostgreSQL primary, event port, OpenHands project. |
| `vikunja_group.yml` | Values the `vikunja` role reads: database, signing secret, service users, webhooks, token switches. |
| `zammad_group.yml` | Values the `zammad` role reads: web and SMTP ports, database, user interface address, tokens. |
| `nautobot_group.yml` | Values the `nautobot` role reads: web port, database, user interface address, backup repository. |
| `homebox_group.yml` | Values the `homebox` role reads: database, sign-up flag, API key, backup repositories. |
| `leantime_group.yml` | Its database, session and sign-in secrets. |

Every secret comes from the credential store at run time. A value that ends in `mandatory(...)` stops the play when
the store did not supply it, rather than rendering an empty credential.

## Environment variables

The inventory, values, plays, loader and roles look up the names below; the repo holds the names only.
In `Read by`, `loader` is `dryvist.homelab.inventory_resolve`, `baseline` the guest baseline, `playbooks` both YouTrack
playbooks, and `role` and `values` those of the service in the name. `Required`: `yes` stops
the run when unset, `no` has a default, `secret` means the value is required but comes from the credential store, so
the name is its environment override; a lower-case name is that value's field in the apps bundle.

| Variable | Read by | Required | Purpose |
| --- | --- | --- | --- |
| `TOFU_INVENTORY_S3_URI` | loader, `youtrack.yml` | one of two | Object that holds the published inventory, and the declaration document. |
| `TOFU_INVENTORY_PATH` | loader, `youtrack.yml` | one of two | Local copy of both; a run on it reads nothing from the store. |
| `TOFU_INVENTORY_TIER_PATHS` | loader | no | Further inventory files of the same deployment. |
| `PROXMOX_SSH_KEY_PATH` | loader | no | Private key to reach a container or a virtual machine. |
| `SSH_KNOWN_HOSTS_FILE`, `HOME` | loader | no | Reviewed host keys a run pins; home directory of the user that runs Ansible. |
| `PROXMOX_SUBDOMAIN` | values, roles, baseline | yes | Ingress domain of every fronted vhost; an empty one fails the play. |
| `POSTGRES_APPS_PRIMARY_HOST` | `all.yml` | no | Apps PostgreSQL write guest. Defaults to `postgres-apps`. |
| `BAO_ADDR` | loader, roles, `nautobot_group.yml`, playbooks | yes | Address of the credential store. |
| `BAO_TOKEN` | loader, roles, playbooks | yes | Token for the credential store. |
| `VAULT_TOKEN` | `nautobot_group.yml` | no | Token for the credential store when `BAO_TOKEN` is empty. |
| `BAO_CACERT` | `all.yml` | no | OpenBao trust bundle; defaults to `/etc/ssl/certs/ca-certificates.crt`. |
| `OPENHANDS_AUTOMATION_ORG_ID` | `vikunja_group.yml` | no | Organization of the OpenHands events route; without it no such webhook row. |
| `VIKUNJA_AGENT_PROJECT_SETS` | `vikunja` role | no | Project sets the role merges into the agent roles. |
| `DIFY_VIKUNJA_CLERK_ALLOWED_PROJECTS` | `vikunja` role | no | Projects the clerk role may reach. |
| `VIKUNJA_DB_PASSWORD`, `VIKUNJA_JWT_SECRET`, `VIKUNJA_ADMIN_PASSWORD` | values, role | secret | Database password, signing secret, admin password. |
| `VIKUNJA_SVC_MCP_RO_PASSWORD`, `VIKUNJA_SVC_MCP_RW_PASSWORD`, `svc_mcp_clerk_password` | values, role | secret | Passwords of the three MCP service users. |
| `VIKUNJA_OPENHANDS_PASSWORD`, `OPENHANDS_LOGIN_PASSWORD` | values, role | secret | Password of the OpenHands bot user. |
| `VIKUNJA_OIDC_CLIENT_SECRET` | values, role | secret | Vikunja's client secret at the central sign-in. |
| `VIKUNJA_TASK_WEBHOOK_SECRET`, `VIKUNJA_TASK_EVENTS_PASSWORD` | role | secret | Webhook signing secret; task events identity password. |
| `ZAMMAD_DB_PASSWORD`, `ZAMMAD_ADMIN_PASSWORD` | values, role | secret | Database and admin passwords. |
| `ZAMMAD_API_TOKEN`, `ZAMMAD_AI_API_TOKEN`, `ZAMMAD_AI_MODEL`, `ZAMMAD_LLM_ROUTER_KEY` | values, role | secret | Hermes, AI and router tokens; model name. |
| `ZAMMAD_SPLUNK_API_TOKEN`, `ZAMMAD_NTFY_API_TOKEN`, `ZAMMAD_CRIBL_API_TOKEN` | values, role | secret | Tokens of three service accounts. |
| `ZAMMAD_TRIAGE_API_TOKEN`, `ZAMMAD_CLERK_API_TOKEN` | values, role | secret | Tokens of the triage and clerk service accounts. |
| `NAUTOBOT_EXPORT_S3_BUCKET`, `NAUTOBOT_EXPORT_S3_ENDPOINT` | values, role | no | Bucket and endpoint of the export; the role holds the bucket's default. |
| `NAUTOBOT_EXPORT_S3_ACCESS_KEY`, `NAUTOBOT_EXPORT_S3_SECRET_KEY` | role | secret | Key of the account that writes the export. |
| `NAUTOBOT_DB_PASSWORD`, `NAUTOBOT_SUPERUSER_PASSWORD` | values, role | secret | Database and superuser passwords. |
| `NAUTOBOT_OIDC_CLIENT_SECRET`, `secret_key` | values, role | secret | Sign-in secret; the Django `SECRET_KEY`. |
| `NAUTOBOT_ONBOARD_LOCATION`, `NAUTOBOT_ONBOARD_PLATFORM`, `NAUTOBOT_ONBOARD_TARGETS` | role | no | Inputs of a device onboarding run. |
| `NAUTOBOT_ONBOARD_USERNAME`, `NAUTOBOT_ONBOARD_PASSWORD` | role | secret | Login of the account that runs the onboarding. |
| `NAUTOBOT_SEED_HARDWARE`, `NAUTOBOT_SEED_NETWORKS` | role | no | Switches of the seed runs for hardware and for networks. |
| `ANSIBLE_PROXMOX_DRIVES`, `ANSIBLE_PROXMOX_HOSTS`, `TERRAFORM_PROXMOX_SOPS`, `TOFU_UNIFI_FIXED_IPS` | role | no | Inputs and paths in the role defaults. |
| `PROXMOX_NTP_SERVERS` | baseline | no | Time servers; the cluster roles otherwise derive them from the nodes. |
| `YOUTRACK_AGENT_CLERK_RESTRICTED_PROJECTS` | `site.yml` | no | Comma-separated keys of the projects in which the agent clerk also sees restricted issues. |
| `YOUTRACK_HUB_ADMIN_TOKEN` | `site.yml` | secret | Hub token of the admin user that the YouTrack play converges with. |
| `YOUTRACK_URL` | `youtrack_export.yml` | yes | Base URL of the server. |
| `YOUTRACK_HUB_URL` | playbooks | no | Hub REST base URL. Defaults to `<youtrack_url>/hub/api/rest`. |
| `YOUTRACK_HUB_SERVICE_ID` | `temp_token_mint.yml`, export | no | Hub id of the service; skips the lookup by application name. |
| `YOUTRACK_ADMIN_OPENBAO_MOUNT`, `YOUTRACK_ADMIN_OPENBAO_PATH`, `YOUTRACK_ADMIN_OPENBAO_FIELD` | playbooks | yes | Where the admin Hub credential lives. |
| `YOUTRACK_ADMIN_LOGIN` | playbooks | yes | Admin login. The play stops unless exactly one Hub user has it. |
| `YOUTRACK_EXPORT_DEST` | `youtrack_export.yml` | yes | Path of the JSON file to write. |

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

`tests/verify_inventory.yml` renders the values of the four
groups and the defaults of their roles. The Python tests check the order, isolation and tags of the plays.

## Declaration document

The playbook reads one JSON or YAML document whose top-level key is `youtrack`. Each section uses the variable names of
one role, whose README lists the fields of each entry. [`examples/youtrack.example.json`](examples/youtrack.example.json)
shows the shape with invented values.

| Key | Role | Holds |
| --- | --- | --- |
| `youtrack.youtrack_url` | all | Base URL of the YouTrack server. |
| `youtrack.bundles` | `jpe_ansible.youtrack.bundles` | The six `bundles_*` lists. Only `bundles_enum` and `bundles_state` are required. |
| `youtrack.custom_fields` | `jpe_ansible.youtrack.custom_fields` | `custom_fields_declared`. |
| `youtrack.link_types` | `jpe_ansible.youtrack.link_types` | `link_types_declared`. |

## Run the declaration playbook

Run `ansible-playbook -i localhost, site.yml --check` first: every role then reports only the changes it would make,
and the play still creates and deletes one temporary permanent token of the admin user. Run again without `--check` to
apply the declaration. Each run creates and deletes that token, also when a role fails; apart from it, a run that finds
nothing to change writes nothing. `playbooks/tasks/temp_token_mint.yml` and `playbooks/tasks/temp_token_delete.yml` do
both, and the export playbook includes them too.

## Usage

### Export the server configuration

`playbooks/youtrack_export.yml` writes the configuration of a YouTrack server to one local JSON file with the read-only
`jpe_ansible.youtrack.export` role. It reads the admin Hub credential from the store, finds the admin login and the
YouTrack service unless `YOUTRACK_HUB_SERVICE_ID` is set, creates one token scoped to that service, exports with it,
and deletes it by id, also when the export fails. Those two writes are the only ones; every other request is a read. In
check mode the play stops before the token is created. `site.yml` does not include it; run it on demand.

```sh
ansible-playbook playbooks/youtrack_export.yml
```

## Contributing

Open a pull request against `main`. Keep each commit to one change. Use generic examples only:
`https://youtrack.example.com` and the project short name `DEMO`.

## License

Apache License 2.0. See [LICENSE](LICENSE).
