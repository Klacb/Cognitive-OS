# Cognitive-OS 术语表 (Glossary)

**版本**: 1.0
**日期**: 2026-08-05
**状态**: DRAFT

---

## 使用说明

本文档提供Cognitive-OS项目中所有核心术语的中英文对照、缩写和详细定义。术语按照功能域分类组织,便于查找和理解。

---

## 一、核心架构术语 (Core Architecture Terms)

### 1.1 系统层级

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **认知操作系统** | Cognitive Operating System | Cognitive-OS | 本地优先、证据治理的智能体运行时系统,支持自主学习和自我演进 |
| **四层架构** | Four-Layer Architecture | - | 将AI能力分离为思考、计算、知识、执行四层的架构设计 |
| **跨层协调器** | Layer Coordinator | - | 管理层间通信、错误处理、状态同步和资源调度的核心组件 |
| **主循环** | Main Loop | - | 系统的唯一权威执行循环,协调所有认知能力模块 |
| **运行实例** | Run | - | 一次完整的系统启动和执行过程 |
| **回合** | Episode | - | 一个完整的任务执行周期,包含多个时钟周期 |
| **时钟周期** | Tick | - | 回合内的最小执行单位,包含观察-决策-行动的完整流程 |

---

## 二、思考层术语 (Thinking Layer Terms)

### 2.1 目标与规划

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **目标** | Goal | - | Agent追求的明确目的,包含目标描述、成功标准和约束条件 |
| **目标标识** | Goal ID | goal_id | 目标的唯一标识符 |
| **目标描述** | Goal Description | - | 对目标的文本描述 |
| **成功标准** | Success Criteria | - | 判断目标是否完成的标准列表 |
| **目标解析器** | Goal Parser | - | 负责理解和分解用户目标的组件 |
| **规划器** | Planner | - | 负责制定行动计划和任务分解的组件 |
| **战略规划** | Strategic Planning | - | 长期目标的规划和分解 |
| **任务分解** | Task Decomposition | - | 将目标分解为具体可执行的任务 |

### 2.2 推理与决策

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **推理引擎** | Reasoning Engine | - | 执行逻辑推理和因果推断的组件 |
| **符号推理** | Symbolic Reasoning | - | 基于逻辑规则的推理方式 |
| **神经推理** | Neural Reasoning | - | 基于神经网络的推理方式 |
| **混合推理** | Hybrid Reasoning | - | 结合符号推理和神经推理的推理方式 |
| **决策器** | Decider | - | 在多个候选动作中选择最优动作的组件 |
| **行动选择** | Action Selection | - | 从候选动作中选择执行动作的过程 |
| **优先级管理** | Priority Management | - | 管理目标和任务优先级的机制 |
| **慎思** | Deliberation | - | 深度思考和权衡多个选项的决策过程 |
| **慎思引擎** | Deliberation Engine | - | 执行慎思过程的推理引擎 |

### 2.3 元认知

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **元认知** | Meta-Cognition | - | 对自身认知过程的监控和调节 |
| **元认知模块** | Meta-Cognitor | - | 执行元认知功能的组件 |
| **自我监控** | Self-Monitoring | - | 监控自身性能和状态的过程 |
| **性能追踪** | Performance Tracking | - | 追踪系统性能指标的过程 |
| **策略调整** | Strategy Adaptation | - | 根据性能反馈调整执行策略的过程 |

---

## 三、计算层术语 (Computation Layer Terms)

### 3.1 模型管理

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **模型引擎** | Model Engine | - | 加载、管理和执行机器学习模型的组件 |
| **模型加载器** | Model Loader | - | 负责加载预训练模型的组件 |
| **模型缓存** | Model Cache | - | 缓存已加载模型以提高效率的机制 |
| **量化处理器** | Quantizer | - | 将模型量化以减少内存占用的组件 |
| **模型路由** | Model Router | - | 根据任务需求选择合适模型的决策机制 |
| **模型票据** | Model Call Ticket | - | LLM调用的预算和审计记录 |
| **能力类别** | Capability Class | - | LLM提供的能力分类(如编码、推理、创作) |
| **思考策略** | Thinking Policy | - | 控制LLM思考过程的配置(如思维链、自反思) |

