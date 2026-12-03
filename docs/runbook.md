# Linux SA Lab Runbook

[简体中文](runbook.zh-CN.md) · **English** · [Project overview](../README.en.md)

## Prepare

Use a dedicated Linux lab host running the Docker engine and Compose, with an isolated lab network. Check upstream's host requirements, image preparation, and network setup at the pinned revision.

1. Clone the upstream repository at the revision in [UPSTREAM_REVISION](../UPSTREAM_REVISION).
2. Run [preflight](../README.en.md#quick-start) to validate the three Compose files.
3. Build the matching Open5GS and UERANSIM images or use the upstream images. Record the image digests used for the run, especially if using upstream moving tags.
4. Configure a test subscriber in the isolated lab. Confirm the test identity and data network name (DNN) match the UE file. Confirm the gNB and AMF use matching lab network settings and the intended PLMN.

## Start and verify

In the pinned upstream checkout, follow its [5G SA deployment sequence](https://github.com/herlesupreeth/docker_open5gs/blob/da68435950ae1a761e5d812aace5b6281b855da2/README.md#5g-sa-deployment):

```sh
docker compose -f sa-deploy.yaml up -d
docker compose -f sa-deploy.yaml ps
docker compose -f nr-gnb.yaml up -d
docker compose -f nr-gnb.yaml logs --tail=80 nr_gnb
docker compose -f nr-ue.yaml up -d
docker compose -f nr-ue.yaml logs --tail=80 nr_ue
```

Record whether the gNB attaches, whether the UE registers, and whether a PDU session creates the expected UE interface. Then send a request from that UE interface to a lab-local test service. Use [the acceptance matrix](test-matrix.md) for what to capture.

In the recorded run, both Docker networks were internal and the Compose services did not publish host ports. The HTTP test service connected only to the data network with the UPF. The UE connected to the simulated access network and reached the service through `uesimtun0`. [Recorded image digests and assertions](../evidence/sa-verification.json)

## Diagnose by layer

| Symptom | First check |
| --- | --- |
| gNB fails to attach | gNB and AMF lab addresses, routes, N2 reachability, and logs on each side. |
| gNB attaches, UE registration fails | Test subscriber identity and matching PLMN and authentication settings in the lab. |
| Registration succeeds, traffic fails | PDU session status, selected DNN, UE interface address, N3 and UPF routing. |

The pinned UERANSIM template sets `opType: 'OP'`, while `open5gs-dbctl add_ue_with_apn` treats its third argument as OPc. In the recorded run, the simulator's OP value initially landed in the subscriber's OPc field. Storing that value as OP let Open5GS derive OPc during authentication. The next registration and PDU session succeeded. [Open5GS subscriber authentication code](https://github.com/open5gs/open5gs/blob/f87da61/src/udr/nudr-handler.c)

## Shut down

From the same upstream checkout, stop the UE and gNB before stopping the core.

```sh
docker compose -f nr-ue.yaml down
docker compose -f nr-gnb.yaml down
docker compose -f sa-deploy.yaml down
```
