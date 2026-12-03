# Test Matrix

The validation records come from the Compose preflight and the Ubuntu runtime checks.

| ID | Check | Evidence to keep | Status |
| --- | --- | --- | --- |
| CFG-01 | Pinned core, gNB and UE Compose files parse | [Preflight JSON](../evidence/preflight.json) | Pass |
| SA-01 | gNB connects to the core on the simulated network | [NGAP setup assertion](../evidence/sa-verification.json) | Pass |
| SA-02 | Simulated UE completes registration | [UE registration assertion](../evidence/sa-verification.json) | Pass |
| SA-03 | UE establishes a PDU session | [Session assertion and UE interface address](../evidence/sa-verification.json) | Pass |
| SA-04 | UE sends data to a lab-local test service | [HTTP response through the UE tunnel and Ethernet control](../evidence/sa-verification.json) | Pass |
| SA-05 | A deliberately mismatched lab DNN is detected, then corrected | [DNN rejection and successful recovery](../evidence/sa-wrong-dnn.json) | Pass |

After a successful run, add the runtime revision, image digests, timestamps, and redacted excerpts. For shareable captures, use only simulated identities and omit credentials and unrelated traffic.
