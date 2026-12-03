# 云化 5G 核心网集成实验

**简体中文** · [English](README.en.md)

在隔离的 Ubuntu 实验环境里，用 UERANSIM 模拟基站（gNB）和终端（UE），分别接入 Open5GS 和 free5GC。验收覆盖基站接入、终端注册、PDU 会话和用户面 HTTP 连通性。

[实拍图库 · 4 张](evidence/live-screens.md) · [实验与验收](#实验与验收) · [快速复现](#快速复现) · [配套网络运维实验](https://github.com/xiuone2222-coder/ip-network-observability-lab)

[![free5GC 实拍，模拟终端状态为 CONNECTED](evidence/screenshots/live/05-free5gc-connected-ue-live.png)](evidence/live-screens.md#registration)

## 实验与验收

| 实验 | 实测结果 | 证据 |
| --- | --- | --- |
| Open5GS 端到端接入 | gNB 完成 NGAP 接入，UE 注册并建立 PDU 会话。绑定 `uesimtun0` 的 HTTP 请求到达独立内部网络中的测试服务。绑定普通网口的对照请求失败。 | [运行记录](evidence/sa-verification.json) |
| Open5GS 故障与恢复 | 将 DNN（数据网络名称）改为未订阅的名称后，核心网返回 `DNN_NOT_SUPPORTED_OR_NOT_SUBSCRIBED`。恢复 `internet` 后，HTTP 连通性恢复。 | [故障与恢复记录](evidence/sa-wrong-dnn.json) |
| free5GC 对照实验 | 在同一台 Ubuntu 实验机验证 NGAP、UE 注册、PDU 会话和用户面 HTTP。Web Console 显示模拟终端为 `CONNECTED`，SMF 页面可查看会话地址。 | [复现说明](docs/free5gc.md) · [运行记录](evidence/free5gc-verification.json) · [SMF 实拍](evidence/screenshots/live/19-free5gc-smf-address-live.png) |

## 架构

```mermaid
flowchart LR
  UE["UERANSIM 模拟终端"] ---|"模拟无线连接"| G["UERANSIM 模拟基站"]
  G -->|"N2 · NGAP 信令"| A["AMF / 核心网控制面"]
  A -->|"会话管理"| S["SMF"]
  S -->|"N4 · PFCP"| U["UPF"]
  G -->|"N3 · GTP-U 用户流量"| U
  U -->|"独立内部数据网络"| T["测试 HTTP 服务"]
```

## 快速复现

先使用 Git、Python 3.10+ 和 Docker Compose CLI 检查固定版本的三份 Compose 文件。以下命令在本仓库根目录运行。预检只读取与校验配置。

```sh
git clone https://github.com/herlesupreeth/docker_open5gs.git ../docker-open5gs
git -C ../docker-open5gs checkout da68435950ae1a761e5d812aace5b6281b855da2
python scripts/preflight.py --upstream ../docker-open5gs
```

完整运行需要 Ubuntu 或其他符合上游要求的独立 Linux 实验环境。依次启动核心网、模拟基站、模拟终端，再检查会话与 HTTP 流量。[Linux 运行手册](docs/runbook.zh-CN.md) · [验收矩阵](docs/test-matrix.md) · [Compose 预检记录](evidence/preflight.json)

上游项目提供核心网实现、无线接入模拟器和 Compose 部署文件。[Open5GS](https://open5gs.org/open5gs/docs/guide/01-quickstart/) · [UERANSIM](https://github.com/aligungr/UERANSIM/wiki/Configuration) · [docker_open5gs](https://github.com/herlesupreeth/docker_open5gs) · [固定部署版本](UPSTREAM_REVISION)
