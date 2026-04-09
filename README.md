# Rose Shoot Carbon Balance Model (Python Project)

这是一个按“参数、变量、脚本分开”组织的 Python 项目，用来实现你前面整理的玫瑰开花枝条碳平衡模型。

## 项目结构

```text
rose_model_project/
├─ README.md
├─ rose_model/
│  ├─ __init__.py
│  ├─ params.py        # 参数定义
│  ├─ variables.py     # 状态变量、通量变量、结果对象
│  └─ model.py         # 核心模型脚本
└─ examples/
   └─ run_simulation.py  # 运行示例
```

## 文件说明

### 1. `params.py`
集中放所有模型参数，包括：
- 呼吸参数 `k_m`, `k_g`
- 光合响应参数
- 叶面积与叶龄参数
- 物候阶段参数
- 基部输入/输出参数
- 初始生物量参数

### 2. `variables.py`
集中放状态变量与结果结构：
- `SimulationState`
- `DailyFluxes`
- `SimulationResult`

### 3. `model.py`
核心建模代码，包括：
- 单叶光合
- 整枝光合累加
- 基部输入与输出
- 维持呼吸与生长呼吸
- 阶段性分配
- 每日状态更新

### 4. `examples/run_simulation.py`
给出一个可直接运行的示例，自动生成环境序列并输出 CSV。

## 运行方法

在项目根目录下运行：

```bash
PYTHONPATH=. python examples/run_simulation.py
```

运行后会在 `examples/` 下生成：

- `simulation_output.csv`

## 模型核心方程

### 1. 整枝光合

```text
P_shoot = Σ (A_i × LA_i)
```

### 2. 维持呼吸

```text
R_m = k_m × W_tot
```

### 3. 生长呼吸

```text
R_g = k_g × P_shoot
```

### 4. 可利用碳

```text
C_avail = P_shoot + T_up - T_down - R_m - R_g
```

### 5. 器官分配

```text
ΔW_i = PC_i × C_avail
```

### 6. 状态更新

```text
W_i(t+1) = W_i(t) + ΔW_i
```

## 说明

这个版本是一个“结构清晰、方便扩展”的研究代码框架，适合你后续继续做：

- 参数标定
- 引入真实环境数据
- 替换光合函数
- 替换器官分配函数

如果你下一步需要，我建议继续扩展两个文件：
- `io.py`：专门读气象和观测数据
- `calibration.py`：专门做参数优化

