# Cloud-Native 5G Core Integration Lab

[简体中文](README.md) · **English**

An isolated Ubuntu lab that connects a simulated base station (gNB) and user device (UE) to Open5GS and free5GC using UERANSIM. The checks span access signalling, registration, session setup, and an HTTP request through the user plane.

[Architecture](#lab-architecture) · [Open5GS validation](#open5gs-validation) · [free5GC comparison](#free5gc-comparison) · [Quick start](#quick-start)

## Verified experiments

| Check | Open5GS | free5GC |
| --- | --- | --- |
| gNB and UE access | The gNB completed NGAP setup and the simulated UE registered | The gNB completed NGAP setup and the simulated UE registered |
| PDU session | Session setup created the `uesimtun0` UE tunnel | Session setup passed, Web Console showed the UE as `CONNECTED`, and the SMF view displayed a PDU address |
| User plane | HTTP bound to `uesimtun0` returned `open5gs-user-plane-ok` | HTTP bound to the UE tunnel returned `free5gc-user-plane-ok` |
| Control checks | The Ethernet-bound request failed. The wrong DNN was rejected, and restoring `internet` recovered connectivity | The Ethernet-bound request failed |

## Lab architecture

```mermaid
flowchart LR
  UE["UERANSIM UE"] ---|"simulated radio"| G["UERANSIM gNB"]
  G -->|"N2 · NGAP signalling"| A["AMF / core control plane"]
  A -->|"session management"| S["SMF"]
  S -->|"N4 · PFCP"| U["UPF"]
  G -->|"N3 · GTP-U traffic"| U
  U -->|"separate internal data network"| T["Test HTTP service"]
```

The test service is attached only to the internal data network used by the UPF. The user-plane check sends the same request from the same simulated UE through two interfaces, its PDU-session tunnel and its ordinary Ethernet interface. The successful result through the tunnel verifies the data path used in the lab.

## Open5GS validation

**Deployment and test.** Pin the upstream Compose revision, preflight the core, gNB, and UE configuration, then start them in that order. After registration, inspect `uesimtun0` and confirm that the internal service returns `open5gs-user-plane-ok` over that interface. The recorded tunnel address was `192.168.100.3`.

**Authentication diagnosis.** The simulated UE uses `opType: 'OP'`, while the third argument to `open5gs-dbctl add_ue_with_apn` represents OPc. Storing the lab value as OP allowed Open5GS to derive OPc. Registration and session establishment then passed.

**Failure injection.** An unsubscribed DNN returned `DNN_NOT_SUPPORTED_OR_NOT_SUBSCRIBED`. Restoring `internet` recovered the PDU session and user-plane HTTP. The exercise verifies that a registered UE's data session still depends on the subscriber's network configuration.

## free5GC comparison

The same Ubuntu host ran free5GC v4.2.3 images and GTP5G v0.9.5 and repeated the NGAP, registration, session, and HTTP checks. The Web Console shows the running UE, the synthetic subscriber, and the AMF and SMF session fields.

| Simulated UE connected | Synthetic subscriber |
| --- | --- |
| ![The live free5GC Web Console shows the simulated UE as CONNECTED](evidence/screenshots/live/05-free5gc-connected-ue-live.png) | ![The live free5GC Web Console shows the configured synthetic subscriber](evidence/screenshots/live/06-free5gc-subscribers-live.png) |

| AMF registration and session state | SMF session address |
| --- | --- |
| ![The AMF view shows the connection state, DNN, and PDU session ID](evidence/screenshots/live/15-free5gc-pdu-session-live.png) | ![The SMF view shows the PDU address and session ID](evidence/screenshots/live/19-free5gc-smf-address-live.png) |

**UPF startup diagnosis.** On the first attempt Linux could not provide contiguous pages for the GTP5G hash table. The single-UE lab capped the bucket count at the module default of 1,024 and rebuilt it. After the UPF started, restarting the lab SMF cleared its earlier unresolved UPF address. The PFCP association succeeded and the user-plane HTTP check passed.

## Quick start

Run the following from the root of this repository to check the three pinned Compose manifests. The preflight requires Git, Python 3.10+, and the Docker Compose CLI.

```sh
git clone https://github.com/herlesupreeth/docker_open5gs.git ../docker-open5gs
git -C ../docker-open5gs checkout da68435950ae1a761e5d812aace5b6281b855da2
python scripts/preflight.py --upstream ../docker-open5gs
```

In a dedicated Linux lab, configure a synthetic subscriber with the same identity, DNN, and authentication fields as the UE configuration. Start the services from the pinned upstream checkout in this order.

```sh
cd ../docker-open5gs
docker compose -f sa-deploy.yaml up -d
docker compose -f nr-gnb.yaml up -d
docker compose -f nr-ue.yaml up -d
docker compose -f nr-ue.yaml logs --tail=80 nr_ue
```

Check the logs for successful registration and PDU session setup. Inspect the UE tunnel and use it to send an HTTP request to the internal test service. For free5GC, verify that the GTP5G module matches the running Ubuntu kernel.

[Runtime records](evidence/) · [Full screenshot gallery](evidence/live-screens.md) · [Open5GS runbook](docs/runbook.md) · [free5GC deployment notes](docs/free5gc.md) · [Companion networking lab](https://github.com/xiuone2222-coder/ip-network-observability-lab/blob/main/README.en.md)
