"""
MCP 运维插件集 — 17 个插件 92 个 Tool (v2.1)

插件分组:
  process_plugin           — 进程巡检/控制 (12)
  disk_plugin              — 磁盘/IO/大文件 (5)
  memory_plugin            — 内存画像 (5)
  network_plugin           — 网络诊断 (8)
  security_plugin          — 安全审计 (12)
  system_plugin            — 系统概览/日志/定时器 (12)
  container_plugin         — Docker/Podman (3)
  health_config_plugin     — 健康评分配置 (2)
  rag_plugin               — RAG 知识库 + 文档同步 (3)
  threat_hunt_plugin       — 威胁狩猎 (1)
  ops_plugin               — 文件识别/读取/截断/清理/日志轮转 (5)
  service_plugin           — 服务管理 (1)
  config_plugin            — 配置对比/备份/恢复/sysctl (4)
  network_security_ops     — 防火墙规则/刷 DNS (3)
  user_pkg_plugin          — 用户/包管理 (6)
  sandbox_plugin           — Docker 沙箱 (2)
  backup_plugin            — 备份创建/列表/恢复/清理 (4)
  sensitive_rules_plugin   — 敏感规则库管理 (3)

风险分布:
  read_only  — 65 个 (只读感知，自动放行)
  restricted — 17 个 (受限操作，需 sudo 组成员 + 确认弹窗)
  dangerous  — 9 个  (高危操作，仅 root + 确认弹窗)
  critical   — 1 个  (致命操作，需 root + 强制确认 + 保护名单)

导出:
  registry   — MCPToolRegistry 全局注册中心
  MCPTool    — Tool 定义类
  RiskLevel  — 风险等级枚举
"""
from app.mcp_plugins.base import registry, MCPTool, RiskLevel

__all__ = ["registry", "MCPTool", "RiskLevel"]