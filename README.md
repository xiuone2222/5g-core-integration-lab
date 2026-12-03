# Cloud-Native 5G Core Integration Lab

A Linux integration lab that connects Open5GS to a simulated base station and user device using UERANSIM. The lab uses an isolated Docker network and a synthetic subscriber.

The upstream revision is pinned and its three Docker Compose manifests passed static validation. On Ubuntu, the simulated base station completed NGAP setup, the simulated UE registered and established a PDU session, and an HTTP request through its tunnel reached a service on a separate internal data network. The request failed when bound to the UE's Ethernet interface. [Runtime acceptance record](evidence/sa-verification.json)

[中文说明](docs/README.zh-CN.md) · [Live free5GC screenshots](evidence/live-screens.md) · [Linux runbook](docs/runbook.md) · [Acceptance tests](docs/test-matrix.md) · [Actual preflight report](evidence/preflight.json)

[![The live free5GC Web Console showing the simulated UE connected](evidence/screenshots/live/05-free5gc-connected-ue-live.png)](evidence/live-screens.md)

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

## Related exercises

- [free5GC comparison](docs/free5gc.md) verifies the same NGAP, registration, PDU session and HTTP milestones on the same Ubuntu lab host.
- [K3s and GitOps](https://github.com/xiuone2222-coder/ip-network-observability-lab) cover deploy, upgrade, rollback, and Git synchronization of a standalone demo workload.

## Upstream

[Open5GS](https://open5gs.org/open5gs/docs/guide/01-quickstart/) provides the core network functions. [UERANSIM](https://github.com/aligungr/UERANSIM/wiki/Configuration) provides the simulated access side. [docker_open5gs](https://github.com/herlesupreeth/docker_open5gs) provides the Compose files and is used at the revision in [UPSTREAM_REVISION](UPSTREAM_REVISION).
