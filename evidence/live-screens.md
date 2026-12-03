# 实拍图库 / Live screenshots

[中文首页](../README.md) · [English README](../README.en.md) · [全部 PNG / All PNGs](screenshots/live/)

来自运行中的 Open5GS、free5GC 和监控服务。点击图片查看原图。 / Captured from the running Open5GS and free5GC labs and monitoring services. Select an image to open it at full size.

[Open5GS](#open5gs) · [free5GC 终端注册 / Registration](#registration) · [free5GC 会话详情 / Session details](#session-details)

## Open5GS

| 合成订阅用户 / Synthetic subscriber | 核心网组件采集 / Core component targets |
| --- | --- |
| [![Open5GS WebUI 的实验订阅用户 / Synthetic subscriber in Open5GS WebUI](screenshots/live/20-open5gs-lab-subscriber-live.png)](screenshots/live/20-open5gs-lab-subscriber-live.png) | [![AMF、SMF、UPF 采集状态 / AMF, SMF, and UPF scrape health](screenshots/live/21-open5gs-prometheus-targets-live.png)](screenshots/live/21-open5gs-prometheus-targets-live.png) |

| 会话监控 / Session metrics | 用户面 HTTP / User-plane HTTP |
| --- | --- |
| [![Grafana 中实际注册终端和会话数量 / Live registration and session counts in Grafana](screenshots/live/22-open5gs-grafana-session-monitor-live.png)](screenshots/live/22-open5gs-grafana-session-monitor-live.png) | [![终端隧道上的实际 HTTP 响应 / Actual HTTP response through the UE tunnel](screenshots/live/23-open5gs-user-plane-http-live.png)](screenshots/live/23-open5gs-user-plane-http-live.png) |

## Registration

| 模拟终端连接 / Simulated UE connection | 实验订阅用户 / Lab subscriber |
| --- | --- |
| [![UERANSIM 模拟终端为 CONNECTED / The UERANSIM UE is CONNECTED](screenshots/live/05-free5gc-connected-ue-live.png)](screenshots/live/05-free5gc-connected-ue-live.png) | [![合成测试订阅用户与 PLMN / Synthetic subscriber and lab PLMN](screenshots/live/06-free5gc-subscribers-live.png)](screenshots/live/06-free5gc-subscribers-live.png) |

## Session details

| AMF 终端详情 / AMF UE details | SMF 会话地址 / SMF session address |
| --- | --- |
| [![AMF 中的控制面连接状态、DNN 和会话编号 / AMF connection state, DNN, and PDU session ID](screenshots/live/15-free5gc-pdu-session-live.png)](screenshots/live/15-free5gc-pdu-session-live.png) | [![SMF 控制台中的 PDU 地址与会话编号 / PDU address and session ID in the SMF view](screenshots/live/19-free5gc-smf-address-live.png)](screenshots/live/19-free5gc-smf-address-live.png) |
