#!/bin/bash
# AutoVibeIdea 快速启动脚本
# 用法:
#   ./run.sh                           # 交互模式
#   ./run.sh "研究方向"                  # 全流程
#   ./run.sh "研究方向" VLDB             # 指定会议
#   ./run.sh --survey "研究方向"         # 只跑文献调研
#   ./run.sh --gen "研究方向"            # 只跑想点子
#   ./run.sh --screen "idea描述" ICML    # 只跑筛选
#   ./run.sh --refine "idea描述"         # 只跑精炼
#   ./run.sh --daemon "研究方向" VLDB    # 后台运行 (nohup)
#   ./run.sh --status                    # 查看运行状态

set -e
cd "$(dirname "$0")"

# 颜色
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# 检查 Claude Code
if ! command -v claude &> /dev/null; then
    echo "错误: 未找到 claude 命令。请先安装 Claude Code:"
    echo "  npm install -g @anthropic-ai/claude-code"
    exit 1
fi

# 检查 Codex MCP (仅提示，不阻塞)
if claude mcp list 2>/dev/null | grep -q "codex"; then
    echo -e "${GREEN}Codex MCP: 已配置${NC}"
else
    echo -e "${YELLOW}提示: Codex MCP 未检测到。如需外部 LLM 评审，请运行:${NC}"
    echo "  claude mcp add codex -s user -- codex mcp-server"
fi

# 确保 outputs 目录存在
mkdir -p outputs refine-logs

MODE="${1:---interactive}"
DIRECTION="$1"
VENUE="${2:-ICML}"

case "$MODE" in
    --interactive|-i)
        echo -e "${GREEN}AutoVibeIdea 交互模式${NC}"
        echo "进入 Claude Code 后，可用的 Skills:"
        echo "  /idea-pipeline \"研究方向\" -- venue: ICML    全流程"
        echo "  /lit-survey \"研究方向\"                       文献调研"
        echo "  /idea-gen \"研究方向\"                         想点子"
        echo "  /idea-screen \"idea\" -- venue: VLDB          多维筛选"
        echo "  /idea-refine \"idea\"                          深度精炼"
        echo ""
        claude
        ;;
    --survey)
        echo -e "${GREEN}运行文献调研: $2${NC}"
        claude -p "/lit-survey \"$2\"" --verbose
        ;;
    --gen)
        echo -e "${GREEN}运行想点子: $2${NC}"
        claude -p "/idea-gen \"$2\"" --verbose
        ;;
    --screen)
        echo -e "${GREEN}运行多维筛选 (venue: ${3:-ICML}): $2${NC}"
        claude -p "/idea-screen \"$2\" -- venue: ${3:-ICML}" --verbose
        ;;
    --refine)
        echo -e "${GREEN}运行深度精炼: $2${NC}"
        claude -p "/idea-refine \"$2\"" --verbose
        ;;
    --daemon)
        DIRECTION="$2"
        VENUE="${3:-ICML}"
        echo -e "${GREEN}AutoVibeIdea 后台模式${NC}"
        echo -e "方向: $DIRECTION"
        echo -e "会议: $VENUE"
        echo "日志: outputs/pipeline.log"
        echo ""
        # 写入临时启动脚本避免引号嵌套问题
        cat > outputs/.run_pipeline.sh << RUNEOF
#!/bin/bash
cd "$(pwd)"
claude -p "/idea-pipeline \"${DIRECTION}\" -- venue: ${VENUE}" --verbose 2>&1 | tee outputs/pipeline.log
date -Iseconds > outputs/DONE
RUNEOF
        chmod +x outputs/.run_pipeline.sh
        nohup bash outputs/.run_pipeline.sh &
        BGPID=$!
        echo "后台进程 PID: $BGPID"
        echo $BGPID > outputs/pipeline.pid
        echo -e "${GREEN}Pipeline 已在后台启动。${NC}"
        echo "  查看进度: ./run.sh --status"
        echo "  查看日志: tail -f outputs/pipeline.log"
        echo "  停止运行: kill \$(cat outputs/pipeline.pid)"
        ;;
    --status)
        echo -e "${GREEN}AutoVibeIdea 状态${NC}"
        echo ""
        if [ -f outputs/DONE ]; then
            echo -e "${GREEN}✅ Pipeline 已完成${NC}"
            cat outputs/DONE
        elif [ -f outputs/pipeline.pid ] && kill -0 "$(cat outputs/pipeline.pid)" 2>/dev/null; then
            echo "🔄 Pipeline 运行中 (PID: $(cat outputs/pipeline.pid))"
        else
            echo "⏹ Pipeline 未在运行"
        fi
        echo ""
        if [ -f outputs/PIPELINE_STATE.json ]; then
            echo "状态文件:"
            cat outputs/PIPELINE_STATE.json
        fi
        echo ""
        if [ -f outputs/PIPELINE_LOG.md ]; then
            echo "最新日志:"
            tail -20 outputs/PIPELINE_LOG.md
        fi
        ;;
    --help|-h)
        echo "AutoVibeIdea - AI 科研选题自动化工作流"
        echo ""
        echo "用法:"
        echo "  ./run.sh                              交互模式"
        echo "  ./run.sh \"研究方向\"                    全流程 (默认 ICML)"
        echo "  ./run.sh \"研究方向\" VLDB               全流程 (指定会议)"
        echo "  ./run.sh --survey \"研究方向\"            只跑文献调研"
        echo "  ./run.sh --gen \"研究方向\"               只跑想点子"
        echo "  ./run.sh --screen \"idea\" ICML          只跑筛选"
        echo "  ./run.sh --refine \"idea\"               只跑精炼"
        echo "  ./run.sh --daemon \"研究方向\" VLDB      后台运行 (nohup)"
        echo "  ./run.sh --status                       查看运行状态"
        echo ""
        echo "支持的会议: ICML, VLDB, NeurIPS"
        echo "输出目录: outputs/, refine-logs/"
        ;;
    *)
        # 默认: 当第一个参数不是 flag 时，当作研究方向跑全流程
        echo -e "${GREEN}AutoVibeIdea 全流程${NC}"
        echo -e "方向: $DIRECTION"
        echo -e "会议: $VENUE"
        echo ""
        claude -p "/idea-pipeline \"$DIRECTION\" -- venue: $VENUE" --verbose
        ;;
esac
