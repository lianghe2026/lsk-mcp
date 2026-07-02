from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# =========================
# 🧠 MCP 输入结构
# =========================
class MCPRequest(BaseModel):
    tool: str
    text: str
    level: str = "beginner"


# =========================
# 🧠 LSK-V1 教练核心系统
# =========================
def lsk_v1_coach(text: str, level: str):

    # ---- 重心控制 ----
    if "重心" in text:
        return "重心稍微前移，膝盖放松，身体保持稳定，压力分布在前后脚之间"

    # ---- 刹车 ----
    if "刹车" in text:
        return "后脚轻压尾部逐步减速，不要突然踩死"

    # ---- 转弯 ----
    if "转弯" in text:
        return "先带肩膀方向，身体跟随，板子自然进入弯道"

    # ---- 泵道 ----
    if "泵道" in text or "pumping" in text:
        return "利用身体上下节奏推动速度，不要用力踩板"

    # ---- 新手常见问题 ----
    if "站不稳" in text:
        return "降低重心，脚放宽一点，找到板面中心点"

    return "请描述具体动作问题：重心 / 刹车 / 转弯 / 泵道"


# =========================
# 🧠 MCP 主入口
# =========================
@app.post("/mcp")
def mcp(req: MCPRequest):

    # 🎯 你的AI教练工具
    if req.tool == "skate_coach":

        reply = lsk_v1_coach(req.text, req.level)

        return {
            "tool": "skate_coach",
            "reply": reply,
            "level": req.level
        }

    # 🧠 其他系统工具（未来扩展）
    return {
        "tool": "system",
        "reply": "未识别工具，已交给默认系统处理"
    }