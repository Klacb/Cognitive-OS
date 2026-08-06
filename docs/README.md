# Cognitive-OS 文档索引

**最后更新**: 2026-08-05

---

## 核心文档

### 架构设计

- **[架构设计文档 v2.0](architecture_design_v2.md)**
  - 四层架构设计
  - 各层详细设计
  - 技术选型和资源分配

### 领域模型

- **[领域模型文档 (DOMAIN_MODEL.md)](DOMAIN_MODEL.md)**
  - 领域概述和核心特征
  - 核心实体定义(Entity)
  - 值对象定义(Value Object)
  - 聚合定义(Aggregate)
  - 领域服务列表(Domain Service)
  - 领域事件列表(Domain Event)
  - 仓库接口(Repository)
  - 实体关系图(Mermaid)

- **[术语表 (GLOSSARY.md)](GLOSSARY.md)**
  - 核心架构术语
  - 四层架构术语
  - Agent系统术语
  - 记忆系统术语
  - LLM系统术语
  - 技能系统术语
  - 治理系统术语
  - 学习系统术语
  - 世界模型术语
  - 执行契约术语

---

## 快速导航

### 按角色查找

#### 架构师
- [领域模型 - 领域概述](DOMAIN_MODEL.md#一领域概述-domain-overview)
- [领域模型 - 实体关系图](DOMAIN_MODEL.md#九实体关系图-entity-relationship-diagram)
- [架构设计 - 四层架构](architecture_design_v2.md#二架构总览)

#### 开发者
- [领域模型 - 核心实体](DOMAIN_MODEL.md#二核心实体-core-entities)
- [领域模型 - 领域服务](DOMAIN_MODEL.md#五领域服务-domain-services)
- [领域模型 - 仓库接口](DOMAIN_MODEL.md#七仓库-repositories)
- [术语表 - 各功能域术语](GLOSSARY.md)

#### 产品经理
- [领域模型 - 领域概述](DOMAIN_MODEL.md#一领域概述-domain-overview)
- [术语表 - 统一术语对照](GLOSSARY.md)

#### 测试工程师
- [领域模型 - 领域事件](DOMAIN_MODEL.md#六领域事件-domain-events)
- [领域模型 - 值对象](DOMAIN_MODEL.md#三值对象-value-objects)

### 按主题查找

#### 认知系统
- [思考层术语](GLOSSARY.md#二思考层术语-thinking-layer-terms)
- [推理与决策](GLOSSARY.md#22-推理与决策)
- [元认知](GLOSSARY.md#23-元认知)

#### 知识管理
- [知识层术语](GLOSSARY.md#四知识层术语-knowledge-layer-terms)
- [记忆系统](GLOSSARY.md#44-记忆系统)
- [知识检索](GLOSSARY.md#42-知识检索)

#### 学习系统
- [学习系统术语](GLOSSARY.md#七学习系统术语-learning-system-terms)
- [假设系统](GLOSSARY.md#71-假设系统)
- [证据系统](GLOSSARY.md#72-证据系统)
- [信念系统](GLOSSARY.md#73-信念系统)

#### 执行系统
- [执行层术语](GLOSSARY.md#五执行层术语-execution-layer-terms)
- [Agent管理](GLOSSARY.md#51-agent管理)
- [工具集成](GLOSSARY.md#52-工具集成)
- [技能系统](GLOSSARY.md#六技能系统术语-skill-system-terms)

#### 治理系统
- [治理系统术语](GLOSSARY.md#八治理系统术语-governance-system-terms)
- [权限管理](GLOSSARY.md#81-权限管理)
- [验证系统](GLOSSARY.md#82-验证系统)
- [审计系统](GLOSSARY.md#83-审计系统)

---

## 文档结构

```
docs/
├── README.md                          # 本文档索引
├── architecture_design_v2.md          # 架构设计文档
├── DOMAIN_MODEL.md                    # 领域模型文档
├── GLOSSARY.md                        # 术语表
└── (其他文档)
```

---

## 使用建议

### 新手入门

1. 先阅读 [架构设计文档 - 项目概述](architecture_design_v2.md#一项目概述)
2. 再阅读 [领域模型 - 领域概述](DOMAIN_MODEL.md#一领域概述-domain-overview)
3. 遇到不熟悉的术语时查询 [术语表](GLOSSARY.md)

### 深入理解

1. 研究 [领域模型 - 实体关系图](DOMAIN_MODEL.md#九实体关系图-entity-relationship-diagram)
2. 理解 [领域模型 - 领域服务](DOMAIN_MODEL.md#五领域服务-domain-services)
3. 掌握 [领域模型 - 领域事件](DOMAIN_MODEL.md#六领域事件-domain-events)

### 实战应用

1. 参考 [领域模型 - 仓库接口](DOMAIN_MODEL.md#七仓库-repositories)
2. 查看 [领域模型 - 扩展点](DOMAIN_MODEL.md#103-扩展点)
3. 遵循 [领域模型 - 设计原则](DOMAIN_MODEL.md#101-设计原则)

---

## 文档维护

### 更新频率

- **架构设计文档**: 重大架构变更时更新
- **领域模型文档**: 新增核心概念时更新
- **术语表**: 新增重要术语时更新

### 版本控制

所有文档在开头标注版本号、日期和状态,便于追溯。

### 反馈渠道

如发现文档问题或有改进建议,请:
1. 在项目Issue中提出
2. 提交Pull Request进行修正
3. 联系文档维护者

---

## 相关资源

### 内部文档

- [项目状态报告](../PROJECT_STATUS.md)
- [Agent系统检查报告](../AGENT_SYSTEM_INSPECTION_REPORT.md)

### 外部参考

- DDD(领域驱动设计)相关书籍
- 《实现领域驱动设计》- Vaughn Vernon
- 《领域驱动设计》- Eric Evans

---

**维护者**: Cognitive-OS Team
**联系方式**: 见项目仓库