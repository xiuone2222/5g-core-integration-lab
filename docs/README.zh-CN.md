# 云化 5G 核心网集成实验

这个项目把模拟终端和模拟基站接到 Open5GS，目标是依次验收基站接入、终端注册、数据会话和用户面连通。它是一套独立的仿真实验。

已在 Ubuntu 虚拟机中验证基站接入、模拟终端注册和 PDU 会话建立。绑定终端的 `uesimtun0` 隧道后，HTTP 请求成功访问独立内部网络里的测试服务。绑定终端的普通网口发出同一请求时访问失败。[实测记录](../evidence/sa-verification.json) · [Linux 运行手册](runbook.zh-CN.md) · [验收用例](test-matrix.md) · [实拍图库](../evidence/live-screens.md)

将终端请求的 DNN（数据网络名称）改成未订阅的名称后，核心网拒绝了请求。恢复为 `internet` 后，PDU 会话和用户面 HTTP 再次通过。 [故障与恢复记录](../evidence/sa-wrong-dnn.json) · [验收截图](../evidence/screenshots/open5gs-sa.png)
