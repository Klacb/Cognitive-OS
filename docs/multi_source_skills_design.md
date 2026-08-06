# Cognitive-OS 多源技能包系统设计

## 概述

Cognitive-OS 将集成6个主要技能包源，构建一个统一的、可扩展的多源技能加载系统。

## 技能包来源

### 1. Superpowers (obra)
- **来源**: https://github.com/obra/superpowers
- **特点**: 实用技能集合，专注于生产力提升
- **集成方式**: GitHub clone + 本地缓存

### 2. Andrej Karpathy Skills (multica-ai)
- **来源**: https://github.com/multica-ai/andrej-karpathy-skills
- **特点**: AI/ML 领域专家技能
- **集成方式**: GitHub clone + 本地缓存

### 3. Mattpocock Skills (mattpocock)
- **来源**: https://github.com/mattpocock/skills
- **特点**: TypeScript/Python 工程实践技能
- **集成方式**: GitHub clone + 本地缓存

### 4. Anthropic Skills (Anthropic官方)
- **来源**: https://github.com/anthropics/skills (官方技能库)
- **特点**: Claude 官方最佳实践
- **集成方式**: GitHub clone + 本地缓存

### 5. Garry Tan Gstack (YC CEO)
- **来源**: https://github.com/garrytan/gstack
- **特点**: 创业/投资/产品管理技能
- **集成方式**: GitHub clone + 本地缓存

### 6. ECC Skills (affaan-m)
- **来源**: https://github.com/affaan-m/ecc (ECC: Extended Cognitive Capabilities)
- **特点**: 扩展认知能力技能集
- **集成方式**: GitHub clone + 本地缓存

## 架构设计

### 层次结构

```
Cognitive-OS/
├── modules/
│   └── skills/
│       ├── multi_source_registry.py      # 多源注册中心
│       ├── skill_package_loader.py       # 技能包加载器
│       ├── skill_package_validator.py    # 技能包验证器
│       ├── sources/                      # 技能源适配器
│       │   ├── __init__.py
│       │   ├── base_source.py           # 基础源接口
│       │   ├── github_source.py         # GitHub 源适配器
│       │   ├── local_source.py          # 本地源适配器
│       │   └── npm_source.py            # npm 源适配器(未来)
│       ├── cache/                        # 技能缓存
│       │   ├── github_cache/            # GitHub 技能缓存
│       │   └── metadata.db              # 技能元数据数据库
│       └── skill_rewriter.py            # 现有技能重写器(保留)
└── config/
    └── skill_sources.yaml                # 技能源配置文件
```

### 核心组件

#### 1. MultiSourceSkillRegistry (多源技能注册中心)

**职责**:
- 统一管理多个技能源
- 提供统一的技能查询、加载接口
- 处理技能冲突和版本管理
- 维护技能索引和元数据

**接口**:
```python
class MultiSourceSkillRegistry:
    def register_source(self, source_config: Dict) -> str:
        """注册一个新的技能源"""

    def load_skill(self, skill_id: str) -> Optional[Skill]:
        """从合适的源加载技能"""

    def search_skills(self, query: str, filters: Dict) -> List[SkillMetadata]:
        """跨源搜索技能"""

    def update_source(self, source_id: str) -> bool:
        """更新指定源的技能索引"""

    def list_sources(self) -> List[SourceInfo]:
        """列出所有已注册的技能源"""
```

#### 2. SkillPackageLoader (技能包加载器)

**职责**:
- 解析 SKILL.md 格式的技能包
- 验证技能包结构和内容
- 转换为 Cognitive-OS 内部技能对象格式
- 处理依赖关系

**接口**:
```python
class SkillPackageLoader:
    def load_from_path(self, path: Path) -> List[Skill]:
        """从本地路径加载技能包"""

    def validate_skill_package(self, path: Path) -> ValidationResult:
        """验证技能包的完整性"""

    def parse_skill_markdown(self, content: str) -> Skill:
        """解析 SKILL.md 格式的技能定义"""
```

#### 3. SkillPackageValidator (技能包验证器)

**职责**:
- 验证技能包的元数据完整性
- 检查依赖是否满足
- 验证技能包的安全性(无恶意代码)
- 生成验证报告

#### 4. SkillSourceAdapter (技能源适配器)

**职责**:
- 定义统一的技能源接口
- 处理不同来源的特殊逻辑(GitHub、npm、本地等)
- 管理源的身份认证和访问控制
- 实现源的更新和同步策略

**基础接口**:
```python
class BaseSkillSource(ABC):
    @abstractmethod
    def fetch_skill_index(self) -> List[SkillMetadata]:
        """获取该源的所有技能索引"""

    @abstractmethod
    def load_skill(self, skill_id: str) -> Optional[Skill]:
        """加载指定的技能"""

    @abstractmethod
    def update_cache(self) -> bool:
        """更新本地缓存"""

    @abstractmethod
    def get_source_info(self) -> SourceInfo:
        """获取源的信息"""
```

### 技能包格式规范

每个技能包应包含:

```
skill-name/
├── SKILL.md                    # 技能定义文件(必须)
├── examples/                   # 示例(可选)
│   ├── example1.md
│   └── example2.md
├── tests/                      # 测试(可选)
│   └── test_skill.py
└── metadata.json               # 元数据(可选但推荐)
```

#### SKILL.md 格式

