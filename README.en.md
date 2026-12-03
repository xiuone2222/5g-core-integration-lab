# Cloud-Native 5G Core Integration Lab

[简体中文](README.md) · **English**

An isolated Ubuntu lab that connects a simulated base station (gNB) and user device (UE) to Open5GS and free5GC using UERANSIM. The exercises verify radio-node attachment, UE registration, PDU session setup, and HTTP connectivity through the user plane.

[Live gallery · 4 screenshots](evidence/live-screens.md) · [Verified experiments](#verified-experiments) · [Quick start](#quick-start) · [Companion network operations lab](https://github.com/xiuone2222-coder/ip-network-observability-lab/blob/main/README.en.md)

[![Live free5GC Web Console showing the simulated UE connected](evidence/screenshots/live/05-free5gc-connected-ue-live.png)](evidence/live-screens.md#registration)

## Verified experiments

| Exercise | Observed result | Evidence |
| --- | --- | --- |
| Open5GS end-to-end access | The gNB completed NGAP setup, the UE registered, and a PDU session came up. An HTTP request bound to `uesimtun0` reached a service on a separate internal network. The Ethernet-bound control request failed. | [Runtime record](evidence/sa-verification.json) |
| Open5GS failure and recovery | An unsubscribed DNN (data network name) returned `DNN_NOT_SUPPORTED_OR_NOT_SUBSCRIBED`. Restoring `internet` restored HTTP connectivity. | [Failure and recovery record](evidence/sa-wrong-dnn.json) |
| free5GC comparison | The same Ubuntu host verified NGAP, registration, a PDU session, and user-plane HTTP. The Web Console showed the simulated UE as `CONNECTED` and displayed its session address in the SMF view. | [Reproduction notes](docs/free5gc.md) · [Runtime record](evidence/free5gc-verification.json) · [Live SMF view](evidence/screenshots/live/19-free5gc-smf-address-live.png) |

## Architecture

```mermaid
flowchart LR
  UE["UERANSIM UE"] ---|"simulated radio"| G["UERANSIM gNB"]
  G -->|"N2 · NGAP signalling"| A["AMF / core control plane"]
  A -->|"session management"| S["SMF"]
  S -->|"N4 · PFCP"| U["UPF"]
  G -->|"N3 · GTP-U traffic"| U
  U -->|"internal data network"| T["Test HTTP service"]
```

## Quick start

Use Git, Python 3.10+, and the Docker Compose CLI to validate the three pinned Compose files. Run the following from the root of this repository. Preflight checks the configuration without starting the services.

```sh
git clone https://github.com/herlesupreeth/docker_open5gs.git ../docker-open5gs
git -C ../docker-open5gs checkout da68435950ae1a761e5d812aace5b6281b855da2
python scripts/preflight.py --upstream ../docker-open5gs
```

For the full lab, use a dedicated Ubuntu host or another Linux host that meets the upstream requirements. Start the core, simulated gNB, and simulated UE in that order, then check session setup and HTTP traffic. [Linux runbook](docs/runbook.md) · [Acceptance matrix](docs/test-matrix.md) · [Compose preflight record](evidence/preflight.json)

The upstream projects provide the core implementation, the simulated radio access, and the Compose deployment. [Open5GS](https://open5gs.org/open5gs/docs/guide/01-quickstart/) · [UERANSIM](https://github.com/aligungr/UERANSIM/wiki/Configuration) · [docker_open5gs](https://github.com/herlesupreeth/docker_open5gs) · [Pinned deployment revision](UPSTREAM_REVISION)
