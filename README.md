# 🌹 玫瑰开花枝条碳平衡模型

> **Rose Shoot Carbon Balance Model** — 一个结构清晰、易于扩展的Python研究框架

这是一个按**"参数、变量、脚本分开"**的模式组织的Python项目，用来实现玫瑰开花枝条碳平衡模型的完整实现。

---

## 📁 项目结构

```
CUT-FLOWER-ROSES/
├── 📄 README.md
├── 📄 LICENCE
├── 🐍 run_simulation.py       # 运行示例
├── 📊 simulation_output.csv    # 模拟输出
├── 📂 assets/                  # 资源文件
│   └── 📄 README.md
└── 📂 models/                  # 核心模块
    ├── __init__.py
    ├── params.py               # 📋 参数定义
    ├── variables.py            # 📊 状态变量
    └── model.py                # ⚙️ 核心算法
```

---

## 📋 文件说明

### 1️⃣ **`params.py`** — 参数集中管理
定义所有模型参数，包括：
- 🫁 **呼吸参数**：`k_m`, `k_g`
- ☀️ **光合响应参数**
- 🍃 **叶面积与叶龄参数**
- 🌱 **物候阶段参数**
- 🔄 **基部输入/输出参数**
- 📈 **初始生物量参数**

### 2️⃣ **`variables.py`** — 变量与结果结构
集中定义所有数据结构：
- `SimulationState` — 状态变量
- `DailyFluxes` — 通量变量
- `SimulationResult` — 结果对象

### 3️⃣ **`model.py`** — 核心建模代码
完整的模型实现逻辑：
- 单叶光合速率计算
- 整枝光合累加
- 基部输入与输出处理
- 维持呼吸与生长呼吸
- 器官阶段性分配
- 每日状态更新

### 4️⃣ **`run_simulation.py`** — 运行示例
开箱即用的完整示例：
- 自动生成环境序列
- 运行完整模拟
- 输出结果为CSV文件

---

## 🚀 快速开始

### 运行模拟

在项目根目录执行：

```bash
PYTHONPATH=. python run_simulation.py
```

### 输出文件

运行完成后生成：
- 📊 `simulation_output.csv` — 每日模拟结果

---

## 🧮 模型核心方程

#### ① 整枝光合速率
$$P_{\text{shoot}} = \sum_{i} (A_i \times LA_i)$$

#### ② 维持呼吸速率
$$R_m = k_m \times W_{\text{tot}}$$

#### ③ 生长呼吸速率
$$R_g = k_g \times P_{\text{shoot}}$$

#### ④ 可利用碳
$$C_{\text{avail}} = P_{\text{shoot}} + T_{\text{up}} - T_{\text{down}} - R_m - R_g$$

#### ⑤ 器官分配增长
$$\Delta W_i = PC_i \times C_{\text{avail}}$$

#### ⑥ 状态更新
$$W_i(t+1) = W_i(t) + \Delta W_i$$

---

## 💡 特点与优势

✅ **模块化设计** — 参数、变量、算法清晰分离  
✅ **易于扩展** — 方便添加新的模型组件  
✅ **研究友好** — 适合科学研究与验证  
✅ **可追溯性强** — 完整的方程与参数管理  

---

## 📝 说明

这个版本是一个"结构清晰、方便扩展"的研究代码框架，适合后续继续做：

- 参数标定
- 引入真实环境数据
- 替换光合函数
- 替换器官分配函数

如果你下一步需要，我建议继续扩展两个文件：
- `io.py`：专门读气象和观测数据
- `calibration.py`：专门做参数优化

