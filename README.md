# 云化 5G 核心网集成实验

**简体中文** · [English](README.en.md)

在隔离的 Ubuntu 实验环境里，用 UERANSIM 模拟基站（gNB）和终端（UE），分别接入 Open5GS 和 free5GC。验收从接入信令一直覆盖到终端经用户面访问内部 HTTP 服务。

[架构](#实验架构) · [Open5GS 验收](#open5gs-验收) · [free5GC 对照](#free5gc-对照实验) · [快速复现](#快速复现)

## 实验与验收

| 验收点 | Open5GS | free5GC |
| --- | --- | --- |
| 基站与终端接入 | gNB 完成 NGAP 接入，模拟 UE 注册成功 | gNB 完成 NGAP 接入，模拟 UE 注册成功 |
| PDU 会话 | 会话建立并生成终端隧道 `uesimtun0` | 会话建立，Web Console 显示 UE 为 `CONNECTED`，SMF 页面显示 PDU 地址 |
| 用户面 | 绑定 `uesimtun0` 的 HTTP 请求返回 `open5gs-user-plane-ok` | 绑定终端隧道的 HTTP 请求返回 `free5gc-user-plane-ok` |
| 对照验证 | 绑定普通网口的同一请求失败。错误 DNN 被拒绝，恢复 `internet` 后访问恢复 | 绑定普通网口的同一请求失败 |

## 实验架构

```mermaid
flowchart LR
  UE["UERANSIM 模拟终端"] ---|"模拟无线连接"| G["UERANSIM 模拟基站"]
  G -->|"N2 · NGAP 信令"| A["AMF / 核心网控制面"]
  A -->|"会话管理"| S["SMF"]
  S -->|"N4 · PFCP"| U["UPF"]
  G -->|"N3 · GTP-U 用户流量"| U
  U -->|"独立内部数据网络"| T["测试 HTTP 服务"]
```

测试服务只接入 UPF 所在的内部数据网络。用户面验收采用同一个 URL、同一台模拟终端和两种出口接口，分别从终端隧道与普通网口发起请求。这样可以确认成功的 HTTP 请求走的是实验中的 PDU 会话路径。

## Open5GS 验收

**部署和测试。** 固定上游 Compose 版本，先预检核心网、gNB 和 UE 的三份配置，再按顺序启动。注册成功后检查 `uesimtun0`，并确认通过该接口访问内部 HTTP 服务时返回 `open5gs-user-plane-ok`。本轮记录的终端隧道地址是 `192.168.100.3`。

**鉴权排查。** 模拟终端配置使用 `opType: 'OP'`，而 `open5gs-dbctl add_ue_with_apn` 的第三个参数表示 OPc。将实验值存入正确的 OP 字段后，Open5GS 派生 OPc，终端注册和 PDU 会话均通过。

**故障注入。** 把终端的 DNN 改为未订阅的名称，终端收到 `DNN_NOT_SUPPORTED_OR_NOT_SUBSCRIBED`。将 DNN 改回 `internet` 后，PDU 会话与用户面 HTTP 均恢复。这个测试验证了终端注册成功以后，数据会话仍会受订阅配置约束。

补拍时在独立 Ubuntu 实验机重新启动 Open5GS 和 UERANSIM，重新通过 NGAP 接入、终端注册、PDU 会话及用户面 HTTP 验收。Prometheus 确认 AMF、SMF、UPF 三个采集目标均为 `UP`，Grafana 实测显示 1 个已注册终端、1 个 SMF 活跃 PDU 会话和 1 个 UPF 活跃会话。[补拍运行记录](evidence/open5gs-live-capture-verification.json)

| Open5GS 管理台 | Prometheus 采集状态 |
| --- | --- |
| ![Open5GS WebUI 显示本轮使用的合成实验订阅用户](evidence/screenshots/live/20-open5gs-lab-subscriber-live.png) | ![Prometheus 显示 AMF、SMF 与 UPF 三个目标均为 UP](evidence/screenshots/live/21-open5gs-prometheus-targets-live.png) |

| Grafana 会话监控 | 用户面 HTTP 验证 |
| --- | --- |
| ![Grafana 实测显示一个已注册终端、一个 SMF 会话和一个 UPF 会话](evidence/screenshots/live/22-open5gs-grafana-session-monitor-live.png) | ![浏览器显示经 UE 隧道访问实验内部服务得到 HTTP 200](evidence/screenshots/live/23-open5gs-user-plane-http-live.png) |

右图是实验内部服务返回的 HTTP 验证页。浏览器的请求由 `uesimtun0` 发往该服务，页面显示的是服务实际观察到的 UPF 数据侧源地址 `172.30.77.10`。绑定普通网口的同一测试请求未能访问服务。

## free5GC 对照实验

在同一 Ubuntu 实验机使用 free5GC v4.2.3 镜像和 GTP5G v0.9.5，复测基站接入、终端注册、PDU 会话以及用户面 HTTP。Web Console 中能直接看到模拟终端的连接状态、测试订阅用户和 AMF / SMF 的会话字段。

| 模拟终端已经连接 | 合成订阅用户 |
| --- | --- |
| ![free5GC Web Console 显示模拟终端为 CONNECTED](evidence/screenshots/live/05-free5gc-connected-ue-live.png) | ![free5GC Web Console 显示配置完成的合成实验订阅用户](evidence/screenshots/live/06-free5gc-subscribers-live.png) |

| AMF 注册与会话状态 | SMF 会话地址 |
| --- | --- |
| ![AMF 信息中显示终端连接、DNN 和会话编号](evidence/screenshots/live/15-free5gc-pdu-session-live.png) | ![SMF 信息中显示 PDU 地址和会话编号](evidence/screenshots/live/19-free5gc-smf-address-live.png) |

**UPF 启动排查。** 首次启动时，Linux 无法提供 GTP5G 哈希表申请的连续内存页。单终端实验将桶数限制为模块默认的 1,024 并重建模块。UPF 正常启动后，重启实验 SMF，清除了此前没有解析成功的 UPF 地址，随后 PFCP 关联建立成功，用户面 HTTP 验收通过。

## 快速复现

在本仓库根目录运行以下命令，检查固定版本的三份 Compose 文件。需要 Git、Python 3.10+ 和 Docker Compose CLI。

```sh
git clone https://github.com/herlesupreeth/docker_open5gs.git ../docker-open5gs
git -C ../docker-open5gs checkout da68435950ae1a761e5d812aace5b6281b855da2
python scripts/preflight.py --upstream ../docker-open5gs
```

在独立 Linux 实验环境中配置合成测试订阅用户，使其身份标识、DNN 和鉴权字段与终端配置匹配。从固定版本的上游目录按顺序启动服务。

```sh
cd ../docker-open5gs
docker compose -f sa-deploy.yaml up -d
docker compose -f nr-gnb.yaml up -d
docker compose -f nr-ue.yaml up -d
docker compose -f nr-ue.yaml logs --tail=80 nr_ue
```

日志应出现注册和 PDU 会话成功。接入后检查终端隧道，并从该接口向实验内部测试服务发起 HTTP 请求。复现 free5GC 时还需确认 GTP5G 模块与运行中的 Ubuntu 内核匹配。

[验收记录](evidence/) · [完整实拍图库](evidence/live-screens.md) · [Open5GS 中文运行手册](docs/runbook.zh-CN.md) · [free5GC 部署说明](docs/free5gc.md) · [配套网络运维实验](https://github.com/xiuone2222-coder/ip-network-observability-lab)
