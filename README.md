# HES Microgrid AI Dashboard

Welcome! This is the HES (Hierarchy Energy Solutions) AI Dashboard—a smart analytics and reporting tool empowering indigenous communities to assess microgrid project opportunities. 

**Project Overview:**  
The HES Dashboard was originally designed as a prefeasibility assessment tool, enabling communities to explore alternatives to diesel-based energy production (such as solar-powered batteries) and take control over their energy needs. It supports the transition to cleaner, sustainable solutions and is particularly useful for preparing grant applications and aligning project reports with frameworks such as UNDRIP (United Nations Declaration on the Rights of Indigenous Peoples) and Bill C-5.

**Purpose:**  
- Conduct prefeasibility studies for community microgrid transitions.
- Support UNDRIP and Bill C-5 energy autonomy and reconciliation configurations.
- Provide data-driven evidence for grant applications, uncovering feasibility, social benefits, jobs, and cost savings.

---

## Key Features

- **Microgrid Simulation:** Input parameters and run cost/output models for microgrid trials (indigenous Haisla scenario included).
- **Intuitive Visualization:** Instantly view cost savings, output, jobs, equity benefits, and more via charts and summaries.
- **PDF Reporting:** Download a summary report directly from the dashboard.
- **Easy Demos with ngrok:** Instantly share your running dashboard online. Perfect for Google Colab or remote interviews.

---

## Technologies Used

- Python
- Streamlit (dashboard interface)
- Pandas, Numpy (data processing)
- Matplotlib (visualizations)
- ReportLab (PDF generation)
- pyngrok (public sharing / demos)

---

## Quickstart Guide

### 1. Install Dependencies

You'll need Python 3.x. Install required packages with:
```bash
pip install -r requirements.txt
```
If `requirements.txt` is missing, manually install:
```bash
pip install streamlit pandas numpy matplotlib reportlab pyngrok
```

### 2. Run the Dashboard Locally

```
streamlit run dashboard.py
```

### 3. Share via ngrok (for demos/interviews/Colab)

**Protect your ngrok auth token: Do NOT publish it in public code!**
```python
from pyngrok import ngrok
ngrok.set_auth_token("YOUR_NGROK_AUTH_TOKEN")  # Replace with your token!
public_url = ngrok.connect(8501)
!streamlit run dashboard.py &
print(f"Dashboard public URL: {public_url}")
```

#### Google Colab Example Setup:
```python
!pip install streamlit pyngrok pandas numpy matplotlib reportlab
from pyngrok import ngrok
ngrok.set_auth_token("YOUR_NGROK_AUTH_TOKEN")
public_url = ngrok.connect(8501)
!streamlit run dashboard.py &
print("Dashboard public URL:", public_url)
```

---

## How Does It Work?

1. Enter project parameters in the sidebar (e.g., scale, cost, solar capacity, etc.).
2. Run the simulation for instant microgrid analytics.
3. View graphical results and download PDF summaries for reporting.
4. Share your dashboard easily for remote demos or team feedback.

---

## About the Author

Created by [Functionalfreedom](https://github.com/Functionalfreedom) to demonstrate real-world business intelligence and automation skills.
Interested in business intelligence and automation internship opportunities.  
Contact: [belgie.nunez@gmail.com]

---

## License

This project uses the MIT License.  
See `LICENSE` file for details.

---

## Files included

- `dashboard.py` — The Streamlit dashboard code.
- `requirements.txt` — Python package dependencies.
- `.gitignore` — Ignore files/folders for Python/Streamlit projects.
- `LICENSE` — Open-source license (MIT).

---

### Good luck and thank you for checking out my project!