### 3.2 数据处理

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **数据处理器** | Data Processor | - | 处理各种类型数据的组件 |
| **文本处理** | Text Processing | - | 文本数据的预处理和后处理 |
| **向量处理** | Vector Processing | - | 向量数据的计算和转换 |
| **数值计算** | Numeric Processing | - | 数值运算和统计分析 |
| **推理引擎** | Inference Engine | - | 执行模型推理的组件 |
| **批处理** | Batch Processing | - | 批量处理多个任务以提高效率 |
| **流处理** | Stream Processing | - | 实时流式处理数据 |

### 3.3 缓存与优化

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **结果缓存** | Result Cache | - | 缓存计算结果以避免重复计算 |
| **内存缓存** | Memory Cache | - | 基于内存的高速缓存 |
| **磁盘缓存** | Disk Cache | - | 基于磁盘的持久化缓存 |
| **预算控制** | Budget Control | - | 控制计算资源使用的机制 |
| **提示词Token数** | Prompt Tokens | - | LLM输入的token数量 |
| **响应Token数** | Response Tokens | - | LLM输出的token数量 |

---

## 四、知识层术语 (Knowledge Layer Terms)

### 4.1 知识存储

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **知识存储** | Knowledge Store | - | 存储各类知识的系统 |
| **向量存储** | Vector Store | - | 基于向量表示的知识存储(FAISS) |
| **图存储** | Graph Store | - | 基于知识图谱的存储(NetworkX) |
| **技能存储** | Skill Store | - | 存储已加载技能的系统 |
| **记忆对象** | Memory Object | Object | 持久化的知识单元,包含内容、元数据和生命周期状态 |
| **记忆类型** | Memory Type | - | 记忆的具体类型(如通用对象、机制假设、技能) |
| **记忆层** | Memory Layer | - | 记忆的抽象层级(感知层、情景层、语义层) |

### 4.2 知识检索

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **知识检索器** | Knowledge Retriever | - | 从知识库中检索相关知识的组件 |
| **语义检索** | Semantic Retrieval | - | 基于语义相似度的检索方式 |
| **关键词检索** | Keyword Retrieval | - | 基于关键词匹配的检索方式 |
| **混合检索** | Hybrid Retrieval | - | 结合语义和关键词的检索方式 |
| **检索查询** | Retrieval Query | - | 检索请求的查询表示 |
| **检索结果** | Retrieve Result | - | 检索返回的结果集合 |
| **呈现候选** | Surface Candidates | - | 从检索结果中呈现给决策器的候选集合 |
| **检索压力** | Retrieval Pressure | - | 驱动知识检索的内部压力信号 |

### 4.3 知识更新

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **知识更新器** | Knowledge Updater | - | 管理知识更新的组件 |
| **知识添加** | Knowledge Addition | - | 向知识库添加新知识的过程 |
| **知识修改** | Knowledge Modification | - | 修改已有知识内容的过程 |
| **知识删除** | Knowledge Deletion | - | 从知识库删除知识的过程 |
| **知识验证器** | Knowledge Validator | - | 验证知识正确性和一致性的组件 |
| **来源检查** | Source Checking | - | 验证知识来源的可靠性 |
| **一致性检查** | Consistency Checking | - | 检查知识之间的逻辑一致性 |
| **冲突解决** | Conflict Resolution | - | 解决相互矛盾的知识 |

