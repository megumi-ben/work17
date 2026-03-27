#!/bin/bash
# AutoVibeIdea Batch 7 — 自然科学 for AI 可解释性 (低成本/推理only)
# nohup ./batch7.sh > batch7_run.log 2>&1 &

set -e
PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"

GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m'
LOG="${PROJECT_ROOT}/batch7_run.log"

log() {
    echo -e "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG"
}

TASKS=(
    "用物理学原理为AI模型提供可解释性理论基础（自然科学 for AI，非 AI for 自然科学），包括：(1) 统计力学视角的神经网络解释——用配分函数、自由能、相变理论解释小模型(ResNet-18, GPT-2等)的 loss landscape、generalization transition、grokking 现象，通过分析最后一层 hidden state 的统计分布建立 phase diagram；(2) 波动光学启发的 attention 可解释性——将 attention pattern 类比为衍射/干涉图样，用傅里叶分析和波动方程框架解释 attention head 的频率选择性，实验只需小模型推理+FFT分析；(3) 热力学第二定律与信息压缩——用熵增原理和最小自由能原理统一 information bottleneck、MDL、rate-distortion theory，解释为什么神经网络的中间层先记忆后压缩(deep learning的热力学相变)，实验基于小模型的逐层 hidden state 熵计算；(4) 经典力学(哈密顿力学)视角的梯度流与训练动力学——将SGD轨迹建模为哈密顿系统，用守恒量(能量、动量)解释为什么某些训练路径收敛到更可解释的解，分析 hidden state 的 Lyapunov 指数与泛化的关系；(5) 声学共振与模型内部表征的频谱分析——将模型各层的激活值视为\"振动模式\"，用模态分析(eigenmode decomposition)识别关键特征方向，建立\"共振频率\"与 concept encoding 的对应关系。约束条件：只用小模型推理(GPT-2/DistilBERT/ResNet-18级别)，不训练大模型；核心方法是分析 hidden states/attention/gradient 的数学结构；所有实验 CPU 或单张消费级 GPU 可跑；理论深度来自物理学而非工程tricks|ICML|Physics_for_XAI"
    "用化学/分子科学原理为AI模型提供可解释性理论基础（自然科学 for AI），包括：(1) 化学键理论启发的特征交互解释——将神经网络中特征之间的交互类比为共价键/离子键/范德华力，用键级(bond order)量化特征交互强度，从小模型最后几层 hidden state 的 Gram matrix 中提取\"化学键图\"来解释模型决策；(2) 分子轨道理论与神经网络的特征子空间——将 MO-LCAO (分子轨道-原子轨道线性组合) 思想迁移到 hidden representation 分析，用 SVD/PCA 分解 hidden state 得到\"成键轨道\"(有用特征)和\"反键轨道\"(噪声特征)，建立轨道能级与 feature importance 的定量关系；(3) 化学反应动力学与模型推理过程——将 transformer 的逐层推理类比为化学反应路径，用过渡态理论(TST)和 Arrhenius 方程描述 token representation 从输入到输出的\"反应坐标\"，从思维链(CoT)的中间状态提取\"活化能\"和\"反应速率\"；(4) 热力学平衡与模型的稳定表征——用化学平衡常数和Le Chatelier原理解释 hidden state 在 perturbation 下的稳定性，建立\"化学势\"与 adversarial robustness 的理论联系；(5) 催化理论与 prompt engineering——将 prompt 类比为催化剂(降低活化能但不改变反应产物)，用 Michaelis-Menten 动力学建模 prompt 对推理效率的影响，实验只需 API 调用测量不同 prompt 下的 CoT 长度和准确率。约束条件：核心是从化学理论中借用数学框架来解释AI，不是用AI做化学；只用小模型推理或 LLM API；分析 hidden states、CoT过程、attention pattern；CPU可跑|ICML|Chemistry_for_XAI"
    "用生物学/热力学/药理学原理为AI模型提供可解释性理论基础（自然科学 for AI），包括：(1) 进化生物学与神经网络的特征选择——将 hidden neurons 类比为\"物种\"，用适者生存和遗传漂变理论解释训练过程中哪些 neurons 存活(高激活)、哪些死亡(ReLU dead neurons)，从小模型各层的 neuron activation 统计建立\"种群动力学模型\"；(2) 免疫系统启发的模型鲁棒性解释——将 adversarial example 类比为\"病原体\"，模型的防御机制类比为先天免疫(batch norm)和适应性免疫(fine-tuning)，用克隆选择理论解释为什么某些 hidden 表征对扰动免疫，建立\"抗体亲和力\"与 feature robustness 的定量关系；(3) 药理学的剂量-反应模型与模型行为——用 Hill 方程和 sigmoid Emax 模型描述输入特征强度与模型输出的非线性关系，从 LLM 的 CoT 分析中提取\"EC50\"(半数有效浓度)来量化不同 prompt element 的\"药效\"，实验只需 API 调用；(4) 热力学自由能景观与 loss landscape 的统一——用蛋白质折叠的 energy landscape 理论(漏斗模型)解释神经网络的 loss landscape 结构，通过小模型的 Hessian 特征值分析建立\"折叠温度\"与 generalization 的关系；(5) 神经科学的突触可塑性与 attention 机制——用 Hebbian learning 和 spike-timing dependent plasticity(STDP) 解释 transformer attention 的学习动态，从训练好的小模型的 attention weight 矩阵中提取\"突触强度图\"，建立生物神经网络与人工attention的同构理论。约束条件：方向是用生物/医药/热力学的数学模型来解释AI，不是用AI做生物；只用小模型推理(GPT-2/BERT-base级别)或 LLM API 调用分析CoT；核心分析 hidden states、attention、neuron activation pattern；CPU或单卡可跑|ICML|Biology_for_XAI"
)

