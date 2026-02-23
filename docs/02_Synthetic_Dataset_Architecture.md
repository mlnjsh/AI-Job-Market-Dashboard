# 2. Synthetic Dataset Architecture

## 2.1 Data Generation Methodology
The synthetic dataset construction addresses the fundamental challenge of dashboard development without access to proprietary compensation databases or comprehensive job posting archives. The methodology prioritizes statistical realism over simple random sampling, ensuring generated records maintain internally consistent relationships grounded in observable market patterns.

### 2.1.1 Python-Based Synthetic Data Engine
The generation engine implements multi-stage probabilistic simulation with explicit parameter documentation:

```python
# Core generation parameters
np.random.seed(42)
n_records = 2000
date_range = pd.date_range('2020-01-01', '2025-12-31', freq='M')

# Role distribution with temporal evolution
role_weights = {
    'Machine Learning Engineer': 0.25, # Mature, stable growth
    'Data Scientist': 0.20,            # Established, moderate growth
    'AI Research Scientist': 0.10,     # Concentrated, elite
    'Deep Learning Engineer': 0.12,    # Specialized, steady
    'Computer Vision Engineer': 0.08,  # Domain-specific
    'NLP Engineer': 0.08,              # Transformed by LLMs
    'AI Product Manager': 0.07,        # Emerging leadership
    'AI Ethicist': 0.03,               # Regulatory-driven growth
    'Generative AI Developer': 0.04,   # Explosive 2023+ growth
    'Agentic AI Architect': 0.03       # Frontier emergence 2024+
}
```

Conditional distribution modeling preserves realistic correlations: salary distributions combine lognormal base generation with multiplicative adjustments for experience level (1.0× entry, 1.4× mid, 2.2× senior, 3.5× executive), geographic market tier (1.0× tier-3, 1.3× tier-2, 1.6× tier-1, 2.0× premium), and temporal trends (8% annual baseline growth with role-specific acceleration).

### 2.1.2 Statistical Distributions Grounded in Market Research
Parameter calibration draws from multiple authoritative sources with explicit documentation:

| Source | Application | Key Parameters |
|---|---|---|
| Lightcast 2025 Generative AI Job Market | Compensation baselines | ML Engineer $185K median, GenAI Engineer $195K median |
| Tony Blair Institute AI Labor Analysis | Geographic premiums, adoption timelines | 10% effective adoption by 2030 (tailwind scenario) |
| World Economic Forum Future of Jobs 2025 | Growth projections, skill evolution | 78M net job shifts by 2030, 86% employer AI impact expectation |
| Morgan Stanley AI Economic Analysis | Agentic AI value projections | $490B annual from agentic AI, $430B from embodied AI |
| Stanford Digital Economy Lab | Differential employment impacts | 6% decline young workers high-exposure, 8% growth 35-49 |
| McKinsey Global AI Survey 2025 | Industry adoption patterns | 87% professional/scientific, 86% finance/insurance adoption |

Copula-based methods preserve correlation structures: experience-salary correlation 0.6, location-salary correlation 0.4, role-salary correlation 0.5, with appropriate variation around central tendencies.

### 2.1.3 Validation Against Real-World Benchmarks
Multi-level validation ensures synthetic data plausibility:

| Validation Level | Method | Acceptance Criteria |
|---|---|---|
| Macro Aggregate | Compare totals against published market size estimates | Within 15% of established benchmarks |
| Distribution Shape | Kolmogorov-Smirnov tests against compensation surveys | p > 0.05 for non-rejection |
| Correlation Structure | Cross-tabulation validation of conditional relationships | Plausible sign and magnitude |
| Micro Plausibility | Expert review of individual record coherence | No anomalous skill-compensation combinations |
| Temporal Consistency | Visual inspection of trend alignment with known inflection points | ChatGPT November 2022 acceleration captured |

## 2.2 Core Data Dimensions
The dataset architecture enables multi-faceted analysis across eight primary dimensions:

### 2.2.1 Job Taxonomy: ML, AI, Generative AI, Agentic AI Roles

| Category | Representative Titles | Market Maturity | 2025 Share | Projected 2030 Growth |
|---|---|---|---|---|
| Machine Learning | ML Engineer, MLOps Engineer, ML Platform Engineer, Research Scientist | Mature | 35% | 8-12% annual |
| AI (General) | AI Engineer, AI Architect, Computer Vision Engineer, NLP Engineer | Established | 30% | 10-15% annual |
| Generative AI | GenAI Developer, Prompt Engineer, LLM Specialist, GenAI Product Manager | Rapid growth | 25% | 15-25% annual |
| Agentic AI | Agent Designer, Orchestration Engineer, Autonomous Systems Engineer, Human-AI Interaction Designer | Emerging | 10% | 25-40% annual |

Role definitions evolve with market maturation: Prompt Engineering shows bifurcation between routine optimization (commoditizing) and sophisticated system design (premium); Agentic AI roles remain fluid with highest definitional uncertainty but strongest growth trajectory.

