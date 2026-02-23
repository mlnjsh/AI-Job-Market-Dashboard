# 6. Technical Implementation & Deployment

## 6.1 GitHub Integration Architecture

### 6.1.1 Repository Structure: Data, Code, Documentation, Live Dashboard

```
ai-job-market-dashboard/
├── data/
│   ├── raw/                 # Source data and generation parameters
│   ├── processed/           # Analysis-ready datasets (CSV, Parquet)
│   └── synthetic/           # Generated dataset with documentation
├── notebooks/
│   ├── 01_data_generation.ipynb          # Reproducible synthetic data creation
│   ├── 02_exploratory_analysis.ipynb     # Pattern validation and insight development
│   └── 03_visualization_prototyping.ipynb# Chart development and testing
├── dashboard/
│   ├── tableau/             # Tableau workbook files (.twbx)
│   ├── plotly/              # Python/Plotly alternative implementation
│   └── static_exports/      # Standalone HTML for offline use
├── docs/
│   ├── methodology.md       # Complete data generation and validation documentation
│   ├── user_guide.md        # Dashboard navigation and interpretation guidance
│   └── api_reference.md     # Programmatic data access for researchers
├── src/
│   ├── data_generation/     # Modular Python generation components
│   ├── analysis/            # Statistical modeling and forecasting
│   └── visualization/       # Reusable chart components
├── .github/
│   └── workflows/
│       ├── refresh_data.yml # Scheduled data regeneration
│       └── deploy_pages.yml # Automated site publication
└── README.md                # Project overview and quickstart
```

### 6.1.2 GitHub Pages Hosting: Static Site with Embedded Visualizations

| Component | Implementation | Performance Optimization |
|---|---|---|
| Primary visualization | Tableau Public JavaScript embedding | Lazy loading; responsive iframe sizing |
| Fallback static | Plotly HTML export with embedded data | CDN asset loading; compression |
| Documentation | Jekyll-processed Markdown | Minimal theme; fast rendering |
| Custom domain | Optional CNAME configuration | HTTPS enforcement |

### 6.1.3 Automated Refresh Pipelines: Scheduled Data Updates

| Trigger | Action | Validation | Notification |
|---|---|---|---|
| Weekly schedule (Sunday 00:00 UTC) | Execute data generation script | Statistical consistency checks | Success/failure to maintainers |
| Manual (repository dispatch) | On-demand refresh | Full validation suite | Slack/email to subscribers |
| Source data update | Incremental refresh | Change detection and alerting | Dashboard update notification |

## 6.2 Tableau Public Deployment

### 6.2.1 Workbook Design: Optimized for Web Embedding

| Design Element | Implementation | Rationale |
|---|---|---|
| Data extracts | Hyper format with scheduled refresh | Performance; 10M row limit management |
| Dashboard layout | Fluid containers with device-specific variants | Responsive cross-device experience |
| Color palette | Accessible, colorblind-friendly, brand-consistent | Professional appearance; inclusivity |
| Information hierarchy | Critical metrics above fold; progressive disclosure | Engagement optimization |

### 6.2.2 Parameter-Driven Interactivity: User-Controlled Exploration

| Parameter | Control Type | Visualization Impact |
|---|---|---|
| Role category | Multi-select dropdown | Filters all role-dimensioned views |
| Experience level | Range slider with snap points | Compensation distribution adjustment |
| Geographic market | Searchable dropdown + map selection | Map focus and compensation localization |
| Time horizon | Dual-handle slider | Historical range and projection window |
| Scenario assumption | Single-select (conservative/baseline/accelerated) | Forecast distribution selection |

### 6.2.3 Mobile-Responsive Considerations: Cross-Device Accessibility

| Device Class | Layout Adaptation | Interaction Modification |
|---|---|---|
| Desktop (1024px) | Full dashboard; side-by-side comparisons | Hover tooltips; precise selection |
| Tablet (768–1023px) | Stacked layout; simplified comparisons | Touch-optimized targets; swipe navigation |
| Mobile (<768px) | Single-column; essential metrics only | Tap-to-expand; simplified filtering |

## 6.3 Alternative Implementation: Python/Plotly

### 6.3.1 Dash Application Framework: Full Customization Control

| Component | Capability | Use Case |
|---|---|---|
| `dash_core_components` | Interactive inputs, graphs, tables | Standard dashboard elements |
| `dash_html_components` | HTML structure and styling | Custom layout control |
| Callback system | Python functions responding to user input | Complex cross-filtering; custom computations |
| State management | User session persistence | Personalized views; bookmarking |

### 6.3.2 HTML Export with Embedded JavaScript: Standalone Distribution

```python
# Generation pattern validated in implementation
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Create visualization
fig = make_subplots(...)
# ... add traces, layout configuration ...

# Export standalone HTML
fig.write_html(
    "/tmp/ai_dashboard.html",
    include_plotlyjs='cdn', # or 'inline' for complete offline
    full_html=True,
    include_mathjax=False
)
```

Output characteristics: Self-contained file with embedded data; full interactivity without server; ~2-5MB typical size; deployable to any static hosting.

### 6.3.3 Binder/Jupyter Integration: Executable Notebook Environment

| Integration | URL Pattern | Use Case |
|---|---|---|
| MyBinder.org | `https://mybinder.org/v2/gh/{user}/{repo}/main?filepath=notebooks/` | Zero-install exploration |
| Google Colab | Import from GitHub | GPU-accelerated analysis; collaboration |
| Local Jupyter | Clone and execute | Development; customization; extension |