### 4.4 记忆系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **情景记忆** | Episodic Memory | - | 事件序列的记忆,记录具体的经历 |
| **语义记忆** | Semantic Memory | - | 概念、事实和关系的记忆 |
| **过程记忆** | Procedural Memory | - | 技能和操作过程的记忆 |
| **自传体记忆** | Autobiographical Memory | - | Agent自身经历和身份的记忆 |
| **记忆整合** | Memory Consolidation | - | 将新记忆与已有记忆合并的过程 |
| **记忆提升** | Memory Promotion | - | 将记忆从低层提升到高层的过程 |
| **记忆蒸馏** | Memory Distillation | - | 从大量记忆中提取核心知识的过程 |
| **记忆生命周期** | Memory Lifecycle | - | 记忆对象从创建到废弃的完整生命周期 |

---

## 五、执行层术语 (Execution Layer Terms)

### 5.1 Agent管理

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **Agent管理器** | Agent Manager | - | 管理Agent生命周期的组件 |
| **Agent工厂** | Agent Factory | - | 创建和初始化Agent的工厂组件 |
| **Agent池** | Agent Pool | - | 管理多个Agent实例的池 |
| **Agent调度器** | Agent Scheduler | - | 调度Agent执行的组件 |
| **智能体** | Agent | - | 具备感知、决策和行动能力的执行单元 |
| **智能体标识** | Agent ID | agent_id | Agent的唯一标识符 |

### 5.2 工具集成

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **工具集成** | Tool Integration | - | 集成外部工具和API的系统 |
| **工具注册表** | Tool Registry | - | 注册和管理可用工具的注册中心 |
| **工具适配器** | Tool Adapter | - | 适配外部工具接口的组件 |
| **工具执行器** | Tool Executor | - | 执行工具调用的组件 |
| **工具** | Tool | - | 外部系统或API的适配器,提供特定能力 |
| **工具标识** | Tool ID | tool_id | 工具的唯一标识符 |
| **副作用** | Side Effects | - | 工具调用可能产生的副作用列表 |
| **风险提示** | Risk Notes | - | 工具使用的风险警告信息 |

### 5.3 环境交互

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **环境接口** | Environment Interface | - | Agent与环境交互的接口层 |
| **文件系统** | File System | - | 本地文件系统的访问接口 |
| **网络访问** | Network Access | - | 网络连接和HTTP请求的接口 |
| **进程管理** | Process Manager | - | 管理子进程执行的组件 |
| **观察** | Observation | - | Agent从环境获取的感知信息 |
| **动作** | Action | - | Agent对环境执行的操作 |
| **奖励** | Reward | - | 环境对Agent动作的反馈信号 |

### 5.4 执行监控

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **执行监控** | Execution Monitor | - | 监控任务执行过程的组件 |
| **进度追踪** | Progress Tracking | - | 追踪任务执行进度 |
| **错误日志** | Error Logging | - | 记录执行错误和异常 |
| **结果收集** | Result Collection | - | 收集执行结果数据 |

---

## 六、技能系统术语 (Skill System Terms)

### 6.1 技能定义

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **技能** | Skill | - | 可重复使用的行动模式或能力组合 |
| **技能标识** | Skill ID | skill_id | 技能的唯一标识符 |
| **技能名称** | Skill Name | - | 技能的人类可读名称 |
| **技能描述** | Skill Description | - | 技能功能的文本描述 |
| **能力类别** | Capability Class | - | 技能提供的能力分类(如读取、写入、执行) |
| **副作用类别** | Side Effect Class | - | 技能产生的副作用分类(如文件修改、网络访问) |
| **风险等级** | Risk Level | - | 技能使用的风险等级(低/中/高) |
| **输入模式** | Input Schema | - | 技能输入参数的模式定义 |

### 6.2 技能管理

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **技能注册** | Skill Registry | - | 技能的注册和管理中心 |
| **技能学习** | Skill Learning | - | 从执行轨迹中学习新技能的过程 |
| **技能重写** | Skill Rewriting | - | 优化和重写已有技能的过程 |
| **过程** | Procedure | - | 动作序列的抽象模式 |
| **过程记忆** | Procedural Memory | - | 存储过程和技能的记忆系统 |
| **过程归纳** | Procedure Induction | - | 从执行轨迹中归纳出过程的过程 |

