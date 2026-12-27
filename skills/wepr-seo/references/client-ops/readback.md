# 排名与 AI 引用复核

运行 python3 scripts/check-readback.py export.json。每个文件对应同一项目和约定的两个完整观察窗。以下为模拟输入：

    {"rank_pairs":[{"before":{"source":"GSC","query":"示例","page":"/a","market":"CN","device":"mobile","complete":true,"position":12},"after":{"source":"GSC","query":"示例","page":"/a","market":"CN","device":"mobile","complete":true,"position":9}}],"answers":[{"platform":"A","searched":true,"cited":false}]}

逐对输出名次变化，正数代表提升。确保导出时已对齐周期、搜索类型和筛选条件；脚本不代替人工核对日期。每条回答代表一次独立采样，输入前按请求 ID 去重。searched 代表确实执行联网搜索，cited 代表引用目标域名，不是仅提及品牌。空分母输出 null。不同平台和不同问题集不做市场份额推断。
