"""
LLM 适配层 — 主编排逻辑

职责: 将安全护栏 + MCP 工具 + LLM Provider + 前端 SSE 编织为完整对话链路

模块结构:
    chat_stream()           — 主入口 async generator, 编排完整对话循环

调用方: api/chat.py 通过 POST /api/chat/send → SSE StreamingResponse
"""
import asyncio
import json
import os
from app.mcp_plugins.base import registry
from app.core.platform_detect import _get_platform_info as get_platform_info
from app.core.intent_filter import check_jailbreak

# 缓存: platform info 在进程生命周期内不变, 只构建一次
_cached_platform=None

def _get_platform_cached():
    global _cached_platform
    if _cached_platform is None:
        _cached_platform=get_platform_info()
    return _cached_platform

"""
方法: check_user_input(), 安全检查前置 — 仅拦截已知越狱签名

v4.0: 意图分类交给 LLM, 这里只做快速签名拦截
语义审查在 SecurityAgent._llm_review_input() 中完成

Returns (allowed, reason, risk_level):
    allowed=True,  reason="OK"  -> 签名层通过, 送 LLM (LLM 会做语义审查)
    allowed=False, reason="..."  -> 已知越狱签名, 直接拦截
"""
def check_user_input(user_input):
    if not user_input or not user_input.strip():
        return False, "输入为空", "blocked"

    #快速签名拦截 (0.1ms)
    is_jailbreak, hits=check_jailbreak(user_input)
    if is_jailbreak:
        return False, "安全拦截: 检测到越狱签名 — {}".format(hits[0]), "jailbreak"

    return True, "OK", "safe"

"""
方法: chat_stream(), 主入口
"""
async def chat_stream(user_input, history=None, session_id=""):
    """v4.3: LangChain ReAct + PlanAndExecute 双模 Agent"""
    from app.llm.langchain_agent import react_chat, plan_execute_chat
    
    #仅问候走 ReAct, 其余全走 PlanExecute
    greeting_kw=["你好","hello","hi","帮助","help","版本","version","介绍","你是谁"]
    is_simple=any(kw in user_input.lower() for kw in greeting_kw) and len(user_input)<20
    
    if is_simple:
        async for event in react_chat(user_input):
            yield event
    else:
        async for event in plan_execute_chat(user_input, session_id=session_id):
            yield event