---

## 七、学习系统术语 (Learning System Terms)

### 7.1 假设系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **假设** | Hypothesis | Hyp | 对世界规律或因果关系的可验证主张 |
| **假设标识** | Hypothesis ID | hyp_id | 假设的唯一标识符 |
| **假设主张** | Hypothesis Claim | - | 假设的核心内容陈述 |
| **假设类型** | Hypothesis Type | - | 假设的类型(函数存在性、因果关系、机制等) |
| **假设状态** | Hypothesis Status | - | 假设的生命周期状态 |
| **候选假设** | Candidate Hypothesis | - | 新生成的待验证假设 |
| **确认假设** | Confirmed Hypothesis | - | 通过测试验证的假设 |
| **反驳假设** | Refuted Hypothesis | - | 被证据反驳的假设 |
| **置信度** | Confidence | - | 对假设真实性的相信程度(0-1) |
| **触发条件** | Trigger Condition | - | 假设成立的触发条件 |
| **预期转换** | Expected Transition | - | 假设预测的状态转换 |
| **假设追踪器** | Hypothesis Tracker | - | 管理假设生命周期的组件 |

### 7.2 证据系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **证据** | Evidence | - | 支持或反驳假设的观测数据或执行结果 |
| **证据标识** | Evidence ID | evidence_id | 证据的唯一标识符 |
| **证据来源** | Evidence Source | - | 证据的来源(观察、测试、执行等) |
| **证据类型** | Evidence Type | - | 证据的类型 |
| **证据内容** | Evidence Content | - | 证据的具体内容数据 |
| **可信度** | Credibility | - | 证据本身的可信程度 |
| **假设绑定** | Hypothesis Binding | - | 证据与假设的关联关系 |

### 7.3 信念系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **信念** | Belief | - | Agent对世界状态的确定性认知 |
| **信念标识** | Belief ID | belief_id | 信念的唯一标识符 |
| **变量名** | Variable Name | - | 信念关注的变量名称 |
| **提议值** | Proposed Value | - | 对变量的提议取值 |
| **后验概率** | Posterior Probability | Posterior | 贝叶斯推断后的概率分布 |
| **不确定性** | Uncertainty | - | 对信念的确信程度的反向度量 |
| **信念账本** | Belief Ledger | - | 管理所有信念的账本系统 |
| **信念更新器** | Belief Updater | - | 更新信念状态的组件 |

### 7.4 测试系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **判别测试** | Discriminating Test | - | 用于区分竞争假设的测试 |
| **测试引擎** | Discriminating Test Engine | - | 设计和执行判别测试的引擎 |
| **测试机会** | Test Opportunity | - | 可以执行测试的机会窗口 |
| **测试审计** | Test Audit | - | 测试执行和结果的审计记录 |
| **测试设计器** | Probe Designer | - | 设计测试探针的组件 |
| **探针** | Probe | - | 用于探测系统行为的测试动作 |

### 7.5 学习机制

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **学习信号** | Learning Signal | - | 驱动学习过程的反馈信息 |
| **信用分配** | Credit Assignment | - | 将成功或失败归因于特定决策的过程 |
| **毕业跟踪** | Graduation Tracking | - | 追踪假设从候选到确认的成熟过程 |
| **策略学习** | Strategy Learning | - | 学习新的执行策略的过程 |
| **案例记录** | Case Recording | - | 记录典型案例以供未来参考 |
| **性能学习** | Performance Learning | - | 基于性能反馈的学习过程 |
| **缓存优化** | Cache Optimization | - | 优化知识缓存策略的学习过程 |
| **知识获取** | Knowledge Acquisition | - | 主动获取新知识的学习过程 |

---

## 八、治理系统术语 (Governance System Terms)