TOTAL=${#TASKS[@]}
log "${GREEN}AutoVibeIdea Batch 7 (自然科学 for AI 可解释性): $TOTAL 个研究方向${NC}"
log "约束: 小模型推理only / hidden state分析 / CPU可跑 / 自然科学→AI (非AI→自然科学)"
log ""

for i in "${!TASKS[@]}"; do
    IFS='|' read -r DIRECTION VENUE NAME <<< "${TASKS[$i]}"
    SEQ=$((i + 1))

    log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log "${GREEN}[$SEQ/$TOTAL] 启动: $NAME${NC}"
    log "  会议: $VENUE"
    log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    WORK_DIR="/tmp/autovibe_batch7_${NAME}"
    rm -rf "$WORK_DIR"
    mkdir -p "$WORK_DIR"/{outputs,refine-logs}
    ln -sf "$PROJECT_ROOT/skills" "$WORK_DIR/skills"
    ln -sf "$PROJECT_ROOT/venue-profiles" "$WORK_DIR/venue-profiles"
    ln -sf "$PROJECT_ROOT/tools" "$WORK_DIR/tools"
    cp "$PROJECT_ROOT/CLAUDE.md" "$WORK_DIR/"
    cp -r "$PROJECT_ROOT/.claude" "$WORK_DIR/" 2>/dev/null || true

    START_TIME=$(date +%s)
    log "开始时间: $(date '+%H:%M:%S')"

    if (cd "$WORK_DIR" && claude -p "你是 AutoVibeIdea 自动化科研 Agent。请完成以下任务:

1. 读取文件 skills/idea-pipeline/SKILL.md，这是你的完整工作流指令
2. 严格按照该文件中的 Pipeline 流程执行
3. 研究方向: \"${DIRECTION}\"
4. 目标会议: ${VENUE}
5. 使用所有可用工具 (WebSearch, Write, Read, Bash, Glob, Grep 等)
6. 所有输出使用中文，技术术语可保留英文
7. 不要询问任何问题，完全自主执行
8. 每个 Phase 完成后将决策记录到 outputs/PIPELINE_LOG.md
9. 关键约束：方向是「自然科学 for AI」而非「AI for 自然科学」——用物理/化学/生物的数学理论来解释AI模型的行为，不是用AI去做自然科学任务
10. 实验约束：只用小模型推理(GPT-2/BERT-base/ResNet-18)或 LLM API 调用，分析 hidden states/attention/CoT，CPU或单卡可跑，不训练大模型

现在请读取 skills/idea-pipeline/SKILL.md 并立即开始 Phase 1。" --dangerously-skip-permissions --verbose >> "$WORK_DIR/outputs/pipeline.log" 2>&1); then
        log "${GREEN}✅ [$SEQ/$TOTAL] $NAME 完成${NC}"
    else
        log "${RED}⚠️ [$SEQ/$TOTAL] $NAME 异常退出 (exit code: $?)${NC}"
    fi

    END_TIME=$(date +%s)
    DURATION=$(( (END_TIME - START_TIME) / 60 ))
    log "耗时: ${DURATION} 分钟"

    ARCHIVE_DIR="${PROJECT_ROOT}/archive/${NAME}_$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$ARCHIVE_DIR"
    cp -r "$WORK_DIR/outputs" "$ARCHIVE_DIR/" 2>/dev/null || true
    cp -r "$WORK_DIR/refine-logs" "$ARCHIVE_DIR/" 2>/dev/null || true
    log "归档到: $ARCHIVE_DIR"
    rm -rf "$WORK_DIR"
    log ""
done

log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
log "${GREEN}🎉 Batch 7 全部完成！${NC}"
ls -d "${PROJECT_ROOT}/archive"/*_for_XAI*/ 2>/dev/null | while read dir; do log "  📁 $dir"; done
