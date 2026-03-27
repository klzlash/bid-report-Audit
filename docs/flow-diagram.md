# Stock Analysis Flow Diagram

```mermaid
flowchart TB
    subgraph Data["数据采集层"]
        direction LR
        Tushare[Tushare]
        AkShare[AkShare]
        Baostock[Baostock]
        YFinance[YFinance]
        Pytdx[Pytdx]
        Efinance[Efinance]
    end

    subgraph Core["核心分析层"]
        direction TB
        TechIndicator[技术指标分析]
        ChipAnalysis[筹码分布分析]
        RealtimeQuote[实时行情]
    end

    subgraph AI["AI 分析层"]
        direction LR
        TechAgent[Technical Agent]
        IntelAgent[Intel Agent]
        RiskAgent[Risk Agent]
        PortfolioAgent[Portfolio Agent]

        subgraph Decision["决策 Agent"]
            DecisionAgent[Decision Agent]
        end

        TechAgent --> DecisionAgent
        IntelAgent --> DecisionAgent
        RiskAgent --> DecisionAgent
        PortfolioAgent --> DecisionAgent
    end

    subgraph Output["报告与通知"]
        direction LR
        Report[报告生成]
        Notification[通知推送]
        Storage[数据存储]
    end

    Data --> Core
    Core --> AI
    AI --> Output

    style Data fill:#e1f5fe,stroke:#01579b
    style Core fill:#fff3e0,stroke:#e65100
    style AI fill:#e8f5e9,stroke:#2e7d32
    style Output fill:#fce4ec,stroke:#c2185b
```

```mermaid
flowchart LR
    subgraph Input["输入"]
        Stocks[股票列表]
        Config[配置项]
        LLM[LLM 模型]
    end

    subgraph Process["处理流程"]
        Fetch[数据抓取] --> Analyze[分析处理]
        Analyze --> AI[AI 决策]
        AI --> Report[生成报告]
    end

    subgraph Output["输出"]
        Notification[通知推送]
        Storage[数据库存储]
        API[API 响应]
    end

    Input --> Process
    Process --> Output

    style Input fill:#e3f2fd,stroke:#1565c0
    style Process fill:#f3e5f5,stroke:#7b1fa2
    style Output fill:#e0f2f1,stroke:#00695c
```