### 8.1 权限管理

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **治理** | Governance | - | 管理权限、审批和安全约束的系统 |
| **权限检查** | Permission Check | - | 检查执行权限的过程 |
| **审批** | Approval | - | 对敏感操作的许可机制 |
| **审批要求** | Approval Required | - | 标记操作是否需要人工审批 |
| **已审批** | Approved | - | 操作已获得审批的状态 |
| **审批结果** | Approval Result | - | 审批过程的详细结果 |

### 8.2 验证系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **验证** | Verification | - | 验证执行结果是否符合预期 |
| **验证结果** | Verification Result | - | 验证过程的详细结果 |
| **验证函数** | Verifier Function | - | 执行验证的函数 |
| **验证要求** | Verification Requirement | - | 对执行结果的验证要求 |
| **失败模式** | Failure Mode | - | 验证失败的处理模式(阻塞/警告/忽略) |

### 8.3 审计系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **审计** | Audit | - | 记录和追溯系统重要操作的过程 |
| **审计事件** | Audit Event | - | 需要审计的系统和操作事件 |
| **审计事件标识** | Audit Event ID | audit_event_id | 审计事件的唯一标识符 |
| **事件类型** | Event Type | - | 审计事件的类型分类 |
| **事件载荷** | Event Payload | - | 审计事件的详细数据 |
| **来源阶段** | Source Stage | - | 触发审计事件的系统阶段 |

### 8.4 提议验证

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **提议** | Proposal | - | 待验证的候选对象或决策 |
| **提议验证器** | Proposal Validator | - | 验证提议的组件 |
| **治理决策** | Governance Decision | - | 治理系统的裁决结果 |
| **接受新建** | Accept New | ACCEPT_NEW | 接受新建对象的决策 |
| **合并更新** | Merge Update Existing | MERGE_UPDATE_EXISTING | 合并更新现有对象的决策 |
| **拒绝** | Reject | REJECT | 拒绝提议的决策 |

---

## 九、世界模型术语 (World Model Terms)

### 9.1 世界模型核心

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **世界模型** | World Model | - | Agent对环境及其规律的内部模型 |
| **自我模型** | Self Model | - | Agent对自身能力和状态的认知模型 |
| **机制假设** | Mechanism Hypothesis | - | 对环境因果机制的假设 |
| **隐藏状态** | Hidden State | - | 不可直接观测的环境状态 |
| **隐藏状态追踪器** | Hidden State Tracker | - | 追踪隐藏状态的组件 |

### 9.2 反事实推理

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **反事实推理** | Counterfactual Reasoning | - | 对未发生情况的推理和分析 |
| **反事实引擎** | Counterfactual Engine | - | 执行反事实推理的组件 |
| **状态切片** | State Slice | - | 环境状态的抽象表示 |
| **状态特征** | State Features | - | 状态切片的特征集合 |
| **决策路径** | Decision Path | - | 反事实推理的决策过程路径 |

### 9.3 预测系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **预测** | Prediction | - | 对未来状态或结果的预测 |
| **预测引擎** | Prediction Engine | - | 生成预测的引擎 |
| **预测裁决器** | Prediction Adjudicator | - | 评估预测准确性的组件 |
| **预测注册表** | Prediction Registry | - | 注册和管理预测的注册中心 |
| **预测反馈** | Prediction Feedback | - | 基于实际结果的预测反馈 |

### 9.4 事件系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **世界模型事件** | World Model Event | - | 世界模型的状态变更事件 |
| **事件总线** | Event Bus | - | 事件发布和订阅的消息总线 |
| **事件类型** | Event Type | - | 事件的类型分类 |
| **观测接收** | Observation Received | - | 接收到新观测的事件 |
| **动作执行** | Action Executed | - | 执行动作的事件 |
| **假设更新** | Hypothesis Updated | - | 假设状态更新的事件 |
| **恢复执行** | Recovery Executed | - | 执行恢复操作的事件 |

---

## 十、执行契约术语 (Execution Contract Terms)