```markdown
---
name: skill-name
version: 1.0.0
description: 简短描述
author: 作者
tags: [tag1, tag2]
dependencies: [dep1, dep2]
---

# 技能名称

详细描述...

## 使用场景

...

## 参数

...

## 示例

...

## 注意事项

...
```

### 技能索引和缓存

使用 SQLite 数据库存储技能元数据和索引:

```sql
CREATE TABLE skill_sources (
    id TEXT PRIMARY KEY,
    name TEXT,
    type TEXT,  -- github, local, npm
    url TEXT,
    last_updated TIMESTAMP,
    status TEXT
);

CREATE TABLE skill_index (
    skill_id TEXT PRIMARY KEY,
    source_id TEXT,
    name TEXT,
    version TEXT,
    description TEXT,
    tags JSON,
    path TEXT,
    hash TEXT,
    last_accessed TIMESTAMP,
    FOREIGN KEY (source_id) REFERENCES skill_sources(id)
);

CREATE TABLE skill_dependencies (
    skill_id TEXT,
    dependency TEXT,
    version_constraint TEXT,
    PRIMARY KEY (skill_id, dependency)
);
```

### 加载流程

1. **初始化阶段**:
   - 读取 `config/skill_sources.yaml`
   - 初始化各技能源适配器
   - 建立/更新技能索引数据库

2. **技能请求阶段**:
   - 接收技能请求(通过 skill_id 或搜索查询)
   - 查询技能索引定位技能源
   - 通过对应源适配器加载技能
   - 验证技能包
   - 转换为内部格式
   - 注入到 Cognitive-OS 主循环

3. **缓存策略**:
   - GitHub 源: 本地 git clone + 定期 pull 更新
   - 本地源: 直接引用，实时更新
   - npm 源(未来): 本地缓存 + 版本锁定

### 与现有系统集成

#### 与 SkillRegistry 集成

```python
class EnhancedSkillRegistry(SkillRegistry):
    def __init__(self, object_store):
        super().__init__(object_store)
        self.multi_source_registry = MultiSourceSkillRegistry()

    def match_hypothesis(self, hyp, **kwargs):
        # 先从本地 procedural memory 查找
        local_skills = super().match_hypothesis(hyp, **kwargs)

        # 如果不足，从多源注册中心查找
        if len(local_skills) < kwargs.get('top_k', 3):
            external_skills = self.multi_source_registry.search_skills(
                query=str(hyp.claim),
                filters={'family': getattr(hyp, 'family', '')}
            )
            local_skills.extend(external_skills)

        return local_skills
```

#### 与主循环集成

在 `core/main_loop.py` 中:

```python
# 步骤5: policy候选生成时，可以从多源技能系统获取技能
def _step5_generate_candidates(self, state):
    # 现有逻辑...

    # 新增: 从多源技能系统加载相关技能
    if self._use_multi_source_skills:
        external_skills = self.multi_source_registry.search_skills(
            query=state.current_goal,
            filters={'context': state.context}
        )
        candidates.extend(external_skills)

    return candidates
```

## 配置文件示例

`config/skill_sources.yaml`:

```yaml
sources:
  - id: superpowers
    name: "Superpowers by obra"
    type: github
    url: https://github.com/obra/superpowers
    branch: main
    enabled: true
    priority: 10
    update_interval: 24h

  - id: karpathy
    name: "Andrej Karpathy Skills"
    type: github
    url: https://github.com/multica-ai/andrej-karpathy-skills
    branch: main
    enabled: true
    priority: 9
    update_interval: 24h

  - id: mattpocock
    name: "Mattpocock Skills"
    type: github
    url: https://github.com/mattpocock/skills
    branch: main
    enabled: true
    priority: 8
    update_interval: 24h

  - id: anthropics
    name: "Anthropic Official Skills"
    type: github
    url: https://github.com/anthropics/skills
    branch: main
    enabled: true
    priority: 10
    update_interval: 12h

  - id: gstack
    name: "Garry Tan Gstack"
    type: github
    url: https://github.com/garrytan/gstack
    branch: main
    enabled: true
    priority: 7
    update_interval: 24h

  - id: ecc
    name: "ECC Skills"
    type: github
    url: https://github.com/affaan-m/ecc
    branch: main
    enabled: true
    priority: 8
    update_interval: 24h

cache:
  directory: modules/skills/cache
  max_size: 1GB
  retention_days: 30

validation:
  strict_mode: true
  check_dependencies: true
  check_security: true
```

## 实现优先级

1. **P0 - 核心框架** (Week 1):
   - BaseSkillSource 接口
   - GitHubSkillSource 适配器
   - SkillPackageLoader
   - MultiSourceSkillRegistry 基础功能

2. **P1 - 集成6个源** (Week 2):
   - 实现6个 GitHub 源的配置和加载
   - 技能索引数据库
   - 缓存管理

3. **P2 - 深度集成** (Week 3):
   - 与现有 SkillRegistry 集成
   - 与主循环集成
   - 测试和验证

4. **P3 - 优化和扩展** (Week 4):
   - 性能优化
   - 错误处理和恢复
   - 监控和日志
   - 文档和示例

## 成功标准

- [ ] 成功加载6个技能源的所有技能
- [ ] 技能索引数据库包含至少100个技能
- [ ] 技能搜索响应时间 < 100ms
- [ ] 技能加载成功率 > 95%
- [ ] 与主循环无缝集成
- [ ] 完整的测试覆盖率 > 80%