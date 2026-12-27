<p align="center"><img src="assets/batfa.svg" width="424" alt="BatFA · Battery Failure Atlas"></p>

# 电池系统失效图谱

[English](README.md) · [原始 BMS 时序入口](data/raw-bms-windows.csv) · [社区案例](data/community.csv) · [全部记录](data/catalog.csv) · [复核说明](VERIFICATION.md)

这个项目追踪两个问题。故障出现之前，电池管理系统记录了什么？检修之后，哪些部件的问题得到了验证？

v0.6 收录 **57 个来源、93 条观察记录**，包括 81 条现场、维修或联调记录及 12 条受控试验记录。20 条社区记录已经计入总数。同一设备可能对应多条记录，不能将条数当作失效次数或用于估计故障率。

## 先从这些记录开始

| 目标 | 编号 | 目前证据支持的结论 |
|---|---|---|
| 过压预警 | S73 / C01 | BYD 家储有 96 路电压。第 58 路的四个峰与四组告警顺序一致，两个时钟相差约 6,760 秒。尚无电芯损坏确诊。 |
| 传感器与通信 | S73 / C02 | 温度传感器故障标志与通信异常同时出现。事件快照早于 C01 的连续日志，不能用 C01 回填。 |
| 采集板定位 | C06、C07、C08、C19 | 分别记录了直接测量、采集板更换、顶部控制器更换和改装时的保险故障。没有完整的在役失效前时序。 |
| 接触器与预充 | S71、S72、C03、C04 | 有重启前后状态、连续反馈变化、换 PCS 后恢复、熔断器损坏等记录。均为联调环境。 |
| 接触器维修随访 | C09–C11 | 三个 RAV4 EV 讨论分别涉及开路状态电阻异常、换件恢复、换件后数周随访。未证实某一极触点焊死。 |
| 温升与连接故障 | C12 | T40 快速升温后停车，车主随后确认 53 号电芯端子的螺母松动。 |
| 事故前时序 | S34 | AGV 事故文件含两个 BMS ID，每个 ID 有八路电压。缺少精确事故时间和起始电芯。 |
| 电压极值与恢复 | C05、C20 | C05 两个方向的电压极值对应不同通道。C20 为脱离原车主控制器的电池包，低电压位置频繁出现不能单独确诊故障。 |

**本版仍未找到同时具备在役失效前连续 BMS 记录、明确传感器或执行器编号、同机维修确认根因的公开样本。** 使用时请区分部件实物、控制器反馈、诊断标志与维修后的恢复情况。

## 怎么查

通过 GitHub 的 **Code → Download ZIP** 下载并解压，双击 [index.html](index.html)。页面可以离线检索，查看外部来源时需要联网。

- **Raw BMS windows** 列出 6 个有事件或信号变化前记录的数值文件。展开条目或查看 CSV 中的 Raw window URL。该筛选也包含联调和电压极值记录。
- **Community cases** 包含 5 条日志核查、10 条维修跟进和 5 条旁证或待核记录。输入 C01–C20 中的任一编号可追到原帖和后续回复。
- **Repair follow-ups** 按维修资料分组。要查附带维修结果的日志，另看 C03 和 C04。
- [现场记录](data/field-evidence.csv) 覆盖 49 条电池或连接问题、16 条测量问题、15 条开关或执行器问题，以及 1 条充电端混合标签。
- [已定位的现场失效](data/indexed-field-failures.csv) 收录原始来源明确指出失效位置的 13 条记录。位置编号仅在各自设备内有效。

## 本地复核与引用

使用 Python 3.10 或更高版本。以下命令在仓库根目录执行，前两条离线重建并验证索引，后续命令将所选附件下载到仓库之外并复算。

```sh
python3 scripts/build.py
python3 scripts/check.py
mkdir -p ../battery-data
python3 scripts/collect_field.py ../battery-data S73 S76 S90
python3 scripts/collect_field.py ../battery-data S73 S76 S90 --fetch
python3 scripts/audit_community.py ../battery-data S73 S76 S90
```

下载清单见 [files.csv](data/files.csv)。默认每个来源每次选择不超过 500 MiB，单次新增下载不超过 1,024 MiB。请先核对来源的使用条款，保留原始文件和校验记录。项目只分发索引、摘要、代码及标识。

引用时请列出原始来源、版本、BatFA 版本和提交号，以及使用的来源与案例编号。项目自有代码和文档采用 [MIT](LICENSE)，自有目录描述及有权许可的汇编采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。第三方材料遵循各自条款。

[方法与证据分级](METHODS.md) · [复核记录](VERIFICATION.md) · [补充或纠错](CONTRIBUTING.md)