### 10.1 契约定义

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **任务契约** | Task Contract | - | 任务执行的正式合约 |
| **契约标识** | Contract ID | contract_id | 契约的唯一标识符 |
| **目标引用** | Goal Reference | goal_ref | 契约关联的目标ID |
| **任务引用** | Task Reference | task_ref | 契约关联的任务ID |
| **执行意图** | Intent | - | 任务执行的具体意图 |
| **目标函数** | Target Function | - | 任务要执行的目标函数 |
| **依赖关系** | Dependencies | - | 任务的前置依赖列表 |
| **完成标准** | Completion Criteria | - | 判断任务完成的标准 |

### 10.2 执行票据

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **执行票据** | Execution Ticket | - | 工具调用的权限和审计记录 |
| **票据标识** | Ticket ID | ticket_id | 票据的唯一标识符 |
| **策略名称** | Policy Name | - | 执行遵循的策略名称 |
| **决策理由** | Decision Reason | - | 执行决策的理由说明 |
| **执行范围** | Execution Scope | - | 执行的操作范围限制 |
| **机密租约** | Secret Lease | - | 敏感凭证的临时租用 |

### 10.3 新鲜度约束

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **新鲜度绑定** | Freshness Binding | - | 契约有效期的约束机制 |
| **新鲜度策略类别** | Freshness Policy Class | - | 新鲜度检查的策略类型 |
| **时钟窗口** | Tick Window | - | 契约有效的时钟周期数 |
| **跨周期有效** | Cross-Tick Valid | - | 契约可跨时钟周期有效 |
| **同周期仅限** | Same-Tick Only | - | 契约仅在当前时钟周期有效 |
| **续约策略** | Renewal Strategy | - | 契约过期的续约策略 |
| **已过期** | Expired | - | 契约已超过有效期 |
| **已陈旧** | Stale | - | 契约虽然未过期但已陈旧 |

---

## 十一、资源管理术语 (Resource Management Terms)

### 11.1 资源类型

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **资源调度器** | Resource Scheduler | - | 管理和调度系统资源的组件 |
| **GPU分配器** | GPU Allocator | - | 分配GPU显存的组件 |
| **内存管理器** | Memory Manager | - | 管理内存使用的组件 |
| **负载均衡器** | Load Balancer | - | 平衡各模块负载的组件 |

### 11.2 预算控制

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **运行时预算** | Runtime Budget | - | 运行时资源使用的预算配置 |
| **安全预算** | Safety Budget | - | 安全操作的资源预算 |
| **计算预算** | Compute Budget | - | 计算任务的资源预算 |
| **慎思预算** | Deliberation Budget | - | 慎思过程的资源预算 |

---

## 十二、状态管理术语 (State Management Terms)

### 12.1 状态定义

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **状态管理器** | State Manager | - | 管理系统状态的组件 |
| **状态快照** | State Snapshot | - | 系统状态的完整快照 |
| **状态同步** | State Sync | - | 同步各模块状态的过程 |
| **状态同步器** | State Synchronizer | - | 执行状态同步的组件 |
| **状态广播** | State Broadcast | - | 广播状态变更的通知 |

### 12.2 认知上下文

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **上下文帧** | Context Frame | - | 特定时钟周期的完整认知状态快照 |
| **帧标识** | Frame ID | frame_id | 上下文帧的唯一标识符 |
| **统一认知上下文** | Unified Cognitive Context | - | 整合所有认知信息的单一数据结构 |
| **感知摘要** | Perception Summary | - | 感知信息的摘要表示 |
| **世界模型摘要** | World Model Summary | - | 世界模型状态的摘要 |
| **自我模型摘要** | Self Model Summary | - | 自我模型状态的摘要 |

---

## 十三、恢复系统术语 (Recovery System Terms)

### 13.1 恢复机制

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **故障恢复** | Recovery | - | 系统故障后的恢复机制 |
| **恢复类型** | Recovery Type | - | 恢复操作的具体类型 |
| **恢复执行** | Recovery Executed | - | 执行恢复操作的事件 |
| **恢复结果** | Recovery Outcome | - | 恢复操作的执行结果 |

