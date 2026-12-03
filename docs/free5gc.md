# free5GC comparison

On Ubuntu, the simulated base station completed NGAP setup, the simulated subscriber registered and brought up a PDU session, and a request bound to the UE tunnel reached an HTTP service on a separate internal data network. The request to that service failed when bound to the UE's ordinary Ethernet interface. [Verification record](../evidence/free5gc-verification.json) · [Screenshot](../evidence/screenshots/free5gc-sa.png)

The deployment uses [free5GC Compose revision `887b9a1`](https://github.com/free5gc/free5gc-compose/tree/887b9a139643715190cc481df0654e84256ecbe7), free5GC v4.2.3 images and GTP5G v0.9.5 built against the Ubuntu VM's active kernel. The [override](../free5gc/free5gc.safe.override.yaml) keeps the web console off published ports and adds an internal data network for the HTTP test.

The initial UPF startup failed when Linux could not provide contiguous pages for the requested GTP5G hash table. The single-UE run capped the bucket count at the module's default of 1,024 and rebuilt the module. After the UPF was healthy, restarting the lab SMF cleared its earlier unresolved UPF address and returned a PFCP Association Setup Accepted response. [Upstream GTP5G link initialization](https://github.com/free5gc/gtp5g/blob/v0.9.5/src/gtpu/link.c)