### 2.2.2 Industry Verticals: Technology, Finance, Healthcare, Manufacturing, Education, Government

| Industry | 2025 Share | AI Adoption Stage | Role Composition Characteristics |
|---|---|---|---|
| Technology | 35% | Mainstream/Optimizing | Research and infrastructure concentration; highest equity compensation |
| Financial Services | 18% | Rapid acceleration | Compliance-heavy; explainability requirements; strong GenAI adoption |
| Healthcare | 12% | Early mainstream | Safety-critical; regulatory constraints; diagnostic and operational focus |
| Manufacturing | 14% | Early adoption | Operational technology integration; edge deployment emphasis |
| Retail/Ecommerce | 10% | Rapid acceleration | Customer-facing applications; recommendation systems; logistics optimization |
| Education | 6% | Emerging | Administrative automation; personalized learning; institutional inertia |
| Government | 5% | Emerging | Security clearance requirements; procurement-driven; public service mission |

### 2.2.3 Geographic Distribution: Major Tech Hubs and Emerging Markets

| Tier | Markets | 2025 Share | Compensation Premium | Growth Trajectory |
|---|---|---|---|---|
| Tier 1 (Premium) | San Francisco Bay Area, Seattle, New York, London, Beijing | 30% | 60-80% above national median | Maturing; 12-15% annual growth |
| Tier 2 (Established) | Austin, Toronto, Berlin, Singapore, Tel Aviv, Bangalore | 25% | 15-35% premium | Accelerating; 20-25% annual |
| Tier 3 (Emerging) | Denver, Atlanta, Lisbon, Warsaw, São Paulo, Dubai | 20% | Baseline to 15% premium | Rapid growth; 30-35% annual |
| Distributed/Remote | Location-agnostic | 25% | Variable; often location-adjusted | Normalizing post-pandemic |

Remote work ratio varies systematically: infrastructure/research roles 20-35% remote-friendly; applied development/consulting 60-80% remote; fully distributed organizations 15% of market with growing share.

### 2.2.4 Compensation Structures: Base Salary, Equity, Total Compensation

| Component | Modeling Approach | Range (Typical) | Key Variation Drivers |
|---|---|---|---|
| Base Salary | Log-normal with location/experience/role adjustments | $70K–$280K | Geographic tier, experience level, role scarcity |
| Equity/Equity-like | Stage-dependent: RSUs (public), options (private), profit interests (LLCs) | 15-50% of TC at startups; 5-15% at public | Company stage, valuation trajectory, liquidation |
| Bonus | Performance and company outcome dependent | 10-25% of base | Industry norms, individual performance, company results |
| Benefits Valuation | Composite score 1-10 (health, retirement, PTO) | Implicit in total compensation | Company size, industry competitiveness, geographic norms |

Total compensation modeling incorporates risk-adjusted equity valuation: early-stage startup equity valued at 25-50% of nominal for volatility discount; late-stage private at 75-90%; public company RSUs at 95-100%.

## 2.3 Temporal & Predictive Features

### 2.3.1 Historical Job Posting Trends (2020–2025)

| Period | Characteristic Pattern | Key Drivers |
|---|---|---|
| 2020–2021 | Pandemic disruption and recovery; 15% growth dip then 25% surge | Digital transformation acceleration; remote work normalization |
| 2022 | Early generative AI experimentation; selective cooling in late year | Economic uncertainty; pre-ChatGPT limited LLM deployment |
| 2023 | Explosive acceleration: 45-60% annual growth in GenAI roles | ChatGPT, GPT-4, DALL-E releases; enterprise pilot proliferation |
| 2024 | Normalization and differentiation; infrastructure optimization focus | Production deployment challenges; cost and reliability pressures |
| 2025 | Agentic AI emergence; role definition crystallization | Autonomous system capabilities; multi-agent orchestration interest |

Monthly granularity enables seasonal pattern identification (December-January slowdown, September-October acceleration) and event-specific analysis (major model release impacts, funding cycle correlations).

### 2.3.2 Growth Projection Algorithms (2025–2030)
Ensemble forecasting combines multiple methodological approaches:

| Method | Application | Key Parameters |
|---|---|---|
| Exponential Smoothing | Short-term trend continuation | 0.3 smoothing factor for stability |
| Logistic Diffusion | Technology adoption S-curves | Inflection timing by role maturity |
| Econometric Modeling | Macro-factor integration | GDP growth, investment flows, regulatory indices |
| Expert Elicitation | Structural break anticipation | Survey-based scenario parameters |

**Scenario Structure:**

| Scenario | Assumptions | GenAI Role Growth | Agentic AI Role Growth | Aggregate AI Employment |
|---|---|---|---|---|
| Conservative | Regulatory constraints, economic headwinds, technical limitations | 10% annual | 20% annual | 5% annual |
| Baseline | Continued gradual adoption, moderate investment, steady progress | 18% annual | 35% annual | 12% annual |
| Accelerated | Breakthrough capabilities, competitive pressure, favorable policy | 30% annual | 60% annual | 25% annual |

