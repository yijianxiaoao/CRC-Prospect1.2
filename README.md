# CRC-Prospect: an integrated platform for decoding colonoscopy screening behavior in high-risk populations

In our paper, we present CRC-Prospect, an interactive platform grounded in prospect theory that integrates questionnaire capture, construct derivation, statistical modeling, and audit-ready reporting.

Before your own setup is complete, you can log in to our platform using the following website and account credentials to view its structure and content:

(1) Website: http://crc.longshanhq.com

(2)  Login account: admin

    Password: 1264383161CRC

## 1. Software Installation

| Software | Requirement | Purpose | Official Download |
|---|---|---|---|
| **PyCharm Community / PyCharm** | Optional, recommended | Edits code, configures the Python environment, and runs the project | [Download PyCharm](https://www.jetbrains.com/pycharm/download/) |
| **MySQL 8.0/8.4 LTS** | Required | Stores research data and account information | [Download MySQL Installer](https://dev.mysql.com/downloads/installer/) |
| **Python 3.14 (64-bit)** | Required | Runs the Flask application and installs Python dependencies | [Download Python](https://www.python.org/downloads/windows/) |
| **Microsoft Edge** | Required | Accesses the web application | [Download Google Chrome]([https://www.google.com/chrome/](https://explore.microsoft.com/en-us/edge/download?form=MA13FJ)) |

## 2. Running the Platform

(1)Use a Python virtual environment

<img width="3522" height="1883" alt="11" src="https://github.com/user-attachments/assets/5717891c-ae2b-4b4c-ac68-0536b3ece11e" />

<img width="2853" height="1825" alt="12" src="https://github.com/user-attachments/assets/e838b4c2-8809-4aa5-b702-025fad77d05c" />


(2)Install the dependencies

pip install -r requirements.txt

<img width="1984" height="1853" alt="14" src="https://github.com/user-attachments/assets/8a5789bf-c280-4e62-a904-385cd3f0f5ab" />

<img width="2463" height="1886" alt="13" src="https://github.com/user-attachments/assets/9d518c0b-d9ea-4f88-9abd-6e8390b795c6" />

(3)Run the project

 run.py
 
<img width="2459" height="1827" alt="15" src="https://github.com/user-attachments/assets/46403bd9-5ce9-4358-bd7b-0443413f3eef" />

（4）Log in to the platform

The default address is `http://127.0.0.1:5012`.

<img width="2595" height="1117" alt="16" src="https://github.com/user-attachments/assets/376bd4f0-3c81-4a87-83d5-598a3fbb5c69" />

<img width="2337" height="686" alt="17" src="https://github.com/user-attachments/assets/5c6986d4-a7b5-434d-8505-39eb101b3b12" />

## 3. Questionnaire-to-System Variable Mapping

| Questionnaire section | System variables | Research location |
| --- | --- | --- |
| 1.1-1.2 Name, national ID number | Not stored in the database | Privacy protection |
| 1.3-1.14 | Sex, age, education, marital status, medical insurance, family history, chronic disease, occupation, income, cost reference | `t_subject` |
| 1.15-1.21 | Discussion partner, family doctor, health promotion, knowledge, health score, medical satisfaction | `t_subject` |
| 2.1-2.4 | Screening intention, hospital level, barriers, prior colonoscopy/FIT experience | `t_screening_decision` |
| 3.1-3.11 | Representativeness, availability, anchoring and adjustment, disease cognition, cost reference | `t_scenario_response` |
| 3.12-3.18 | Certainty and probability choices, gain/loss framing, time preference | `t_scenario_response` |
| 3.19-3.22 | Screening choices under risk-information and benefit-information framing | `t_scenario_response` |
| 4.1-4.3 | Brief Health Literacy Scale | `t_health_literacy` |
| 5.1-5.10 | General Self-Efficacy Scale | `t_self_efficacy` |

Names, national ID numbers, contact information, signatures, and residential addresses are not written to the study database. The import process detects and rejects these fields.

## 4. Main Functional Modules

- **Dashboard**: study participants, screening willingness, actual screening, bias levels, and main barriers.
- **Study Participants and Baseline**: demographics, region, medical insurance, income, family history, and health status.
- **Screening Willingness and Outcomes**: willingness, prior screening experience, barriers, and behavioral outcomes.
- **Scenario-Based Decisions**: response distributions for questions 3.1-3.22.
- **Systematic Biases**: representativeness, availability, anchoring and adjustment, certainty, reflection, and isolation effects.
- **Risk Preference**: risk aversion, certainty and probability choices, and loss/gain framing.
- **Constructs and Correlation Matrix**: for path analysis and structural equation modeling.
- **Decision Path Model**: standardized path coefficients and model explanatory power.
- **Structural Equation Model**: chi-square/df, CFI, TLI, RMSEA, and SRMR.
- **Probit Analysis**: regression coefficients, average marginal effects (AMEs), AIC/BIC, and McFadden's R-squared.
- **Forest Plot**: crude ORs, adjusted ORs, and subgroup effects by region, education, medical insurance, and high-risk source.
- **Scale Reliability and Validity**: Cronbach's alpha, CITC, and EFA for the health literacy and general self-efficacy scales.
- **Questionnaire Data Import and Quality Control**: CSV/XLSX import, template download, PII blocking, and row-level transactions.
- **Audit and Account Management**: RBAC, MFA, SSO, account approval, and a tamper-evident audit chain.

## 5. Data Tables

| Table | Purpose |
| --- | --- |
| `t_subject` | De-identified study participants and general information |
| `t_screening_decision` | Screening willingness, prior experience, and actual behavior |
| `t_disease_cognition` | Disease cognition, health value accounts, and decision reference points |
| `t_scenario_response` | Raw responses to 22 scenario-experiment questions and derived prospect theory scores |
| `t_health_literacy` | Brief Health Literacy Scale items |
| `t_self_efficacy` | General Self-Efficacy Scale items |
| `t_prospect_construct` | Latent variables used by SEM, Probit, and forest plots |
| `t_audit` | HMAC-protected tamper-evident audit log |
| `t_data_lock` | Data lock records |
| `t_user` | Platform accounts and authentication information |

## 6. Simulated Data

The project uses reproducible simulated data. The data-generating function is located at:

```text
app/service/seed.py
```

By default, it generates 1,600 simulated study participants. The model includes the following relationships:

- Representativeness, availability, and anchoring biases reduce screening intention.
- Health literacy, self-efficacy, disease cognition, and service accessibility increase willingness to undergo screening.
- Decision reference points and policy support promote conversion from intention to behavior.
- Certainty and reflection effects alter risk choices and screening behavior.

