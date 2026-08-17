# logging_config.py
import sys
from loguru import logger

# [方式B] 给所有 record 的 extra 注入默认 trace_id:
# 任何未通过 logger.bind(...) / logger.contextualize(...) 绑定 trace_id 的日志,
# 自动显示 "-", 永不抛 KeyError; 请求链路内的日志由 contextualize 覆盖真实值。
logger = logger.patch(lambda record: record["extra"].setdefault("trace_id", "-"))

# 移除默认配置
logger.remove()

# 开发环境：彩色输出到控制台
logger.add(
    sys.stdout,
    colorize=True,
    format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{extra[trace_id]}</cyan> | <level>{message}</level>",
    level="DEBUG",
    enqueue=True,          # 异步写入,多线程/协程安全
)

# 生产环境：JSON 格式输出到文件（方便 ELK/Loki 采集）
logger.add(
    "logs/agent_{time:YYYY-MM-DD}.log",
    format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {name}:{function}:{line} | {message}",
    rotation="100 MB",     # 或 "1 day"
    retention="7 days",
    compression="zip",
    level="INFO",
    enqueue=True,
    encoding="utf-8",      # ★ Windows 下必须,否则中文日志编码炸
)