### 2.3.3 Automation Risk Scoring by Role Category
Multi-factor assessment framework (0-100 scale, higher = greater displacement risk):

| Factor | Weight | Measurement Approach |
|---|---|---|
| Routine cognitive task exposure | 40% | O*NET task classification + LLM capability alignment |
| Routine manual task exposure | 25% | Robotics and physical automation trajectory |
| Non-routine cognitive complementarity | 20% | Judgment, creativity, stakeholder interaction |
| Human interaction intensity | 15% | Trust-building, negotiation, emotional intelligence |

**Role Category Risk Distribution:**

| Category | Risk Range | Primary Exposure Pattern |
|---|---|---|
| Data entry, basic analysis | 75-90 | High routine cognitive; limited complementarity |
| Traditional software engineering (junior) | 55-70 | Code generation automation; architecture remains human |
| ML Engineering (production focus) | 35-50 | Augmentation dominant; infrastructure complexity protects |
| AI Research, creative direction | 15-30 | Judgment-intensive; breakthrough dependency |
| AI Ethics, human-AI interaction | 10-25 | Governance and oversight demand increases with capability |

### 2.3.4 Skill Obsolescence Velocity Metrics
Skill lifecycle modeling with depreciation rate estimation:

| Skill Category | Half-Life | Examples | Strategic Implication |
|---|---|---|---|
| Framework-specific | 2-3 years | TensorFlow 1.x → 2.x migration, JAX emergence | Continuous refresh required; shallow investment |
| Platform-specific | 4-5 years | AWS SageMaker, Azure ML service evolution | Multi-platform fluency reduces lock-in risk |
| Foundational | 10+ years | Linear algebra, probability, software engineering | Deep investment justified; durable returns |
| Emerging (high velocity) | 1-2 years | Prompt engineering best practices, agent frameworks | Early-mover advantage; rapid commoditization risk |

## 2.4 Skills & Competency Framework

### 2.4.1 Technical Skills: Frameworks, Cloud Platforms, MLOps Tools

| Domain | Key Competencies | Market Share / Demand Trajectory |
|---|---|---|
| Deep Learning Frameworks | PyTorch (research dominance, 60% share), TensorFlow (35%), JAX (5%) | PyTorch gaining production share; JAX emerging for training efficiency |
| Cloud Platforms | AWS (55% market), Azure (30%), GCP (15%) | Multi-cloud competency premium 12-18% |
| MLOps Infrastructure | Kubernetes, MLflow, Kubeflow, feature stores | 340% growth 2022-2024; platform consolidation emerging |
| Inference Optimization | ONNX, TensorRT, vLLM, quantization, edge deployment | Fastest-growing category; 180% increase in job requirements |

### 2.4.2 Emerging Competencies: Prompt Engineering, Agent Orchestration, AI Ethics

| Competency | Emergence Timeline | Current Status | Projection |
|---|---|---|---|
| Prompt Engineering | 2022-2023 | Bifurcating: routine commoditizing, sophisticated premium | Explicit role requirements declining; implicit expectation rising |
| Agent Orchestration | 2024-2025 | Emerging skill; limited standardized training | 400% growth projected; highest skill premium |
| AI Ethics & Safety | 2023-2025 | Regulatory-driven institutionalization; maturity varies | Dedicated roles growing 45% annually; embedded requirements universalizing |
| Multimodal AI Development | 2024-2025 | Vision-language, speech-text integration | Mainstream adoption 2026-2027 |

### 2.4.3 Cross-Functional Requirements: Domain Expertise, Communication

| Competency Category | Integration Pattern | Compensation Impact | Development Pathway |
|---|---|---|---|
| Domain Expertise | Healthcare, finance, manufacturing, legal specific | 20-35% premium for demonstrated application | Graduate training + practice experience; rarely pure technical transition |
| Communication & Stakeholder Management | Increasing requirement with seniority; 78% senior postings vs. 34% entry | Enables leadership trajectory | Practice-based; mentorship; cross-functional project exposure |
| Product Sense & User Empathy | Distinguishes engineering execution from value creation | Critical for product management and entrepreneurial paths | Startup experience; customer-facing roles; design thinking training |

### 2.4.4 Certification & Credential Pathways

| Credential Type | Examples | Market Recognition | Strategic Value |
|---|---|---|---|
| Cloud Provider Certifications | AWS ML Specialty, Azure AI Engineer Associate, GCP Professional ML Engineer | Strong employer recognition; screening tool | 8-15% compensation premium; interview access facilitator |
| Vendor-Neutral Technical | TensorFlow Developer Certificate, professional data science certifications | Moderate; portability advantage | Skill demonstration; less platform lock-in signaling |
| Academic Degrees | PhD (research roles, 36%), MS (13% wage premium), BS (baseline) | Role-dependent; declining exclusivity | Research access; credential inflation in competitive markets |
| Emerging Specialized | GenAI credentials, AI ethics certifications, agent framework training | Early stage; variable quality | First-mover advantage; rapid standardization expected |
