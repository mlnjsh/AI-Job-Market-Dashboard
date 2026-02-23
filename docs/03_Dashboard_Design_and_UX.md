# 3. Dashboard Design & User Experience

## 3.1 Narrative Structure: Four-Act Story Flow
The dashboard’s information architecture implements deliberate narrative progression that builds understanding and motivates action.

### 3.1.1 Act I: Current State — "Where We Are"
Establishing empirical grounding through high-level market overview:
- Aggregate metrics: Total AI-related job postings (2,000+ in synthetic dataset, scalable), median compensation by category, geographic distribution
- Global opportunity map: Choropleth posting density with metropolitan drill-down
- Role category breakdown: Relative size and compensation positioning
- Key insight anchoring: AI/ML roles at 0.84% of total job postings with 88% year-on-year hiring growth ([Source](#))

Design principle: Accessibility for novice users; minimal cognitive load; clear context provision through tooltips and definitions.

### 3.1.2 Act II: Emerging Forces — "What’s Changing"
Dynamic trend revelation through temporal visualization:
- Animated timeline: Role proliferation 2020-2025 with inflection highlighting
- Skill demand shift analysis: Rising (MLOps, agent orchestration) and declining (routine model training) competencies
- Industry adoption curves: Technology leadership, financial services acceleration, healthcare regulatory navigation
- Geographic redistribution: Remote normalization, secondary hub emergence

Key narrative: The 2022-2023 Generative AI inflection and 2024-2025 Agentic AI emergence as structural discontinuities, not mere acceleration.

### 3.1.3 Act III: Future Scenarios — "Where We’re Headed"
Predictive intelligence with uncertainty communication:

| Visualization Element | Purpose | Uncertainty Representation |
|---|---|---|
| Scenario fan charts | Growth projection ranges | 80% confidence intervals widening with horizon |
| Role transformation pathways | Career evolution possibilities | Probability-weighted branching structures |
| Skill demand forecasts | Learning investment guidance | Prediction intervals with explicit model limitations |
| Automation risk heatmaps | Displacement vulnerability assessment | Confidence bands by task decomposition granularity |

Critical design choice: Explicit confidence communication prevents false precision while enabling meaningful planning.

### 3.1.4 Act IV: Actionable Intelligence — "What To Do"
Personalized recommendation generation:

| User Segment | Primary Tool | Output Format |
|---|---|---|
| Job seekers | Skill gap analyzer + pathway explorer | Prioritized learning sequence with ROI estimates |
| Hiring managers | Competitive positioning benchmark | Offer calibration guidance with market percentile |
| Educators | Curriculum alignment analyzer | Modernization priority ranking with demand trajectory |
| Researchers | Data export + methodology documentation | Reproducible dataset with explicit assumptions |

## 3.2 Interactive Visualization Layer

### 3.2.1 Global Opportunity Map: Geographic Heat Mapping
Multi-layer information architecture:

| Layer | Encoding | Interaction |
|---|---|---|
| Base | Choropleth: job posting density by country/region | Hover: total count, median compensation, top roles |
| Overlay 1 | Proportional circles: metropolitan area concentration | Click: drill-down to city profile with employer breakdown |
| Overlay 2 | Color shift: growth rate (year-over-year change) | Toggle: absolute vs. relative growth |
| Overlay 3 | Contour lines: cost-of-living adjusted compensation | Comparison: nominal vs. purchasing-power parity |

Animation: Time progression showing hub emergence and remote work diffusion 2020-2025.

### 3.2.2 Role Evolution Timeline: Animated Career Pathways
Network visualization with temporal dynamics:
- Nodes: Specific positions, sized by market volume, colored by role family
- Edges: Observed transition frequencies, thickness indicating probability
- Animation: Pathway viability evolution—some routes expanding (software engineer → ML engineer), others contracting (data analyst → traditional BI)
- User control: Filter by starting role, target role, or intermediate positions; pause at specific periods

### 3.2.3 Compensation Explorer: Filterable Salary Benchmarks
Multi-dimensional distribution analysis:

| Visualization | Application | Filter Dimensions |
|---|---|---|
| Violin/box plots | Full distribution shape with outliers | Role, experience, location, company stage, industry |
| Histogram | Personal positioning within market | Custom range selection |
| Time-series overlay | Historical trend and projection | Inflation-adjusted option |
| Comparison mode | Side-by-side scenario evaluation | Up to 3 configurations with synchronized scales |

Equity-adjusted view: Risk-adjusted total compensation incorporating company stage and volatility.

### 3.2.4 Skill Demand Forecast: Predictive Trend Lines
Emerging skill detection and lifecycle tracking:
- Primary view: Demand index (2025=100) with 80% confidence intervals through 2030
- Skill cluster analysis: Co-occurrence networks revealing complementary competencies
- Emergence highlighting: Skills with >100% recent growth from small base
- Portfolio optimization: Combined demand for skill sets with diversification benefit quantification

## 3.3 User Control Mechanisms

### 3.3.1 Multi-Select Filters: Role, Industry, Experience, Location

| Filter Category | Options | Interaction Pattern |
|---|---|---|
| Role taxonomy | 12 specific titles + 4 category aggregates | Hierarchical selection with count indicators |
| Industry vertical | 7 sectors with sub-segmentation | Multi-select with dependency-aware constraints |
| Experience level | Entry (0-2yr), Mid (3-5yr), Senior, Executive | Range slider with snap points |
| Location | 12 metros + remote + custom region builder | Geographic search with autocomplete |

State management: Persistent across visualization transitions; URL-encodable for sharing.

### 3.3.2 Time Range Slider: Historical to Projected Views
- Dual-handle implementation: Arbitrary interval selection
- Preset buttons: “Last 12 months,” “Pre/post ChatGPT,” “Full history,” “Projection only”
- Animation controls: Play/pause/reset for temporal progression
- Synchronization: All visualizations update consistently with range selection

### 3.3.3 Comparison Mode: Side-by-Side Role Analysis

| Feature | Implementation |
|---|---|
| Panel configuration | 2-3 side-by-side with synchronized axes |
| Independent filtering | Each panel maintains separate parameter set |
| Difference highlighting | Visual emphasis of gaps and ratios |
| Statistical annotation | Significance indicators where applicable |
| Export capture | Static image or parameterized URL |

### 3.3.4 Personalized Dashboard Views: User-Defined Parameters

| Functionality | Implementation |
|---|---|
| Save configuration | Named views with full filter state |
| Alert thresholds | Notification triggers for significant metric changes |
| Bookmark sharing | Persistent URLs with embedded parameters |
| Update subscription | Email/notification on data refresh |