### 13.2 教师干预

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **教师干预** | Teacher Intervention | - | 人工或系统的指导干预 |
| **教师协议** | Teacher Protocol | - | 定义教师干预规则的协议 |
| **干预策略** | Intervention Policy | - | 决定何时干预的策略 |
| **教师退出回合** | Teacher Exit Episode | - | 教师停止干预的回合 |

---

## 十四、资产生命周期术语 (Asset Lifecycle Terms)

### 14.1 资产状态

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **资产状态** | Asset Status | - | 记忆对象的生命周期状态 |
| **新建资产** | New Asset | NEW_ASSET | 新创建的资产,尚未使用 |
| **活跃资产** | Live Asset | LIVE_ASSET | 已触发一次,展示了某些价值 |
| **可复用资产** | Reusable Asset | REUSABLE_ASSET | 多次触发,持续有益 |
| **编译资产** | Compiled Asset | COMPILED_ASSET | 已蒸馏为策略/技能 |
| **蒸馏资产** | Distilled Asset | DISTILLED_ASSET | 教师退出后验证有益 |
| **废弃资产** | Garbage | GARBAGE | 无效、未触发或被反驳的资产 |

### 14.2 生命周期事件

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **生命周期事件** | Lifecycle Event | - | 对象状态转换的事件记录 |
| **消耗计数** | Consumption Count | - | 对象被使用的次数 |
| **上次消耗周期** | Last Consumed Tick | - | 上次被使用的时钟周期 |
| **复用历史** | Reuse History | - | 对象的复用记录 |

---

## 十五、连续性管理术语 (Continuity Management Terms)

### 15.1 连续性系统

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **连续性管理器** | Continuity Manager | - | 管理目标连续性和议程的组件 |
| **连续性快照** | Continuity Snapshot | - | 连续性状态的快照 |
| **最高目标** | Top Goal | - | 当前最高优先级的目标 |
| **下一任务** | Next Task | - | 待执行的下一个任务 |
| **议程清理** | Agenda Cleanup | - | 清理已完成的议程项 |

---

## 十六、度量与评估术语 (Metrics & Evaluation Terms)

### 16.1 性能度量

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **信息增益** | Information Gain | - | 动作带来的新信息量 |
| **进步标记** | Progress Markers | - | 标记任务进展的里程碑 |
| **视觉反馈** | Visual Feedback | - | 基于视觉的执行反馈 |
| **变化像素数** | Changed Pixels | - | 视觉变化的像素数量 |
| **变化比例** | Changed Ratio | - | 视觉变化的比例 |
| **热点来源** | Hotspot Source | - | 视觉变化的热点区域来源 |

### 16.2 成功标准

| 中文术语 | 英文术语 | 缩写 | 定义 |
|---------|---------|------|------|
| **已解决** | Solved | - | 任务成功完成 |
| **终端成功** | Terminal Success | - | 回合结束时成功 |
| **回合奖励** | Episode Reward | - | 一个回合的累计奖励 |
| **正向时钟比** | Positive Tick Ratio | - | 正奖励时钟周期的比例 |

---

## 十七、补充说明

### 17.1 缩写使用规范

- 缩写应在大写字母和连字符中使用(如LLM、FAISS)
- 三字母及以上的缩写应使用大写(如API、HTTP)
- 常见缩写应保持一致性(如ID、URL、JSON)

### 17.2 术语翻译原则

- 优先使用行业通用术语
- 保持中英文术语的一致性
- 缩写保持英文原样
- 专有名词使用原文

### 17.3 术语更新机制

- 新增术语需在相应功能域中补充
- 术语定义变更需同步更新文档
- 定期审查术语表的一致性和完整性

---

**文档状态**: DRAFT
**维护者**: Cognitive-OS Team
**最后更新**: 2026-08-05