# Linux 5G SA 实验运行手册

**简体中文** · [English](runbook.md) · [项目首页](../README.md)

## 准备

使用安装了 Docker Engine 与 Compose 的独立 Linux 实验机。实验网络采用隔离配置。主机要求、镜像准备和网络设置参照固定版本的上游说明。

1. 克隆上游仓库并检出 [UPSTREAM_REVISION](../UPSTREAM_REVISION) 中的版本。
2. 运行[配置预检](../README.md#快速复现)，检查三份 Compose 文件。
3. 构建匹配的 Open5GS 与 UERANSIM 镜像，或使用上游镜像。记录实际使用的镜像摘要。
4. 配置合成测试订阅用户，使其身份标识与 DNN 和终端配置一致。确认 gNB 与 AMF 使用匹配的实验网络配置及 PLMN。

## 启动与验收

在固定版本的上游目录中，按[上游 5G SA 启动顺序](https://github.com/herlesupreeth/docker_open5gs/blob/da68435950ae1a761e5d812aace5b6281b855da2/README.md#5g-sa-deployment)执行。

```sh
docker compose -f sa-deploy.yaml up -d
docker compose -f sa-deploy.yaml ps
docker compose -f nr-gnb.yaml up -d
docker compose -f nr-gnb.yaml logs --tail=80 nr_gnb
docker compose -f nr-ue.yaml up -d
docker compose -f nr-ue.yaml logs --tail=80 nr_ue
```

依次检查 gNB 接入、UE 注册和 PDU 会话是否建立。确认会话生成了预期的终端隧道，再将 HTTP 请求绑定到该接口，访问实验内部的测试服务。[验收矩阵](test-matrix.md)

本轮验收将 Docker 网络设为内部网络，Compose 服务未发布主机端口。测试 HTTP 服务只接入 UPF 所在的数据网，模拟终端经 `uesimtun0` 访问成功。[镜像摘要与实测记录](../evidence/sa-verification.json)

## 分层排查

| 现象 | 优先检查 |
| --- | --- |
| gNB 接入失败 | gNB 与 AMF 的地址、路由、N2 连通性和两端日志。 |
| gNB 接入成功，UE 注册失败 | 测试订阅用户标识、PLMN 和鉴权字段是否匹配。 |
| 注册成功，HTTP 访问失败 | PDU 会话状态、DNN、终端隧道地址，以及 N3 与 UPF 的路由。 |

固定版本的 UERANSIM 模板使用 `opType: 'OP'`。本轮实验发现 `open5gs-dbctl add_ue_with_apn` 把第三个参数当作 OPc，需按该工具的字段语义存储实验值。本轮将模板中的 OP 存入 OP 字段后，Open5GS 派生 OPc，下一次注册和 PDU 会话均通过。[上游鉴权实现](https://github.com/open5gs/open5gs/blob/f87da61/src/udr/nudr-handler.c)

## 停止

在同一上游目录中依次停止 UE、gNB 和核心网。

```sh
docker compose -f nr-ue.yaml down
docker compose -f nr-gnb.yaml down
docker compose -f sa-deploy.yaml down
```
