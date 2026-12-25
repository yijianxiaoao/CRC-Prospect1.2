# CRC-PROSPECT: A platform for behavioral analysis and visualization of colonoscopy screening in high-risk populations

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
| **Microsoft Edge** | Required | Accesses the web application | [Download Microsoft Edge](https://explore.microsoft.com/en-us/edge/download?form=MA13FJ) |

## 2. Running the Platform

(1)Use a Python virtual environment

<img width="3542" height="1858" alt="21" src="https://github.com/user-attachments/assets/9d94e890-9afb-4f47-a473-58f4cbb3237c" />


<img width="3384" height="1790" alt="22" src="https://github.com/user-attachments/assets/8de24970-a764-4c35-bde4-1200e35f7174" />

(2)Install the dependencies

pip install -r requirements.txt

<img width="3241" height="1817" alt="23" src="https://github.com/user-attachments/assets/98e798ae-308f-4ed9-972c-38687a80d0c0" />

<img width="2532" height="1806" alt="24" src="https://github.com/user-attachments/assets/164461de-b530-45b8-b475-58028759ab6c" />


(3)Run the project

 run.py
 
<img width="2465" height="1784" alt="25" src="https://github.com/user-attachments/assets/352f199a-8079-45db-ac46-97b9eda2fad9" />

（4）Log in to the platform（Register user）

The default address is `http://127.0.0.1:5012`.

<img width="3504" height="1833" alt="26" src="https://github.com/user-attachments/assets/ecb56d2c-360c-42be-a139-9ee45a5c39af" />

<img width="2593" height="1738" alt="27" src="https://github.com/user-attachments/assets/12f2979a-b85a-4e1d-bcea-7a31d0eceff6" />

<img width="2522" height="1515" alt="28" src="https://github.com/user-attachments/assets/867464c7-599f-4099-a0d8-9649a3477e20" />

<img width="3721" height="1777" alt="29" src="https://github.com/user-attachments/assets/9c9c1cb5-e7c3-4c35-836d-ea6f7d6e6c49" />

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

