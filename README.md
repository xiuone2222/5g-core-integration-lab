# Cloud-Native 5G Core Integration Lab

A reproducible starting point for integrating Open5GS with a simulated base station and user device using UERANSIM. The lab is planned for an isolated Linux environment with a simulated subscriber and no operational telecom network.

The upstream revision is pinned and its three Docker Compose manifests passed static validation. A deployed 5G core, UE registration, PDU session establishment, and user-plane traffic are awaiting runtime validation.

[中文说明](docs/README.zh-CN.md) · [Linux runbook](docs/runbook.md) · [Acceptance tests](docs/test-matrix.md) · [Actual preflight report](evidence/preflight.json)

## Architecture

```mermaid
flowchart LR
  UE["UERANSIM UE"] ---|"simulated radio"| G["UERANSIM gNB"]
  G ---|"N2 · NGAP"| A["Open5GS AMF"]
  G ---|"N3 · GTP-U"| U["Open5GS UPF"]
  A -->|"control-plane services"| S["SMF and other core services"]
  S -->|"session control"| U
  U --> T["Local test service"]
```

Check access and session signalling separately from data forwarding. An accepted registration proves that the UE attached. A successful PDU session and a request sourced from the UE's simulated interface provide separate evidence.

## Validate the pinned manifests

Requirements are Git, Python 3.10+, and the Docker Compose CLI. This step only checks configuration syntax and interpolation, so it can also run on Windows with Docker Engine stopped.

```sh
git clone https://github.com/herlesupreeth/docker_open5gs.git ../docker-open5gs
git -C ../docker-open5gs checkout da68435950ae1a761e5d812aace5b6281b855da2
python scripts/preflight.py --upstream ../docker-open5gs
```

## Next milestones

- Deploy the SA core and UERANSIM in an isolated Linux lab.
- Record gNB attachment, UE registration and session creation.
- Verify traffic from the UE interface reaches a lab-local service. Save redacted logs and capture details.
- Compare the same baseline with free5GC, then evaluate the K3s/Helm deployment. DevStack is a separate infrastructure extension.

## Upstream

[Open5GS](https://open5gs.org/open5gs/docs/guide/01-quickstart/) provides the core network functions. [UERANSIM](https://github.com/aligungr/UERANSIM/wiki/Configuration) provides the simulated access side. [docker_open5gs](https://github.com/herlesupreeth/docker_open5gs) provides the Compose files and is used at the revision in [UPSTREAM_REVISION](UPSTREAM_REVISION).

